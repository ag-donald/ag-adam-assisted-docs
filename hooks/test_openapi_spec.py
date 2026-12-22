"""Tests for hooks/openapi_spec.py."""
import sys
import textwrap
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import openapi_spec as spec  # noqa: E402

PAGE = textwrap.dedent('''\
    # Pupils

    Use these endpoints to work with pupils.

    ### Pupils/image:get

    Returns a pupil's photograph, resized to a given width. More detail here.

    #### Request {#pupilsimageget-request}

    ```
    GET /api/pupils/image/<pupil_id>[/<width>]
    ```

    #### Parameters {#pupilsimageget-parameters}

    - `<pupil_id>`: The internal identifier of the pupil (required).
    - `<width>`: OPTIONAL. The maximum width.

    #### Response {#pupilsimageget-response}

    Unlike other API calls, this returns an image file and not a JSON object.
    See [Authentication](api-access-to-adam.md#authentication) and [the add endpoint](#pupilsaddpost).

    ### Pupils/add:post

    #### Request

    - `POST` to `/api/pupils/add`

    #### Parameters

    ```json
    {"pupil_lastname": "Adams"}
    ```

    #### Response

    A 400 means the body is not a JSON object.

    ## A later section

    Not part of any entry.
    ''')


def paths_of(documented):
    return [path for path, _ in spec.expand_path(documented)]


class TestExpandPath(unittest.TestCase):
    def test_plain_path_loses_the_api_prefix(self):
        self.assertEqual(spec.expand_path('/api/pupils/add'), [('/pupils/add', [])])

    def test_optional_segment_gives_two_paths(self):
        self.assertEqual(spec.expand_path('/api/pupils/image/<pupil_id>[/<width>]'), [
            ('/pupils/image/{pupil_id}', ['pupil_id']),
            ('/pupils/image/{pupil_id}/{width}', ['pupil_id', 'width']),
        ])

    def test_nested_optional_segments_include_the_inner_only_with_the_outer(self):
        self.assertEqual(paths_of('/api/absentees/list/[<date>[/<to>]]'),
                         ['/absentees/list', '/absentees/list/{date}', '/absentees/list/{date}/{to}'])

    def test_bare_bracketed_name_is_a_parameter(self):
        self.assertIn('/request/test/{Parameter1}/{Parameter2}',
                      paths_of('/api/request/test/[Parameter1]/[Parameter2]'))

    def test_alternation_becomes_one_named_parameter(self):
        self.assertEqual(spec.expand_path('/api/families/email/<family_id>[/(primary|secondary)]')[1],
                         ('/families/email/{family_id}/{primary_or_secondary}',
                          ['family_id', 'primary_or_secondary']))


class TestParseEntries(unittest.TestCase):
    def setUp(self):
        self.image, self.add = spec.parse_entries(PAGE)

    def test_finds_each_entry_and_stops_at_the_next_section(self):
        self.assertEqual([self.image['heading'], self.add['heading']], ['Pupils/image:get', 'Pupils/add:post'])
        self.assertNotIn('A later section', self.add['body'])

    def test_summary_is_the_first_sentence(self):
        self.assertEqual(self.image['summary'], "Returns a pupil's photograph, resized to a given width.")

    def test_entry_without_an_introduction_is_summarised_by_its_name(self):
        self.assertEqual(self.add['summary'], 'Pupils/add')

    def test_request_in_a_code_block(self):
        self.assertEqual(self.image['request'], ('GET', '/api/pupils/image/<pupil_id>[/<width>]'))

    def test_request_written_as_a_bullet(self):
        self.assertEqual(self.add['request'], ('POST', '/api/pupils/add'))

    def test_parameters_are_read_from_their_bullets(self):
        self.assertEqual(self.image['parameters']['width'], 'OPTIONAL. The maximum width.')

    def test_attribute_lists_are_removed_from_the_description(self):
        self.assertNotIn('{#', self.image['body'])

    def test_file_response_is_recognised_only_in_the_response_section(self):
        self.assertTrue(self.image['file_response'])
        self.assertFalse(self.add['file_response'])

    def test_a_valid_json_example_becomes_the_body_example(self):
        self.assertEqual(self.add['body_example'], {'pupil_lastname': 'Adams'})


