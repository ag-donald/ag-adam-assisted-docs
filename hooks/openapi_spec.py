"""MkDocs build-time hook: publish the API appendix as an OpenAPI 3.1 document.

The site gains `/openapi.json`, built from the `docs/api-*.md` pages on every
build. Developers' tools (Postman, Insomnia, client generators) and AI coding
assistants can read a spec directly. Without one they read and re-parse 20
pages of prose, and guess.

The pages are the source, not ADAM's code, and that is deliberate. ADAM has no
spec of its own. `scripts/audit_api_endpoints.py` already keeps the pages and
ADAM's endpoints in step, so a spec generated from the pages inherits that
check. A hand-written spec would be a second copy that nothing checks.

What the pages give, and so what the spec holds:

- an operation for every `### Prefix/name:method` entry on a page with
  `api_prefixes` front matter, whose path and method come from the first line
  of its `#### Request` block;
- one path per shape of URL, since OpenAPI has no optional path segments. A
  documented `/pupils/image/<pupil_id>[/<width>]` becomes `/pupils/image/{pupil_id}`
  and `/pupils/image/{pupil_id}/{width}`, both pointing to the same entry;
- path parameters described from the entry's `#### Parameters` bullets;
- the entry's own Markdown, links made absolute, as the operation's
  description. The prose is the contract: the pages describe each `data`
  property in words and examples rather than as schemas, so the spec says
  "the standard ADAM envelope" and leaves `data` to the description. It does
  not invent types the pages do not state;
- `x-adam-permission`, the resource name (`pupils/image:get`) that a token must
  be granted, which is how a reader learns what to tick in ADAM;
- for an entry with a "- Scope: `results:read`" bullet in an `#### Access`
  section, the `portalOAuth` security scheme and that scope instead. A parent
  or pupil approves those endpoints for an application; a token that a school
  creates does not open them, so naming a resource to grant would mislead.

A page the parser cannot follow is not fatal: the entry is left out with a
warning naming it, and the rest of the spec is still written. A spec is a
convenience for developers, and nothing in it is worth failing a deploy over.
`hooks/test_openapi_spec.py` covers the parsing; run it with
`python -m unittest discover -s hooks`.
"""

import json
import logging
import re
from datetime import datetime, timezone
from pathlib import Path

from markdown.extensions.toc import slugify

log = logging.getLogger('mkdocs.hooks.openapi_spec')

OUTPUT_NAME = 'openapi.json'

ENTRY_HEADING = re.compile(r'^### ([A-Za-z_]+/[A-Za-z0-9_/]+):([a-z]+)[ \t]*$', re.M)
# Where an entry stops: the next entry, or the next `##` section of the page.
ENTRY_END = re.compile(r'^#{2,3} ', re.M)
SUBHEADING = re.compile(r'^#### ([^\n{]+?)\s*(?:\{[^}\n]*\})?[ \t]*$', re.M)
# The method and path in a Request block. Usually the first line of a code
# block, `GET /api/pupils/pupil/<id>`; one entry writes it as a bullet,
# "- `POST` to `/api/absenteekiosk/register/<pupil>`", so backticks and "to"
# are optional.
REQUEST_LINE = re.compile(r'\b(GET|POST|PUT|PATCH|DELETE)`?\s+(?:to\s+)?`?(/api/[^\s`]+)')
# "- `<pupil_id>`: The internal identifier..." in a Parameters section.
PARAMETER_BULLET = re.compile(r'^\s*[-*]\s+`<?([A-Za-z_][A-Za-z0-9_]*)>?`\s*:?\s*(.+)$', re.M)
# "- Scope: `results:read`" in an Access section: the OAuth scope the entry needs.
SCOPE_BULLET = re.compile(r'^\s*[-*]\s+Scope:\s+`([a-z]+:[a-z]+)`', re.M)
JSON_BLOCK = re.compile(r'```json\s*\n(.*?)\n```', re.S)
MARKDOWN_LINK = re.compile(r'(\]\()([^)\s]+)(\))')
ATTR_LIST = re.compile(r'[ \t]*\{[#.][^}\n]*\}[ \t]*$', re.M)
# Responses that are a file, not the JSON envelope. Matched in the Response
# section only, so a 400 that says "the body is not a JSON object" never counts.
FILE_RESPONSE = re.compile(r'returns?\s+(?:an?\s+)?image file|binary (?:file content|PDF)', re.I)

