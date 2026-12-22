---
description: How developers connect an app or AI agent to the ADAM portal with OAuth, so that it reads what one parent or pupil sees after that person approves it.
---

# Connected Apps

A connected app reads what one parent or one pupil sees in the [portal](parent-and-pupil-portal.md#parent-and-pupil-portal), after that person approves it. The app can be a website, a phone app or an AI agent, such as Claude. It can only read. Nothing it does changes information in ADAM.

This page is for the developer of the app. It explains what the school must switch on, how the app gets its access, and how it calls the API. The endpoints it can call are on the [Parent and Pupil Portal](api-portal.md#parent-and-pupil-portal) page.

## Connected Apps and API Tokens

Connected apps do not use the API tokens described in [API Access to ADAM](api-access-to-adam.md#api-access-to-adam).

| | API token | Connected app |
|---|---|---|
| Who gives access | The school, on **Manage API Tokens** | A parent or pupil, on the approval page |
| Whose information | Any that the resource returns | Only what that person sees in the portal |
| What limits it | The resources ticked for the token | The scopes the person approved, and the pupil’s permission group |
| How long it lasts | Until the school deletes or suspends it | One hour, renewed by the app |
| Can it change information | Yes, with the right resources | No |

An API token has no parent or pupil behind it, so it cannot read anybody’s portal. The **Resources** list on **Manage API Tokens** includes the `portal/` endpoints and `profile/me:get`, but do not select them for a token. Connect an app instead.

## What the School Must Switch On

The school decides whether apps can connect, and for which pupils. Both steps are needed.

1. Navigate to **Administration → Site Administration → Edit site settings** and open the **Integrations** tab. Under the **OAuth Server** heading, set **Allow AI agents and apps to connect (OAuth)** to **Yes** and save the settings. It is **No** until the school changes it.
2. In each [pupil permission group](security-administration-for-families-and-pupils.md#managing-permissions) whose parents or pupils may connect apps, tick **Connect apps and AI agents**. The **Families** and **Pupils** boxes are separate.

The permission works only for a pupil who is currently registered. A parent can connect an app when at least one of their children has it. The app can then read only the children who have it.

Everything else follows the pupil’s permission group. If the group does not show a parent the mark book in the portal, the app cannot read the mark book either.

Staff accounts cannot connect an app.

## What the Parent or Pupil Does

1. The app sends the person to their school’s ADAM site, where they sign in to the portal as usual.
2. ADAM shows the name of the app, the name of the school, the account they are signed in with, and what the app asks to read.
3. The person clicks **Approve** or **Deny**, and ADAM sends them back to the app.

A person who still has to change their password, answer an online agreement or update their family’s details must do that in the portal first. A parent is asked for their password again when the app asks for `family:read`.

To stop an app, the person signs in to the portal, opens **Connected apps** under the **Security** heading, and clicks **Revoke** next to the app. The app’s access ends at once.

## Connecting an App

ADAM is an OAuth 2.1 authorization server. It supports the authorization code grant with PKCE, and refresh tokens. Most OAuth client libraries and MCP clients can do everything in this section when you give them the school’s address.

Every school has its own ADAM address, and an app connects to each school separately. The examples use `https://demo.adam.co.za`. When a school has not switched the setting on, every address in this section answers `404`.

### Find the Addresses

```
GET /.well-known/oauth-authorization-server
```

```json
{
    "issuer": "https://demo.adam.co.za",
    "authorization_endpoint": "https://demo.adam.co.za/oauth/authorize",
    "token_endpoint": "https://demo.adam.co.za/oauth/token",
    "registration_endpoint": "https://demo.adam.co.za/oauth/register",
    "revocation_endpoint": "https://demo.adam.co.za/oauth/revoke",
    "scopes_supported": [
        "profile:read", "results:read", "attendance:read", "timetable:read",
        "contacts:read", "records:read", "messages:read", "documents:read",
        "medical:read", "family:read", "birthdays:read"
    ],
    "response_types_supported": ["code"],
    "grant_types_supported": ["authorization_code", "refresh_token"],
    "code_challenge_methods_supported": ["S256"],
    "token_endpoint_auth_methods_supported": ["none", "client_secret_basic", "client_secret_post"],
    "authorization_response_iss_parameter_supported": true
}
```

`GET /.well-known/oauth-protected-resource` names the same authorization server and scopes, for clients that start from the API.

### Register the App

An app identifies itself in one of two ways.

**With a metadata document.** Publish a JSON document at an `https` address, and use that address as the `client_id`. The document needs `client_id`, which must be exactly the address it is published at, and `redirect_uris`. It should also have `client_name`, which is the name shown on the approval page. ADAM reads the document the first time the app connects to a school, and keeps what it read. If your redirect addresses change, publish a new document at a new address. An app registered this way has no secret.

**With a registration request.** Send the details to the registration address:

```
POST /oauth/register
Content-Type: application/json
```

```json
{
    "client_name": "Homework Planner",
    "redirect_uris": ["https://planner.example.com/callback"],
    "token_endpoint_auth_method": "none"
}
```

| Property | Required | Notes |
|---|---|---|
| `redirect_uris` | Yes | A list of at least one address. |
| `client_name` | No | Shown on the approval page. Without it, the page says “Unnamed client”. |
| `token_endpoint_auth_method` | No | `none` (the default), `client_secret_basic` or `client_secret_post`. |
| `grant_types` | No | `authorization_code` and `refresh_token`. Both are included when you leave it out. |

ADAM answers `201` with the `client_id`. For the two `client_secret_` methods, the answer also has the `client_secret`, which is shown only this once. A `400` with the error `invalid_client_metadata` says what is wrong in `error_description`. This address accepts 10 requests an hour from each IP address.

### Ask for Approval

Send the person’s browser to the authorization address:

```
GET /oauth/authorize?response_type=code&client_id=...&redirect_uri=...&scope=...&state=...&code_challenge=...&code_challenge_method=S256
```

| Parameter | Required | Notes |
|---|---|---|
| `response_type` | Yes | `code`. |
| `client_id` | Yes | From the registration, or the address of the metadata document. |
| `redirect_uri` | Yes | One of the registered addresses, exactly as registered. For `127.0.0.1` and `[::1]` the port may differ. `localhost` must match in full, with its port. |
| `scope` | Yes | One or more [scopes](#scopes), separated by spaces. An unknown scope refuses the whole request. |
| `code_challenge` | Yes | The PKCE challenge. |
| `code_challenge_method` | Yes | `S256`. |
| `state` | No | Returned unchanged. Use it to match the answer to your request. |
| `resource` | No | The school’s ADAM address, with or without `/mcp`. |

After the person clicks **Approve**, ADAM sends the browser to the `redirect_uri` with `code`, `state` and `iss` (the school’s ADAM address). Otherwise it sends `error`, `state` and `iss`:

| `error` | Meaning |
|---|---|
| `access_denied` | The person clicked **Deny**, or the school does not let their account connect apps. |
| `invalid_request` | The PKCE challenge is missing, or is not `S256`. |
| `invalid_scope` | No scope was asked for, or one of them does not exist. |
| `invalid_target` | `resource` is not this school’s address. |

When ADAM does not know the app, or the `redirect_uri` is not registered, it shows the person an error and does not send them back.

### Exchange the Code for Tokens

The code works once, and for 60 seconds.

```
POST /oauth/token
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code&code=...&redirect_uri=...&client_id=...&code_verifier=...
```

```json
{
    "access_token": "Yt4c...",
    "token_type": "Bearer",
    "expires_in": 3600,
    "refresh_token": "p9Xk...",
    "scope": "profile:read results:read"
}
```

An app with a secret must also send it, by the method it registered with.

### Renew the Access Token

An access token lasts one hour. A refresh token lasts 30 days.

```
POST /oauth/token
Content-Type: application/x-www-form-urlencoded

grant_type=refresh_token&refresh_token=...&client_id=...
```

The answer has a new access token and a new refresh token. Keep the new refresh token, because each one works only once. Using an old refresh token again ends all the app’s access for that person, and they must approve the app again.

When a token request is refused, `error` holds the reason and `error_description` explains it:

| Code | `error` | Meaning |
|---|---|---|
| 401 | `invalid_client` | The `client_id` is missing or unknown, the secret is wrong, or the secret was sent by a different method. |
| 400 | `invalid_grant` | The code or refresh token is wrong, expired or already used, or the `redirect_uri` or `code_verifier` does not match. |
| 400 | `invalid_request` | The code or refresh token is missing. |
| 400 | `invalid_target` | `resource` is not the address the code was issued for. |
| 400 | `unauthorized_client` | The app did not register for this grant type. |
| 400 | `unsupported_grant_type` | `grant_type` is not one of the two above. |

### Give Up Access

To end the app’s own access, for example when the person signs out of the app, send the refresh token:

```
POST /oauth/revoke
Content-Type: application/x-www-form-urlencoded

token=...&client_id=...
```

ADAM answers `200`, also when the token was already invalid. The token and revoke addresses each accept 60 requests in 5 minutes from each IP address. The authorization address accepts 30. A request over a limit is answered with `429`.

## Scopes

Ask only for the scopes the app needs. The approval page shows the person the text in the second column.

| Scope | Shown to the person as | Endpoints |
|---|---|---|
| `profile:read` | “Read your basic profile, and your children's names and grades” | [profile/me](api-portal.md#profilemeget), [portal/pupils](api-portal.md#portalpupilsget), [portal/photo](api-portal.md#portalphotoget), [portal/qrcode](api-portal.md#portalqrcodeget), [portal/pronunciation](api-portal.md#portalpronunciationget), [portal/account](api-portal.md#portalaccountget) |
| `results:read` | “Read your marks, reports and academic goals” | [portal/marks/periods](api-portal.md#portalmarksperiodsget), [portal/marks](api-portal.md#portalmarksget), [portal/breakdown](api-portal.md#portalbreakdownget), [portal/reports](api-portal.md#portalreportsget), [portal/reports/pdf](api-portal.md#portalreportspdfget), [portal/goals](api-portal.md#portalgoalsget), [portal/progress](api-portal.md#portalprogressget), [portal/subjectprogress](api-portal.md#portalsubjectprogressget), [portal/subjectgraph](api-portal.md#portalsubjectgraphget) |
| `attendance:read` | “Read your attendance and leave records” | [portal/attendance](api-portal.md#portalattendanceget), [portal/leave](api-portal.md#portalleaveget), [portal/leaveapprovals](api-portal.md#portalleaveapprovalsget), [portal/leaveoptions](api-portal.md#portalleaveoptionsget) |
| `timetable:read` | “Read your timetable, calendar and sign-ups” | [portal/calendar](api-portal.md#portalcalendarget), [portal/calendarsubscription](api-portal.md#portalcalendarsubscriptionget), [portal/printtimetables](api-portal.md#portalprinttimetablesget), [portal/printtimetable](api-portal.md#portalprinttimetableget), [portal/signups](api-portal.md#portalsignupsget), [portal/signups/family](api-portal.md#portalsignupsfamilyget) |
| `contacts:read` | “Read your teachers' contact details” | [portal/teachers](api-portal.md#portalteachersget) |
| `records:read` | “Read your merits, demerits and other records” | [portal/records](api-portal.md#portalrecordsget) |
| `messages:read` | “Read school notices and messages sent to you” | [portal/notices](api-portal.md#portalnoticesget), [portal/links](api-portal.md#portallinksget), [portal/alerts](api-portal.md#portalalertsget), [portal/messages](api-portal.md#portalmessagesget), [portal/message](api-portal.md#portalmessageget), [portal/familymessages](api-portal.md#portalfamilymessagesget), [portal/familymessage](api-portal.md#portalfamilymessageget) |
| `documents:read` | “Read your documents, agreements and stationery lists” | [portal/documents](api-portal.md#portaldocumentsget), [portal/document](api-portal.md#portaldocumentget), [portal/familydocuments](api-portal.md#portalfamilydocumentsget), [portal/familydocument](api-portal.md#portalfamilydocumentget), [portal/uploadrequests](api-portal.md#portaluploadrequestsget), [portal/familyuploadrequests](api-portal.md#portalfamilyuploadrequestsget), [portal/agreements](api-portal.md#portalagreementsget), [portal/stationery](api-portal.md#portalstationeryget) |
| `medical:read` | “Read your medical examination reports” | [portal/medical](api-portal.md#portalmedicalget), [portal/medicaltocomplete](api-portal.md#portalmedicaltocompleteget) |
| `family:read` | “Read your family's contact details and communication preferences” | [portal/family](api-portal.md#portalfamilyget), [portal/communication](api-portal.md#portalcommunicationget) |
| `birthdays:read` | “See whose birthday it is today, as your portal dashboard shows it” | [portal/birthdays](api-portal.md#portalbirthdaysget), [portal/birthdayphoto](api-portal.md#portalbirthdayphotoget) |

## Calling the API

Send the access token in the `Authorization` header, as in [Authentication](api-access-to-adam.md#authentication). Only the endpoints on the [Parent and Pupil Portal](api-portal.md#parent-and-pupil-portal) page accept it.

```
GET /api/portal/pupils
Authorization: Bearer Yt4c...
```

Start with [Portal/pupils:get](api-portal.md#portalpupilsget). It lists the pupils the app may read, with the identifiers the other endpoints need.

ADAM checks the school’s settings and the pupil’s permission group on every request. A change at the school takes effect at once, and connecting the app again does not change the answer.

### Errors

A refused request has the usual [response structure](api-access-to-adam.md#api-responses), and `response.error` gives the reason. These errors can come from every endpoint. Each endpoint lists only the errors it adds.

| Code | Error | What to do |
|---|---|---|
| 401 | “Unauthorized API Access” | The access token is missing, wrong, expired or revoked, or this person may no longer connect apps. Renew the token. If that fails, ask the person to approve the app again. |
| 403 | “The access token does not carry the … scope.” | The person did not approve this scope. Ask for approval again, with the scope. |
| 403 | “This is not a pupil you can see in the portal. …” | Use an identifier from [Portal/pupils:get](api-portal.md#portalpupilsget). |
| 403 | “This pupil appears in the portal, but the school has not allowed apps to read their information. …” | Only the school can change this. |
| 403 | “The school does not show this information for this pupil in the portal. …” | The pupil’s permission group does not have the endpoint’s portal permission. Only the school can change this. |
| 403 | “The school does not show this information in the portal for any of your children. …” | The same, for an endpoint about the family. |
| 403 | “This access token's subject is not authorised for ….” | A pupil’s app called an endpoint that is for parents only, or the pupil identifier is missing from the address. |
| 403 | “Request … is not allowed for this API token” | The school has not switched on **Allow AI agents and apps to connect (OAuth)**, or you sent an API token. |
| 400 | “Invalid number of parameters for …” | A later part of the address, such as the reporting period, is missing. |
| 400 | “Invalid parameter types provided for the API call” | An identifier after the pupil’s is not a number. |

When a new token or a new scope would help, a `401` or `403` also has a `WWW-Authenticate` header. It names the scope, and the address of `/.well-known/oauth-protected-resource`.

## Connecting an AI Agent

AI agents that support the Model Context Protocol (MCP) can connect without a separate app. Give the agent this address, with your school’s own ADAM address in front:

```
https://demo.adam.co.za/mcp
```

The agent finds the addresses, registers itself, and sends the person to the approval page. It then has one tool for each endpoint on the [Parent and Pupil Portal](api-portal.md#parent-and-pupil-portal) page that the person’s scopes allow, except [Profile/me:get](api-portal.md#profilemeget). Each entry on that page names its tool.

For developers of MCP clients:

- Send one JSON-RPC 2.0 message in each `POST`. ADAM does not accept batches. It answers in plain JSON, does not stream, and answers `405` to a `GET`.
- The protocol versions are `2024-11-05`, `2025-03-26` and `2025-06-18`. The methods are `initialize`, `ping`, `tools/list` and `tools/call`.
- A tool takes the parameters of its endpoint, by the same names. All of them are required.
- A tool returns the endpoint’s `data` as JSON text. An image comes back as image content, and any other file as an embedded resource. A file larger than 10 MB is not returned. The error gives the API address to download it from with the same access token.
- A refused call is a tool result with `isError` set to `true`, and its text is the reason. Pass the reason on to the person.
- The address accepts 600 requests in 5 minutes from each IP address.