class TestAbsolutiseLinks(unittest.TestCase):
    PAGE_URL = 'https://help.adam.co.za/api-pupils.html'

    def test_other_page(self):
        self.assertEqual(spec.absolutise_links('[A](api-access-to-adam.md#authentication)', self.PAGE_URL),
                         '[A](https://help.adam.co.za/api-access-to-adam.html#authentication)')

    def test_same_page_anchor(self):
        self.assertEqual(spec.absolutise_links('[A](#pupilsaddpost)', self.PAGE_URL),
                         '[A](https://help.adam.co.za/api-pupils.html#pupilsaddpost)')

    def test_absolute_and_mailto_links_are_left_alone(self):
        for link in ('[A](https://example.com/x.md)', '[A](mailto:help@adam.co.za)'):
            self.assertEqual(spec.absolutise_links(link, self.PAGE_URL), link)


class TestBuildSpec(unittest.TestCase):
    def setUp(self):
        self.spec = spec.build_spec(
            [{'title': 'Pupils', 'url': 'api-pupils.html', 'description': 'Pupil endpoints.', 'markdown': PAGE}],
            'https://help.adam.co.za/', '2026-12-10')

    def test_each_path_shape_is_an_operation_with_a_unique_id(self):
        ids = [op['operationId'] for item in self.spec['paths'].values() for op in item.values()]
        self.assertEqual(ids, ['pupils_image_get', 'pupils_image_get_2', 'pupils_add_post'])

    def test_operation_links_to_its_entry_and_names_its_permission(self):
        op = self.spec['paths']['/pupils/image/{pupil_id}']['get']
        self.assertEqual(op['externalDocs']['url'], 'https://help.adam.co.za/api-pupils.html#pupilsimageget')
        self.assertEqual(op['x-adam-permission'], 'pupils/image:get')

    def test_path_parameters_are_required_and_described(self):
        params = self.spec['paths']['/pupils/image/{pupil_id}/{width}']['get']['parameters']
        self.assertEqual([(p['name'], p['required']) for p in params], [('pupil_id', True), ('width', True)])
        self.assertEqual(params[1]['description'], 'OPTIONAL. The maximum width.')

    def test_file_and_json_responses(self):
        image = self.spec['paths']['/pupils/image/{pupil_id}']['get']['responses']['200']['content']
        add = self.spec['paths']['/pupils/add']['post']['responses']['200']['content']
        self.assertIn('*/*', image)
        self.assertEqual(add['application/json']['schema'], {'$ref': '#/components/schemas/Envelope'})

    def test_page_becomes_a_tag(self):
        self.assertEqual(self.spec['tags'][0]['name'], 'Pupils')
        self.assertEqual(self.spec['tags'][0]['description'], 'Pupil endpoints.')

    def test_two_entries_with_the_same_path_shape_keep_the_first(self):
        clash = PAGE + textwrap.dedent('''\

            ### Pupils/photo:get

            #### Request

            ```
            GET /api/pupils/image/<id>
            ```
            ''')
        with self.assertLogs('mkdocs.hooks.openapi_spec', level='WARNING'):
            built = spec.build_spec(
                [{'title': 'Pupils', 'url': 'api-pupils.html', 'description': '', 'markdown': clash}],
                'https://help.adam.co.za/', '2026-12-10')
        self.assertEqual(built['paths']['/pupils/image/{pupil_id}']['get']['x-adam-permission'], 'pupils/image:get')


class TestScopedEntries(unittest.TestCase):
    """An entry that names an OAuth scope is not opened by a school's API token."""

    SCOPED = textwrap.dedent('''\

        ### Portal/marks:get

        Returns a pupil's marks.

        #### Access

        - Scope: `results:read`
        - Connection: parent or pupil

        #### Request

        ```
        GET /api/portal/marks/<pupil>
        ```
        ''')

    def setUp(self):
        built = spec.build_spec(
            [{'title': 'Portal', 'url': 'api-portal.html', 'description': '', 'markdown': PAGE + self.SCOPED}],
            'https://help.adam.co.za/', '2026-12-21')
        self.schemes = built['components']['securitySchemes']
        self.scoped = built['paths']['/portal/marks/{pupil}']['get']
        self.unscoped = built['paths']['/pupils/add']['post']

    def test_scoped_operation_asks_for_the_portal_scheme_with_its_scope(self):
        self.assertEqual(self.scoped['security'], [{'portalOAuth': ['results:read']}])
        self.assertIn('portalOAuth', self.schemes)

    def test_scoped_operation_names_no_resource_to_grant(self):
        self.assertNotIn('x-adam-permission', self.scoped)

    def test_other_operations_keep_the_token_schemes(self):
        self.assertNotIn('security', self.unscoped)
        self.assertEqual(self.unscoped['x-adam-permission'], 'pupils/add:post')


if __name__ == '__main__':
    unittest.main()