ENVELOPE = {
    'type': 'object',
    'description': 'Every JSON response from the ADAM API has this shape. A response without these '
                   'properties must be treated as invalid.',
    'required': ['data', 'message', 'response'],
    'properties': {
        'data': {'description': 'What the endpoint returns. Its shape is described by each operation.'},
        'message': {'type': 'string',
                    'description': 'A human-readable description of the data set, for debugging only. '
                                   'It may change between versions of ADAM.'},
        'response': {
            'type': 'object',
            'required': ['error', 'code'],
            'properties': {
                'error': {'type': 'string',
                          'description': 'A human-readable description of an error. Not for machines '
                                         'to interpret.'},
                'code': {'type': 'integer', 'description': 'Mirrors the HTTP status code.'},
            },
        },
    },
}

pages = []
site_url = ''
site_dir = ''


def on_config(config):
    global pages, site_url, site_dir

    pages = []
    site_url = (config.get('site_url') or '').rstrip('/') + '/'
    site_dir = config['site_dir']
    return config


def on_page_markdown(markdown, page, config, files):
    if page.meta.get('api_prefixes'):
        pages.append({
            'title': page.title,
            'url': page.url,
            'description': page.meta.get('description', ''),
            'markdown': markdown,
        })
    return markdown


def on_post_build(config):
    if not pages:
        return

    spec = build_spec(pages, site_url, datetime.now(timezone.utc).strftime('%Y-%m-%d'))
    target = Path(site_dir) / OUTPUT_NAME
    target.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    log.info('openapi_spec: wrote %d paths from %d pages to %s.',
             len(spec['paths']), len(pages), OUTPUT_NAME)


# --- Everything below is pure, so the tests can call it without MkDocs. ------


