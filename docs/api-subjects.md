---
description: API endpoints for listing the ADAM subjects with active class registrations for one or several grades, and the DBE’s official subjects.
api_prefixes:
  - subjects
---

# Subjects

Use these endpoints to list the subjects available for one grade or for several grades, and the official subjects of the Department of Basic Education (DBE).

All endpoints on this page are under `/api/subjects/`.

See [Authentication](api-access-to-adam.md#authentication) for how to send your API token.

### Subjects/get_by_grades:get

Returns subjects available for one or more grades.

#### Request {#subjectsgetbygradesget-request}

```
GET /api/subjects/get_by_grades/<grades>
```

#### Parameters {#subjectsgetbygradesget-parameters}

- `<grades>`: Comma-separated list of grade identifiers (required)

#### Response {#subjectsgetbygradesget-response}

Data attribute contains an array of subjects valid for the specified grades that have active class registrations.

### Subjects/get_by_grade:get

Returns subjects available for a single grade.

#### Request {#subjectsgetbygradeget-request}

```
GET /api/subjects/get_by_grade/<grade>
```

#### Parameters {#subjectsgetbygradeget-parameters}

- `<grade>`: Grade identifier (required)

#### Response {#subjectsgetbygradeget-response}

Data attribute contains an array of subjects for the specified grade with active class registrations.

### Subjects/dbe:get

Returns the DBE’s official subject list, in order of name. These are the subjects that a school’s own subjects are linked to for promotion rules and the SA-SAMS export. See [DBE subject codes](glossary.md#dbe-subject-code).

#### Request {#subjectsdbeget-request}

```
GET /api/subjects/dbe
```

#### Parameters {#subjectsdbeget-parameters}

This endpoint takes no parameters.

#### Response {#subjectsdbeget-response}

```json
{
    "data": [
        {
            "id": 24,
            "name": "Mathematics"
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

`id` is ADAM’s identifier for the DBE subject. It is not the DBE’s subject code.
