---
description: How ADAM administrators create, suspend and manage API tokens and document permissions, and how programs authenticate and call the ADAM API.
---

# API Access to ADAM

## Introduction the ADAM API

An API allows for another computer program to connect to ADAM to either access data stored in its database or to make
changes to that data. ADAM makes use of a “RESTful” API and returns data mostly in JSON format.

### What is a RESTful system?

REST is a technique of communicating with an API which is very common amongst web-based applications - such as ADAM.
Other programs will make one of four types of web request depending on what they are hoping to do in the database, and
include the necessary information for ADAM. ADAM then responds to that request with the appropriate data or success
code.

### How does access control work?

Access to the ADAM database is controlled using a token system. These are essentially random passwords that are created
which are shared only with the other program that wishes to access the API. Because these tokens are really only meant
to be used by a computer, it is not important that they are memorable or easy to type. In fact, ADAM will generate a
random set of characters to be used as the API key and you are strongly encouraged to make use of the suggested token.

> [!WARNING]
> It is vitally important that the token is kept confidential between the person issuing it and the person using it.
> Anyone who knows the token will be able to access the API. Please read
> the [Best Practices](#best-practice-security-principals) section for further information.

Each API token can be given access to one or more [API resources](#api-resources). Anyone who knows the API token can
access all the resources that have been allocated to that token.

A token gives access on behalf of the school. An app or AI agent that reads what one parent or pupil sees in the portal
does not use a token: that person approves the app instead. See [Connected Apps](api-connected-apps.md#connected-apps).

API tokens can be revoked at any point and can have their resources changed and added to over time. A token can also be
**suspended** — temporarily blocked without deleting it — and later **reactivated**. Any changes you make to the token
and its API resource assignments will take place immediately.

## Managing API Tokens in ADAM

In ADAM: Navigate to **Administration → Security → Manage API Tokens**.

A list of existing API tokens will be shown. Click on **Add new API Token** to begin the process of creating a new
Token.

![The Manage API Tokens form for a new token, showing the generated Token value, a Resources list with endpoints such as APIRequests/test/get, a Notes field and the Save Token button](assets/screenshots/api-access-to-adam/api-access-to-adam-01.png)

1. A random 30-character **token** will be generated. This should be left unmodified unless you have a very specific
   reason to do so. Once set, token values cannot be changed. If you need to change the token, you must delete the
   existing endpoint and create a new one.
2. Select the appropriate **resources** to allow the token to access. Hold down the “Ctrl” key on your keyboard to allow
   you to select multiple resources by then clicking on those resources while holding down that button.
3. Add **notes**. They are required. Name the service that uses the token, for example “Timetabling system”. ADAM
   shows these notes in its change history as the name of whoever made a change through the token (see
   [Changes Made Through a Token](#changes-made-through-a-token)).
4. Click on **Save Token**.

> [!WARNING]
> The random 30 character token must be kept secret since it will allow anyone who knows it access to the data stored in
> the ADAM database. It will need to be shared with the integration provider and great care should be taken with how they
> are provided the API key. We strongly recommend against sending this information via email or other unsecured means.

### Managing Existing Tokens

In the table of existing API tokens, each row has a **Status** column and an **Actions** column. The **Status** column
shows whether the token is currently **Active** or **Suspended**. In the **Actions** column you have the option to
**edit**, **delete**, **regenerate**, and — depending on the current status — **suspend** or **reactivate** the API
token.

**Edit** allows you to change the **Resources** and **Notes** associated with an endpoint, but does not allow you to
edit the Token.

**Regenerating** a token will create a new random value for the token but will keep your resources and notes the same.
If you do regenerate a token, please remember to update your external systems with the new token.

**Deleting** the token will remove it from the list and it will no longer be available for use. Systems that rely on the
resources will no longer have access to the data supplied by ADAM. Deleting a token also deletes its
[Data Query secrets](api-data-query.md#create-a-data-query-secret).

### Suspending and Reactivating Tokens

Suspending a token is a reversible alternative to deleting it. A suspended token is kept in the list, together with all
its resources and notes, but is rejected by the API until it is reactivated. This is useful when you need to stop a
service from accessing ADAM temporarily — for example while you investigate unexpected activity — without losing the
token and having to reconfigure the external system with a new one later.

![The Manage API Tokens list with Token, Resources, Notes, Modified, Staff Member, Status and Actions columns, two Active tokens, and the suspend button circled in the first row](assets/screenshots/api-access-to-adam/api-access-to-adam-05.png)

To suspend an active token, click **suspend** in the **Actions** column of that token’s row. You will be asked to
confirm with the message “Suspend API token? This immediately blocks all requests using this token.” Once confirmed,
the token’s **Status** changes to **Suspended** and ADAM shows the message “The API token has been suspended.”

A suspended token is clearly marked in the list, and its **Actions** column offers **reactivate** in place of
**suspend**.

![The Manage API Tokens list showing a token with the Status Suspended, and the reactivate button circled in its Actions column](assets/screenshots/api-access-to-adam/api-access-to-adam-06.png)

To bring a suspended token back into use, click **reactivate** in the **Actions** column of that token’s row. Its
**Status** returns to **Active** and ADAM shows the message “The API token has been reactivated.”

> [!NOTE]
> Suspending and reactivating a token both take effect immediately. Because the token value itself is unchanged, you
> do not need to update your external systems when you reactivate a token — it simply starts working again.

> [!WARNING]
> While a token is suspended, any request that uses it is refused as though the token had no access to the resource,
> and the calling system receives a “403 Forbidden” response. Make sure the service that relies on the token is
> prepared to handle being blocked before you suspend it.

The difference between the two ways of stopping a token is important:

- **Suspend** is temporary and fully reversible. The token, its resources and its notes are all kept, and access can be
  restored at any time by reactivating it.
- **Delete** is permanent and cannot be undone. The token is removed from the list entirely and cannot be recovered; a
  new token would have to be created and shared with the external system.

### Changes Made Through a Token

When a program changes information in ADAM through a token, ADAM records the change against that token. Wherever ADAM
shows who made a change — for example the **Changed by** column on a class’s **History** tab, or the **Changed By**
column of a [change log notification](change-log-notifications.md#change-log-notifications) — the token is named by its
notes, as **API:** followed by the notes. A token with the notes “Timetabling system” appears as
**API: Timetabling system**.

The **API:** in front of the notes is always shown, so a change made through a token is never mistaken for a change
made by a person, even when the notes read like a person’s name.

A token that was created before notes were required, and had none, has the notes **API Token #** followed by the
token’s number, for example “API Token #7”. Its changes appear as **API: API Token #7**. Edit those notes to name the
service that uses the token.

The name is looked up each time the history is shown. If you edit a token’s notes, the new notes name every change the
token has made, including earlier ones. If you delete a token, its notes are deleted with it, and its changes then
appear as **API: Token #** followed by the token’s number. Suspending a token keeps its notes.

Changes made through a token before ADAM started recording the token are shown as **Unknown**.

### Document Category Permissions

A token that works with documents needs a second set of permissions. For each document category, you choose which
document endpoints the token may call on it. This applies to the [Documents](api-documents.md) endpoints, and to the
endpoints that attach documents to an [online application](api-applications.md#applicationsdocumentspost).
[`Documents/categories:get`](api-documents.md#documentscategoriesget) is the exception: it needs no permission of its
own, and lists the categories on which the token may call at least one endpoint.

In ADAM: Navigate to **Administration → Document Repository → Edit API token permissions**, or to
**Administration → Document Repository → Edit API token permissions**. Both open the same page, and both need the
**Assign API tokens** permission, the same one that **Manage API Tokens** needs.

ADAM lists every token whose resources include at least one document endpoint. The **Document Endpoints** column shows
which ones it holds. A token appears here only after you have given it a document endpoint under
[Managing API Tokens in ADAM](#managing-api-tokens-in-adam).

Click **Edit Permissions** in the **Actions** column of a token’s row. ADAM shows a grid with one row for each document
category, grouped under **Families**, **Pupils**, **Site** and **Staff**. There is one column for each document endpoint
the token holds, such as `documents/list:get` or `documents/upload:post`. Tick a box to let the token call that endpoint
on that category, then click **Save Permissions**.

![The document category permissions grid, with one row per category under Families and Pupils and columns for documents/list:get, document:get, download:get, upload:post and document:patch, with Admissions ticked in every column](assets/screenshots/api-access-to-adam/api-access-to-adam-07.png)

In this example, the token may list, read and download documents in four categories. In **Admissions** it may also
upload documents, and rename or move them.

- **A tick allows one endpoint on one category, and nothing else.** A token that may upload documents into a category
  cannot rename, move or delete them unless `documents/document:patch` or `documents/document:delete` is also ticked on
  that category.
- **A tick covers only the category it is on**, not the categories under it. Tick each subcategory the token needs. The
  grid does not indent subcategories under their parent, so check the category list in the
  [Document Repository](document-repository.md#categories) if you are unsure which is which.
- **Moving a document** to another category with `documents/document:patch` needs that tick on the document’s current
  category and on the category it moves to.
- **Removing a document endpoint** from a token on **Manage API Tokens** also removes that endpoint’s ticks. If you give
  the endpoint back to the token later, no categories are ticked for it, and you must tick them again.

> [!NOTE]
> This page used to have a **Read**, **Add** and **Delete** tick box for each category. When ADAM changed to one column
> per endpoint, it converted every token’s permissions, so each token can do exactly what it could before. A **Read**
> tick became ticks for `documents/list:get`, `documents/document:get` and `documents/download:get`. An **Add** tick
> became ticks for `documents/upload:post`, `documents/document:patch`, `applications/documents:post` and
> `applications/documents:put`. A **Delete** tick became ticks for `documents/document:delete` and
> `applications/documents:delete`. Only the endpoints the token held were ticked. Because **Add** used to allow
> renaming, moving and replacing documents as well as adding them, review the converted ticks and clear the ones the
> token does not need.

## Best Practice Security Principals

The following are provided as best practice guidelines for managing API tokens.

1. Treat API Tokens as **top secret**. Do not send them via email and do not publish them in a place where they could be
   accessed by unauthorised personnel. API access can expose sensitive data. Allowing an API token to fall into the
   wrong hands could expose personal information about the users of your system and this would be considered an offence
   under the “Protection of Personal Information Act” (POPIA). Access to such personal information could become a
   security and safety issue.
2. Each entity (e.g. a program that is accessing data from ADAM) should have its **own** token or tokens. Tokens should
   never be shared between entities. If another entity requires access to the same data, give it a new token. This
   allows you to revoke each token individually and stop one program from accessing the data without affecting any other
   programs.
3. Programmers integrating with the ADAM API should not, under any circumstances, include API tokens in their source
   code and should always fetch them from some form of access controlled data storage.

## API Interactions

### Authentication

All API requests should be authenticated using a Bearer Token.

**Example:**

Authenticating with the token value svyzBvkuuXLdJwV7YcdYsQFVX5ha54 would yield the following header:

```
Authorization: Bearer svyzBvkuuXLdJwV7YcdYsQFVX5ha54
```

ADAM also accepts HTTP Basic authentication, with any username and the token as the password. Authenticating with the
username `apitoken` and the token value `svyzBvkuuXLdJwV7YcdYsQFVX5ha54` would yield the following header:

```
Authorization: Basic YXBpdG9rZW46c3Z5ekJ2a3V1WExkSndWN1ljZFlzUUZWWDVoYTU0
```

### API Requests

All API requests, as listed under [API Resources](#api-resources), should be prefixed with the “api” folder to make the URL end-point:

```
https://*adam.example.com*/api/
```

The remainder of the URL generally consists of a module name, a data set and zero or more parameters. These should all
be in lower-case. For example:

```
https://demo.adam.co.za/api/request/test/parameter
```

Parameters should
be “[percent encoded](https://www.w3schools.com/tags/ref_urlencode.asp)”.
Spaces should be encoded as %20 and not as a “+”.

A `GET` request to this API end-point would require token access to the resource: request/test:get. Note that without
specifically assigned access, access to the resource - even this test resource - will be denied.

### API Responses

All responses will be returned within JSON objects. The basic structure of these objects is:

```json
{
  "data": null,
  "message": "",
  "response": {
    "error": "",
    "code": 200
  }
}
```

Any response which does not have these properties as listed above, MUST be treated as invalid.

The contents of the **data** attribute will depend on the API endpoint being interrogated.

The **message** attribute contains a human-readable message which, in most cases, describes the data set that has been
returned. This is intended for debugging and may change unpredictably with future versions of ADAM.

The **response code** should mirror the HTTP response code which will be descriptive of the success or failure of the
call. The **error** attribute will provide a human-readable description of the error. The error message is not intended
to be interpreted by machines.

## API Resources

The ADAM API is organised by module. Each page below documents the endpoints for one area of ADAM.

- [Absentees](api-absentees.md)
- [Assessment](api-assessment.md)
- [Calendar](api-calendar.md)
- [Classes](api-classes.md)
- [Connected Apps](api-connected-apps.md)
- [Data Query](api-data-query.md)
- [DevMan Export](api-devman-export.md)
- [Documents](api-documents.md)
- [Families](api-families.md)
- [Family Relationships](api-family-relationships.md)
- [Messaging Logs](api-messaging-logs.md)
- [Online Applications](api-applications.md)
- [Parent and Pupil Portal](api-portal.md)
- [Psychometric](api-psychometric.md)
- [Pupils](api-pupils.md)
- [Records and Points](api-records-and-points.md)
- [Registration](api-registration.md)
- [Reporting](api-reporting.md)
- [Subjects](api-subjects.md)
- [Other Endpoints](api-other-endpoints.md)

### OpenAPI Specification

The same endpoints are published as an [OpenAPI 3.1 specification](https://help.adam.co.za/openapi.json), which
tools such as Postman and Insomnia, client-code generators and AI coding assistants can read directly. It is generated
from these pages every time the manual is published, so the two always agree. Each operation's description is the
entry from these pages, and its `x-adam-permission` names the resource to grant to a token, such as
`pupils/image:get`. An operation for the parent and pupil portal names a scope instead. Set the server's `host` to your school's ADAM address.

## Trying the API

Developers can create their own token on the ADAM demonstration site, without logging in. See
[Trying the API on the Demo Site](api-demo-site.md#trying-the-api-on-the-demo-site).

## Specific Integration Requirements

Please see the [Third Party Integration](third-party-integration.md#third-party-integration) section in this documentation.