def build_spec(api_pages, base_url, version):
    paths = {}
    tags = []
    seen_shapes = {}

    for page in api_pages:
        page_url = base_url + page['url']
        tags.append({
            'name': page['title'],
            **({'description': page['description']} if page['description'] else {}),
            'externalDocs': {'url': page_url},
        })

        for entry in parse_entries(page['markdown']):
            if entry['request'] is None:
                log.warning('openapi_spec: %s on %s has no request line it can read; left out.',
                            entry['resource'], page['url'])
                continue
            method, documented_path = entry['request']
            if method.lower() != entry['method']:
                log.warning('openapi_spec: %s on %s is headed :%s but its request says %s.',
                            entry['resource'], page['url'], entry['method'], method)

            operation_id = re.sub(r'[^A-Za-z0-9]+', '_', entry['heading']).lower()
            anchor = slugify(entry['heading'], '-')

            for n, (path, path_params) in enumerate(expand_path(documented_path)):
                shape = (re.sub(r'\{[^}]+\}', '{}', path), method.lower())
                if shape in seen_shapes:
                    if seen_shapes[shape] != entry['resource']:
                        log.warning('openapi_spec: %s %s, from %s, has the same shape as an '
                                    'entry already in the spec (%s); left out.',
                                    method, path, entry['resource'], seen_shapes[shape])
                    continue
                seen_shapes[shape] = entry['resource']

                operation = {
                    'operationId': operation_id if n == 0 else f'{operation_id}_{n + 1}',
                    'summary': entry['summary'],
                    'description': absolutise_links(entry['body'], page_url),
                    'tags': [page['title']],
                    'externalDocs': {'url': f'{page_url}#{anchor}'},
                    'x-adam-permission': entry['resource'].lower() + ':' + entry['method'],
                    'parameters': [_path_parameter(p, entry['parameters']) for p in path_params],
                    'responses': _responses(entry['file_response']),
                }
                if not operation['parameters']:
                    del operation['parameters']
                if entry['scope']:
                    del operation['x-adam-permission']
                    operation['security'] = [{'portalOAuth': [entry['scope']]}]
                if entry['body_example'] is not None:
                    operation['requestBody'] = {
                        'content': {'application/json': {
                            'schema': {'type': 'object'},
                            'example': entry['body_example'],
                        }},
                    }
                paths.setdefault(path, {})[method.lower()] = operation

    return {
        'openapi': '3.1.0',
        'info': {
            'title': 'ADAM API',
            'version': version,
            'summary': 'The REST API of ADAM (Academic Data Manager), as documented in the ADAM '
                       'Instruction Manual.',
            'description': (
                'Generated from the API pages of the ADAM Instruction Manual on every build of '
                'the manual. Each operation\'s description is the manual\'s own entry, and is '
                'authoritative where it says more than the structure here does.\n\n'
                'Every school runs its own ADAM, at its own address. A token is created in ADAM '
                'by an administrator, and is granted each resource it may use: the '
                '`x-adam-permission` of an operation names the resource to grant. See '
                f'[API Access to ADAM]({base_url}api-access-to-adam.html).\n\n'
                'An operation with the `portalOAuth` security scheme is different: it reads what one '
                'parent or pupil sees in the portal, needs an access token that the person approved, '
                f'and has no resource to grant. See [Connected Apps]({base_url}api-connected-apps.html).'
            ),
            'license': {'name': 'CC BY-NC-SA 4.0', 'identifier': 'CC-BY-NC-SA-4.0'},
        },
        'externalDocs': {'description': 'API Access to ADAM',
                         'url': f'{base_url}api-access-to-adam.html'},
        'servers': [{
            'url': 'https://{host}/api',
            'variables': {'host': {
                'default': 'demo.adam.co.za',
                'description': "Your school's ADAM address. demo.adam.co.za is the demonstration "
                               f'site, where anyone can create a token: see {base_url}api-demo-site.html',
            }},
        }],
        'security': [{'bearerAuth': []}, {'basicAuth': []}],
        'tags': tags,
        'paths': paths,
        'components': {
            'securitySchemes': {
                'bearerAuth': {'type': 'http', 'scheme': 'bearer',
                               'description': 'The API token, as `Authorization: Bearer <token>`.'},
                'basicAuth': {'type': 'http', 'scheme': 'basic',
                              'description': 'Any username, with the API token as the password.'},
                # `http` and not `oauth2`: an oauth2 scheme needs absolute URLs for its
                # endpoints, and every school has its own address.
                'portalOAuth': {'type': 'http', 'scheme': 'bearer',
                                'description': 'An OAuth access token that a parent or pupil approved for an '
                                               'application, as `Authorization: Bearer <token>`. Each operation '
                                               'names the scope it needs. The addresses of the authorization '
                                               'server are at `/.well-known/oauth-authorization-server` on the '
                                               f"school's ADAM address: see {base_url}api-connected-apps.html"},
            },
            'schemas': {'Envelope': ENVELOPE},
        },
    }


def parse_entries(markdown):
    """Each `### Prefix/name:method` entry on a page, in page order."""

    headings = list(ENTRY_HEADING.finditer(markdown))
    entries = []
    for heading in headings:
        rest = markdown[heading.end():]
        end = ENTRY_END.search(rest)
        body = rest[:end.start()] if end else rest

        sections = _sections(body)
        request = REQUEST_LINE.search(sections.get('request', ''))
        scope = SCOPE_BULLET.search(sections.get('access', ''))
        example = _json_example(sections.get('parameters', '') + sections.get('body', ''))

        entries.append({
            'heading': f'{heading.group(1)}:{heading.group(2)}',
            'resource': heading.group(1),
            'method': heading.group(2),
            'summary': _summary(sections.get('', ''), heading.group(1)),
            'body': ATTR_LIST.sub('', body).strip(),
            'request': (request.group(1), request.group(2)) if request else None,
            'scope': scope.group(1) if scope else None,
            'parameters': {m.group(1): m.group(2).strip()
                           for m in PARAMETER_BULLET.finditer(sections.get('parameters', ''))},
            'body_example': example,
            'file_response': bool(FILE_RESPONSE.search(sections.get('response', ''))),
        })
    return entries


def expand_path(documented):
    """Turn a documented path into (OpenAPI path, its parameter names) pairs.

    `/api/absentees/list/[<date>[/<to>]]` gives `/absentees/list`,
    `/absentees/list/{date}` and `/absentees/list/{date}/{to}`. A bare
    `[Name]` is read as an optional `<Name>`; `(primary|secondary)` becomes a
    parameter named `primary_or_secondary`. The `/api` prefix is left to the
    server URL.
    """

    documented = re.sub(r'^/api(?=/)', '', documented)
    documented = re.sub(r'\[(/?)([A-Za-z_][A-Za-z0-9_]*)\]', r'[\1<\2>]', documented)
    documented = re.sub(r'\(([A-Za-z0-9_]+(?:\|[A-Za-z0-9_]+)+)\)',
                        lambda m: '<' + m.group(1).replace('|', '_or_') + '>', documented)

    results = []
    for variant in _optional_variants(documented):
        path = re.sub(r'/{2,}', '/', variant).rstrip('/') or '/'
        names = re.findall(r'<([^>]+)>', path)
        path = re.sub(r'<([^>]+)>', r'{\1}', path)
        if path not in (p for p, _ in results):
            results.append((path, names))
    return results


def absolutise_links(markdown, page_url):
    """Make the manual's relative links work outside it."""

    base = page_url.rsplit('/', 1)[0] + '/'

    def fix(match):
        target = match.group(2)
        if re.match(r'^[a-z][a-z0-9+.-]*:', target, re.I):
            return match.group(0)
        if target.startswith('#'):
            target = page_url + target
        else:
            target = base + re.sub(r'\.md(?=#|$)', '.html', target)
        return match.group(1) + target + match.group(3)

    return MARKDOWN_LINK.sub(fix, markdown)


def _optional_variants(text):
    variants = ['']
    i = 0
    while i < len(text):
        if text[i] == '[':
            depth, j = 1, i + 1
            while j < len(text) and depth:
                depth += {'[': 1, ']': -1}.get(text[j], 0)
                j += 1
            inner = _optional_variants(text[i + 1:j - 1])
            variants = [v + x for v in variants for x in [''] + inner]
            i = j
        else:
            variants = [v + text[i] for v in variants]
            i += 1
    return variants


def _sections(body):
    """The entry's text before its first `####`, keyed '', then each `####` section by name."""

    sections = {}
    marks = list(SUBHEADING.finditer(body))
    sections[''] = body[:marks[0].start()] if marks else body
    for k, mark in enumerate(marks):
        end = marks[k + 1].start() if k + 1 < len(marks) else len(body)
        sections.setdefault(mark.group(1).strip().lower(), body[mark.end():end])
    return sections


def _summary(intro, fallback):
    text = ' '.join(intro.split())
    if not text:
        return fallback
    sentence = re.split(r'(?<=[.!?])\s', text, maxsplit=1)[0]
    return sentence if len(sentence) <= 160 else sentence[:157].rstrip() + '...'


def _json_example(text):
    for block in JSON_BLOCK.findall(text):
        try:
            return json.loads(block)
        except ValueError:
            continue
    return None


def _path_parameter(name, described):
    parameter = {'name': name, 'in': 'path', 'required': True, 'schema': {'type': 'string'}}
    if '_or_' in name and name not in described:
        parameter['schema']['enum'] = name.split('_or_')
    if name in described:
        parameter['description'] = described[name]
    return parameter


def _responses(is_file):
    if is_file:
        success = {'description': 'The file itself, not a JSON envelope. See the description for '
                                  'its type.',
                   'content': {'*/*': {'schema': {}}}}
    else:
        success = {'description': 'Success. The body is the standard envelope; the operation\'s '
                                  'description says what `data` holds, and which other 2xx codes '
                                  'it may return.',
                   'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Envelope'}}}}
    return {
        '200': success,
        'default': {
            'description': 'An error. `response.code` repeats the HTTP status and `response.error` '
                           'describes it. The operation\'s description lists the codes it returns.',
            'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Envelope'}}},
        },
    }
