---
description: The endpoints that a connected app or AI agent uses to read what one parent or pupil sees in the ADAM portal, with their scopes, permissions and errors.
api_prefixes:
  - portal
  - profile
---

# Parent and Pupil Portal

Use these endpoints to read what one parent or pupil sees in the portal, such as marks, reports, attendance and messages. They are all read-only.

All endpoints on this page are under `/api/portal/`, except `/api/profile/me`.

> [!IMPORTANT]
> These endpoints do not work with an API token that a school creates on **Manage API Tokens**. They need an access token that a parent or pupil approved for your app. See [Connected Apps](api-connected-apps.md#connected-apps) for what the school must switch on, how to get the token, and the [errors](api-connected-apps.md#errors) that every endpoint can return.

## How to Read the Entries

The **Access** section of each entry gives:

- **Scope**: the [scope](api-connected-apps.md#scopes) that the person must approve for the app.
- **Connection**: whether a parent’s or a pupil’s access token can call the endpoint.
- **Portal permission**: the permission that the pupil’s [permission group](security-administration-for-families-and-pupils.md#managing-permissions) needs. The **Families** box counts for a parent’s token, and the **Pupils** box for a pupil’s token. The group also needs **Pupil appears in portal** and **Connect apps and AI agents**.
- **AI agent tool**: the name of the same endpoint for an [AI agent](api-connected-apps.md#connecting-an-ai-agent).

All parameters are part of the address, and all of them are required. Dates and times are in the school’s own time zone, as `YYYY-MM-DD` and `YYYY-MM-DD HH:MM:SS`. The examples show invented people.

## The Person and the Pupils

Start here. These endpoints say who approved the app and which pupils it may read.

### Profile/me:get

Returns who the app is connected as: a family or a pupil.

#### Access {#profilemeget-access}

- Scope: `profile:read`
- Connection: parent or pupil
- Portal permission: none needed
- AI agent tool: none. `list_pupils` tells an agent who it can ask about

#### Request {#profilemeget-request}

```
GET /api/profile/me
```

#### Parameters {#profilemeget-parameters}

This endpoint takes no parameters.

#### Response {#profilemeget-response}

```json
{
    "data": {
        "type": "family",
        "id": 531,
        "name": "Mr Themba Nkosi"
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `type` | `family` for a parent, or `pupil`. |
| `id` | The identifier of the family or the pupil. |
| `name` | For a family, the title and name of the parent who approved the app, whether that is the first or the second parent. For a pupil, their first and last names. |
| `grade` | Only for a pupil. The grade as a number, or `null`. |

The answer does not list a family’s children. Use [Portal/pupils:get](#portalpupilsget) for that.

### Portal/pupils:get

Lists the pupils the app may ask about: for a parent, their children who appear in the portal, and for a pupil, themselves.

#### Access {#portalpupilsget-access}

- Scope: `profile:read`
- Connection: parent or pupil
- Portal permission: none needed
- AI agent tool: `list_pupils`

#### Request {#portalpupilsget-request}

```
GET /api/portal/pupils
```

#### Parameters {#portalpupilsget-parameters}

This endpoint takes no parameters.

#### Response {#portalpupilsget-response}

```json
{
    "data": [
        {
            "id": 5250,
            "name": "Lindiwe Nkosi",
            "grade": "Grade 10",
            "admin_number": "55012",
            "tools": [
                "get_attendance",
                "list_reports",
                "get_report_pdf"
            ],
            "unavailable": null
        },
        {
            "id": 5871,
            "name": "Sipho Nkosi",
            "grade": "Grade 7",
            "admin_number": null,
            "tools": [],
            "unavailable": "This pupil appears in the portal, but the school has not allowed apps to read their information. Only the school can change this; reconnecting the app will not."
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `id` | The pupil’s identifier. The other endpoints take it as `<pupil>`. |
| `name` | The pupil’s first and last names. |
| `grade` | The name of the pupil’s grade. |
| `admin_number` | The administration number, or `null` when the pupil has none or the permission group does not have **View administration number**. |
| `tools` | The endpoints the app may call for this pupil, by the name of their AI agent tool. It depends on the scopes the person approved and on the pupil’s permission group. |
| `unavailable` | `null` when the app may read the pupil. Otherwise it is the reason why not, and every other endpoint refuses this pupil. |

A child whom the school does not show in the portal is left out of the list.

### Portal/photo:get

Returns the pupil’s current photograph.

#### Access {#portalphotoget-access}

- Scope: `profile:read`
- Connection: parent or pupil
- Portal permission: **Pupil appears in portal**
- AI agent tool: `get_pupil_photo`

#### Request {#portalphotoget-request}

```
GET /api/portal/photo/<pupil>
```

#### Parameters {#portalphotoget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalphotoget-response}

Returns an image file, not a JSON object. The `Content-Type` header gives the type of the photograph that the school uploaded.

#### Errors {#portalphotoget-errors}

| Code | Meaning |
|---|---|
| 404 | The pupil has no photograph. |

### Portal/qrcode:get

Returns the QR code that ADAM’s scanners read to identify the pupil. See [Accessing the QR Code](parent-and-pupil-portal.md#accessing-the-qr-code).

#### Access {#portalqrcodeget-access}

- Scope: `profile:read`
- Connection: parent or pupil
- Portal permission: **View QR Code**
- AI agent tool: `get_qr_code`

#### Request {#portalqrcodeget-request}

```
GET /api/portal/qrcode/<pupil>
```

#### Parameters {#portalqrcodeget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalqrcodeget-response}

Returns an image file in PNG format, not a JSON object.

#### Errors {#portalqrcodeget-errors}

| Code | Meaning |
|---|---|
| 404 | ADAM could not draw the code. |

### Portal/pronunciation:get

Says whether a recording of the pupil’s name has been made, and whether the school has approved it. See [Name Pronunciations](name-pronunciations.md).

#### Access {#portalpronunciationget-access}

- Scope: `profile:read`
- Connection: parent or pupil
- Portal permission: **Record name pronunciation**
- AI agent tool: `get_name_pronunciation_status`

#### Request {#portalpronunciationget-request}

```
GET /api/portal/pronunciation/<pupil>
```

#### Parameters {#portalpronunciationget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalpronunciationget-response}

```json
{
    "data": {
        "recorded": true,
        "approved": false,
        "status": "Waiting for the school to approve the recording."
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `recorded` | `true` when there is a recording. |
| `approved` | `true` when the school has approved it. |
| `status` | The same information as a sentence. |

### Portal/account:get

Returns the security details of the account that approved the app: a warning about the password, the passkeys, and the connected apps.

#### Access {#portalaccountget-access}

- Scope: `profile:read`
- Connection: parent or pupil
- Portal permission: none needed
- AI agent tool: `get_account_security`

#### Request {#portalaccountget-request}

```
GET /api/portal/account
```

#### Parameters {#portalaccountget-parameters}

This endpoint takes no parameters.

#### Response {#portalaccountget-response}

```json
{
    "data": {
        "weak_password": false,
        "passkeys": 1,
        "passkey_list": [
            {
                "label": "Themba’s phone",
                "created": "2026-08-03 18:22:10",
                "last_used": "2026-12-01 07:15:44"
            }
        ],
        "connected_apps": [
            {
                "app": "Homework Planner",
                "permissions": [
                    "Read your marks, reports and academic goals"
                ],
                "last_used": "2026-12-01 16:02:31"
            }
        ]
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `weak_password` | `true` when the person’s password is on a list of breached passwords. The portal shows the same warning. |
| `passkeys` | The number of passkeys the person has. |
| `passkey_list` | Each passkey’s `label`, and when it was `created` and `last_used`. `last_used` is `null` when it has not been used. |
| `connected_apps` | Each connected app: its name (`app`), the text of its scopes (`permissions`), and `last_used`, which is `null` when it has not been used. For a parent, this includes the apps the other parent in the family connected. |

The password and passkeys are those of the parent who approved the app, not of the other parent.

## Marks, Reports and Goals

### Portal/marks/periods:get

Lists the reporting periods whose mark book the portal opens for a pupil, oldest first.

#### Access {#portalmarksperiodsget-access}

- Scope: `results:read`
- Connection: parent or pupil
- Portal permission: **View the current term's marks** or **View archived terms' marks**
- AI agent tool: `list_mark_book_periods`

#### Request {#portalmarksperiodsget-request}

```
GET /api/portal/marks/periods/<pupil>
```

#### Parameters {#portalmarksperiodsget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalmarksperiodsget-response}

```json
{
    "data": [
        {
            "period": 47,
            "name": "Term 3 2026",
            "current": false,
            "published": true
        },
        {
            "period": 48,
            "name": "Term 4 2026",
            "current": true,
            "published": false
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `period` | The reporting period’s identifier. |
| `name` | Its name. |
| `current` | `true` while the period is current. |
| `published` | `true` when the school has published the period’s results. |

With only **View the current term's marks**, the list has only current periods. A period also has to be shown in the portal, and its mark book has to be switched on for the pupil’s grade.

### Portal/marks:get

Returns a pupil’s mark book for one reporting period, by subject and assessment category.

#### Access {#portalmarksget-access}

- Scope: `results:read`
- Connection: parent or pupil
- Portal permission: **View the current term's marks** or **View archived terms' marks**
- AI agent tool: `get_mark_book`

#### Request {#portalmarksget-request}

```
GET /api/portal/marks/<pupil>/<period>
```

#### Parameters {#portalmarksget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).
- `<period>`: A reporting period’s identifier (required), from [Portal/marks/periods:get](#portalmarksperiodsget).

#### Response {#portalmarksget-response}

```json
{
    "data": {
        "period": 48,
        "name": "Term 4 2026",
        "provisional": true,
        "subjects": [
            {
                "subject": "Mathematics",
                "teacher": "Mr John Smith",
                "teacher_email": "jsmith@school.example.com",
                "result": null,
                "withheld_until": "2026-11-20 14:00",
                "categories": [
                    {
                        "category": "Tests",
                        "result": null,
                        "withheld_until": "2026-11-20 14:00",
                        "assessments": [
                            {
                                "id": 9012,
                                "assessment": "Trigonometry",
                                "date": "2026-10-14",
                                "group": null,
                                "absent": false,
                                "mark": 42,
                                "total": 50,
                                "percentage": 84,
                                "comment": "Well prepared.",
                                "withheld_until": null
                            },
                            {
                                "id": 9077,
                                "assessment": "Statistics",
                                "date": "2026-11-10",
                                "group": null,
                                "absent": true,
                                "mark": null,
                                "total": 40,
                                "percentage": null,
                                "comment": null,
                                "withheld_until": "2026-11-20 14:00:00"
                            }
                        ]
                    }
                ]
            }
        ]
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `period` | The reporting period’s identifier. `name` is its name. |
| `provisional` | `true` until the school publishes the period’s results. |
| `subjects` | One object for each class with something to show, in the school’s subject order. `subject` is the subject’s name, and `teacher` is the teacher’s. `teacher_email` is `null` when the teacher has no valid email address. |
| `result` | The subject’s or category’s result, such as `"72%"`. It is `null` when there is no result, when the school does not show averages in the portal at this stage, and while a mark in it is withheld. |
| `withheld_until` | `null`, or the date and time at which the mark or result is released. |
| `categories` | One object for each assessment category. `category` is its name. |
| `assessments` | The assessments in the category. |
| `id` | The assessment’s identifier. `assessment` is its description, and `date` is its date. |
| `group` | The name of the assessment’s group, or `null`. |
| `absent` | `true` when the pupil was absent. Use it only when `withheld_until` is `null`. |
| `mark` | The mark. `null` while it is withheld, for an absent pupil, and for an assessment that is not recorded in marks. |
| `total` | The highest possible mark. `null` for an assessment that is not recorded in marks. |
| `percentage` | The mark as a percentage, rounded to a whole number, or `null` for the same reasons as `mark`. |
| `comment` | The teacher’s comment. `null` while the mark is withheld. |

#### Errors {#portalmarksget-errors}

| Code | Meaning |
|---|---|
| 403 | “The portal does not open this period's mark book for this pupil. …” |

### Portal/breakdown:get

Returns a pupil’s mark for each question of one assessment, with the learning outcome that the question assesses.

#### Access {#portalbreakdownget-access}

- Scope: `results:read`
- Connection: parent or pupil
- Portal permission: **View the current term's marks** or **View archived terms' marks**
- AI agent tool: `get_assessment_breakdown`

#### Request {#portalbreakdownget-request}

```
GET /api/portal/breakdown/<pupil>/<assessment>
```

#### Parameters {#portalbreakdownget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).
- `<assessment>`: An assessment’s identifier (required), from the `id` of an assessment in [Portal/marks:get](#portalmarksget).

#### Response {#portalbreakdownget-response}

```json
{
    "data": [
        {
            "question": "Question 1",
            "learning_outcome": "Trigonometric identities",
            "mark": 18,
            "level": null,
            "total": 20
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `question` | The question’s description. |
| `learning_outcome` | The learning outcome, or an empty string. |
| `mark` | The pupil’s mark. |
| `level` | The level given, or `null`. |
| `total` | The highest possible mark. |

#### Errors {#portalbreakdownget-errors}

| Code | Meaning |
|---|---|
| 403 | “The portal does not show this assessment's mark for this pupil: …” The mark is not released yet, the pupil was absent, or the assessment is not in a mark book that the portal opens. |

### Portal/reports:get

Lists a pupil’s published reports, newest first, and the reports still to come.

#### Access {#portalreportsget-access}

- Scope: `results:read`
- Connection: parent or pupil
- Portal permission: **View most recent report** or **View archived terms' reports**
- AI agent tool: `list_reports`

#### Request {#portalreportsget-request}

```
GET /api/portal/reports/<pupil>
```

#### Parameters {#portalreportsget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalreportsget-response}

```json
{
    "data": {
        "published": [
            {
                "period": 47,
                "name": "Term 3 2026",
                "published": "2026-10-02 12:00:00",
                "term_result": "74% (6)",
                "ytd_result": "71%"
            }
        ],
        "upcoming": [
            {
                "period": 48,
                "name": "Term 4 2026",
                "available_from": "2026-12-09 12:00:00"
            }
        ]
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `published` | The reports the portal lets the person open. With only **View most recent report**, this is the latest report. Its own `published` property is the date and time the report was published. |
| `period` | The reporting period’s identifier. `name` is its name. |
| `term_result` | The pupil’s average for the term, with its symbol, or `null`. It needs **Show the term's averages on the reporting screen**. |
| `ytd_result` | The pupil’s average for the year to date, or `null`. It needs **Show the YTD averages on the reporting screen**. |
| `upcoming` | Reports that the school has not published yet. It is empty when the permission group does not have **View most recent report**. |
| `available_from` | The date and time at which the report is published. |

### Portal/reports/pdf:get

Returns one of a pupil’s published reports as a PDF.

#### Access {#portalreportspdfget-access}

- Scope: `results:read`
- Connection: parent or pupil
- Portal permission: **View most recent report** or **View archived terms' reports**
- AI agent tool: `get_report_pdf`

#### Request {#portalreportspdfget-request}

```
GET /api/portal/reports/pdf/<pupil>/<period>
```

#### Parameters {#portalreportspdfget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).
- `<period>`: A reporting period’s identifier (required), from the `published` list of [Portal/reports:get](#portalreportsget).

#### Response {#portalreportspdfget-response}

Returns the report as a binary PDF document, not a JSON object.

#### Errors {#portalreportspdfget-errors}

| Code | Meaning |
|---|---|
| 403 | “The portal does not show this pupil's report for this period. …” |
| 404 | ADAM has no report to send for this period. |

### Portal/goals:get

Lists a pupil’s [academic goals](goal-setting.md#goal-setting) by reporting period and subject.

#### Access {#portalgoalsget-access}

- Scope: `results:read`
- Connection: parent or pupil
- Portal permission: any one of **View academic goals**, **Capture academic goals**, **View the current term's marks** or **View archived terms' marks**
- AI agent tool: `list_academic_goals`

#### Request {#portalgoalsget-request}

```
GET /api/portal/goals/<pupil>
```

#### Parameters {#portalgoalsget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalgoalsget-response}

```json
{
    "data": {
        "goals": [
            {
                "period": 48,
                "period_name": "Term 4 2026",
                "subject": "Mathematics",
                "target": 80,
                "strategy": "One past paper every week.",
                "teacher_comment": "A good plan."
            }
        ],
        "open_for_goal_setting": [
            {
                "period": 48,
                "name": "Term 4 2026"
            }
        ]
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `goals` | One object for each goal. |
| `period` | The reporting period’s identifier. `period_name` is its name. |
| `subject` | The subject’s name. |
| `target` | The percentage the pupil is aiming for. |
| `strategy` | What the pupil wrote about how to reach it. |
| `teacher_comment` | The teacher’s comment that the portal shows. |
| `open_for_goal_setting` | The periods in which goals can still be set in the portal, each with its identifier (`period`) and `name`. It is empty without **Capture academic goals**. |

With **View academic goals**, the list has the goals of every period. Otherwise it has the goals of periods that are open for goal setting, and of periods whose mark book the portal opens.

### Portal/progress:get

Returns a graph of a pupil’s result in each subject over the terms that the portal shows, with one line for each subject. See [What Parents and Pupils See](progress-graphs.md#what-parents-and-pupils-see) for which terms these are.

#### Access {#portalprogressget-access}

- Scope: `results:read`
- Connection: parent or pupil
- Portal permission: **View longitudinal progress graph**
- AI agent tool: `get_progress_graph`

#### Request {#portalprogressget-request}

```
GET /api/portal/progress/<pupil>
```

#### Parameters {#portalprogressget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalprogressget-response}

Returns an image file, 700 pixels wide, not a JSON object. The `Content-Type` header gives its type.

#### Errors {#portalprogressget-errors}

| Code | Meaning |
|---|---|
| 404 | There is no graph to draw. |

### Portal/subjectprogress:get

Lists the subjects that have a progress graph for a pupil: the academic subjects on the latest report that the portal’s graphs may show.

#### Access {#portalsubjectprogressget-access}

- Scope: `results:read`
- Connection: parent or pupil
- Portal permission: **View subject progress graphs**
- AI agent tool: `list_subject_progress_graphs`

#### Request {#portalsubjectprogressget-request}

```
GET /api/portal/subjectprogress/<pupil>
```

#### Parameters {#portalsubjectprogressget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalsubjectprogressget-response}

```json
{
    "data": [
        {
            "subject": 7,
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

| Property | Description |
|---|---|
| `subject` | The subject’s identifier. |
| `name` | Its name. |

### Portal/subjectgraph:get

Returns a graph of a pupil’s result in one subject, against the results of the grade, over the terms that the portal shows. See [What Parents and Pupils See](progress-graphs.md#what-parents-and-pupils-see) for which terms these are.

#### Access {#portalsubjectgraphget-access}

- Scope: `results:read`
- Connection: parent or pupil
- Portal permission: **View subject progress graphs**
- AI agent tool: `get_subject_progress_graph`

#### Request {#portalsubjectgraphget-request}

```
GET /api/portal/subjectgraph/<pupil>/<subject>
```

#### Parameters {#portalsubjectgraphget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).
- `<subject>`: A subject’s identifier (required), from [Portal/subjectprogress:get](#portalsubjectprogressget).

#### Response {#portalsubjectgraphget-response}

Returns an image file, 700 pixels wide, not a JSON object. The `Content-Type` header gives its type.

#### Errors {#portalsubjectgraphget-errors}

| Code | Meaning |
|---|---|
| 404 | The subject is not in the list, or there is no graph to draw. |

## Attendance and Leave

### Portal/attendance:get

Returns a pupil’s absentee records, newest first, and the number of days for each reason.

#### Access {#portalattendanceget-access}

- Scope: `attendance:read`
- Connection: parent or pupil
- Portal permission: **View absentee records**
- AI agent tool: `get_attendance`

#### Request {#portalattendanceget-request}

```
GET /api/portal/attendance/<pupil>
```

#### Parameters {#portalattendanceget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalattendanceget-response}

```json
{
    "data": {
        "days_by_reason": {
            "Ill": 2
        },
        "days": [
            {
                "date": "2026-09-08",
                "reason": "Ill",
                "notes": "Flu",
                "recorded_by": "Mrs Anne Bell"
            },
            {
                "date": "2026-09-07",
                "reason": "Ill",
                "notes": "",
                "recorded_by": null
            }
        ]
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `days_by_reason` | An object with each reason and its number of days. It is an empty array when there are no days. |
| `days` | One object for each day recorded. |
| `date` | The day. |
| `reason` | The reason’s description. It is `Present` on a day the pupil was present. |
| `notes` | The notes recorded with it. |
| `recorded_by` | The staff member who recorded it, or `null`. |

Days on which the pupil was present are included only when the school records attendance automatically.

### Portal/leave:get

Lists a pupil’s [leave requests](leave-module.md#leave-module), past and upcoming, and the leave they have left.

#### Access {#portalleaveget-access}

- Scope: `attendance:read`
- Connection: parent or pupil
- Portal permission: **View Leave History**
- AI agent tool: `list_leave_requests`

#### Request {#portalleaveget-request}

```
GET /api/portal/leave/<pupil>
```

#### Parameters {#portalleaveget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalleaveget-response}

```json
{
    "data": {
        "balances": [
            {
                "leave_type": "Full Weekend Leave",
                "lastallocated": "2026-07-20 00:00:00",
                "resetbalance": "4",
                "changeamnt": "0",
                "used": "1",
                "upcoming": "1",
                "remaining": "2"
            }
        ],
        "requests": [
            {
                "leave_type": "Full Weekend Leave",
                "leaving": "2026-10-18 14:15:00",
                "returning": "2026-10-20 18:30:00",
                "destination": "Home",
                "host": "Parents",
                "host_contact": "083 555 0142",
                "notes": "",
                "status": "Approved",
                "parent_approval": "Approved",
                "school_approval": "Approved",
                "approval_notes": "",
                "requested_on": "2026-10-15 10:37:01"
            }
        ]
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `balances` | One object for each leave type that has a limit. It is empty when the school limits no leave. |
| `lastallocated` | When leave was last allocated, or `N/A`. `resetbalance` is the number allocated. |
| `changeamnt` | Increases and decreases since then. |
| `used` | Leave taken. `upcoming` is approved leave that is still to come, and `remaining` is what is left. All of these are strings. |
| `requests` | One object for each leave request. |
| `leave_type` | The leave type. |
| `leaving` | The date and time of departure. `returning` is the same for the return. |
| `destination` | Where the pupil is going. `host` is the person they are staying with, and `host_contact` is that person’s contact details. |
| `notes` | The notes made with the request. `approval_notes` are those made with the answer. |
| `status` | The outcome: `Approved`, `Pending`, `Denied`, `Cancelled` or `Not Required`. |
| `parent_approval` | The parents’ answer: one of the same values, or `School Override`. |
| `school_approval` | The school’s answer: one of the values of `status`. |
| `requested_on` | The date and time of the request. |

### Portal/leaveapprovals:get

Lists the family’s leave requests that need a parent’s approval, past and upcoming.

#### Access {#portalleaveapprovalsget-access}

- Scope: `attendance:read`
- Connection: parent only
- Portal permission: **Approve Leave Requests**, for at least one child
- AI agent tool: `list_leave_for_family_approval`

#### Request {#portalleaveapprovalsget-request}

```
GET /api/portal/leaveapprovals
```

#### Parameters {#portalleaveapprovalsget-parameters}

This endpoint takes no parameters.

#### Response {#portalleaveapprovalsget-response}

```json
{
    "data": [
        {
            "pupil": "Lindiwe Nkosi",
            "leave_type": "Full Weekend Leave",
            "leaving": "2026-10-18 14:15:00",
            "returning": "2026-10-20 18:30:00",
            "destination": "Home",
            "host": "Parents",
            "host_contact": "083 555 0142",
            "notes": "",
            "status": "Pending",
            "parent_approval": "Pending",
            "school_approval": "Not Required",
            "approval_notes": "",
            "requested_on": "2026-10-15 10:37:01"
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `pupil` | The pupil’s name. |
| `leave_type` | The leave type. |
| `leaving` | The date and time of departure. `returning` is the same for the return. |
| `destination` | Where the pupil is going. `host` is the person they are staying with, and `host_contact` is that person’s contact details. |
| `notes` | The notes made with the request. `approval_notes` are those made with the answer. |
| `status` | The outcome: `Approved`, `Pending`, `Denied`, `Cancelled` or `Not Required`. |
| `parent_approval` | The parents’ answer: one of the same values, or `School Override`. |
| `school_approval` | The school’s answer: one of the values of `status`. |
| `requested_on` | The date and time of the request. |

Requests are approved in the portal.

### Portal/leaveoptions:get

Returns what the portal’s leave request form offers for a pupil. Requests are made in the portal.

#### Access {#portalleaveoptionsget-access}

- Scope: `attendance:read`
- Connection: parent or pupil
- Portal permission: **Submit a Leave Request**
- AI agent tool: `get_leave_request_options`

#### Request {#portalleaveoptionsget-request}

```
GET /api/portal/leaveoptions/<pupil>
```

#### Parameters {#portalleaveoptionsget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalleaveoptionsget-response}

```json
{
    "data": [
        {
            "leave_type": "Full Weekend Leave",
            "off_campus": true,
            "balance_available": true,
            "scheduled_dates": [
                "Fri, 16 Oct 2026 14:15 - Sun, 18 Oct 2026 18:30"
            ]
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `leave_type` | A leave type that this person may request. |
| `off_campus` | `true` when the pupil leaves the school grounds. |
| `balance_available` | `false` when the leave type has a limit and the pupil has none left. |
| `scheduled_dates` | The dates the pupil can choose from, as text, for a leave type that uses a schedule. Otherwise it is empty. |

## Calendar, Timetable and Sign-ups

### Portal/calendar:get

Returns a pupil’s lessons and booked sign-ups between two dates.

#### Access {#portalcalendarget-access}

- Scope: `timetable:read`
- Connection: parent or pupil
- Portal permission: **View timetable**
- AI agent tool: `get_calendar`

#### Request {#portalcalendarget-request}

```
GET /api/portal/calendar/<pupil>/<start>/<end>
```

#### Parameters {#portalcalendarget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).
- `<start>`: The first day (required), as `YYYY-MM-DD`.
- `<end>`: The last day (required), as `YYYY-MM-DD`. The range is at most 93 days.

#### Response {#portalcalendarget-response}

```json
{
    "data": {
        "from": "2026-10-19",
        "to": "2026-10-23",
        "events": [
            {
                "date": "2026-10-19",
                "end_date": "2026-10-20",
                "all_day": true,
                "start": null,
                "end": null,
                "period": "1",
                "title": "Day 1",
                "location": "",
                "in_charge": ""
            },
            {
                "date": "2026-10-19",
                "end_date": "2026-10-19",
                "all_day": false,
                "start": "08:00",
                "end": "08:45",
                "period": "1",
                "title": "Mathematics",
                "location": "Room 12",
                "in_charge": "Mr J. Smith"
            }
        ]
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `from` | The first day that the answer covers. `to` is the last day. Both are `null` when the portal shows none of the days asked for. |
| `events` | The lessons and sign-ups, in order of time. |
| `date` | The day it starts. `end_date` is the day it ends. |
| `title` | What the event is. |
| `location` | The venue, or an empty string. |
| `all_day` | `true` for an event without times, such as the name of the timetable day. Its `end_date` is the day after it ends. |
| `start` | The start time, or `null` for an all-day event. `end` is the end time. |
| `period` | The name of the timetable period, or an empty string. |
| `in_charge` | The teacher or organiser. |

The answer covers only the days the portal shows: from today to one month ahead. With **Subscribe to timetable**, it covers from one month ago to six months ahead.

#### Errors {#portalcalendarget-errors}

| Code | Meaning |
|---|---|
| 400 | “Bad request”. A date is not a real date in the form `YYYY-MM-DD`, the end is before the start, or the range is longer than 93 days. |

### Portal/calendarsubscription:get

Returns the link that adds a pupil’s calendar to a calendar app.

#### Access {#portalcalendarsubscriptionget-access}

- Scope: `timetable:read`
- Connection: parent or pupil
- Portal permission: **Subscribe to timetable**
- AI agent tool: `get_calendar_subscription`

#### Request {#portalcalendarsubscriptionget-request}

```
GET /api/portal/calendarsubscription/<pupil>
```

#### Parameters {#portalcalendarsubscriptionget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalcalendarsubscriptionget-response}

```json
{
    "data": {
        "subscription_link": "webcal://demo.adam.co.za/api/calendar/Qb7n..."
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `subscription_link` | The link. It is `null` until somebody has opened the timetable page in the portal once, because that page creates the link. |

Anyone who has the link can read the pupil’s calendar, so treat it like a password.

### Portal/printtimetables:get

Lists the timetables that the portal lets the person print.

#### Access {#portalprinttimetablesget-access}

- Scope: `timetable:read`
- Connection: parent or pupil
- Portal permission: **Print timetable**
- AI agent tool: `list_printable_timetables`

#### Request {#portalprinttimetablesget-request}

```
GET /api/portal/printtimetables/<pupil>
```

#### Parameters {#portalprinttimetablesget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalprinttimetablesget-response}

```json
{
    "data": [
        {
            "timetable": 3,
            "name": "2026 Timetable"
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `timetable` | The timetable’s identifier. |
| `name` | Its name. |

### Portal/printtimetable:get

Returns a pupil’s timetable by day and period.

#### Access {#portalprinttimetableget-access}

- Scope: `timetable:read`
- Connection: parent or pupil
- Portal permission: **Print timetable**
- AI agent tool: `get_printable_timetable`

#### Request {#portalprinttimetableget-request}

```
GET /api/portal/printtimetable/<pupil>/<timetable>
```

#### Parameters {#portalprinttimetableget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).
- `<timetable>`: A timetable’s identifier (required), from [Portal/printtimetables:get](#portalprinttimetablesget).

#### Response {#portalprinttimetableget-response}

```json
{
    "data": [
        {
            "day": "Day 1",
            "day_short": "D1",
            "periods": [
                {
                    "period": 1,
                    "lessons": [
                        {
                            "subject": "Mathematics",
                            "class": "A",
                            "teacher": "Mr John Smith"
                        }
                    ]
                },
                {
                    "period": 2,
                    "lessons": []
                }
            ]
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `day` | The timetable day’s description. `day_short` is its short form. |
| `periods` | Every period of the day, by number. |
| `lessons` | The pupil’s classes in that period, each with its `subject`, `class` and `teacher`. It is empty for a free period. |

#### Errors {#portalprinttimetableget-errors}

| Code | Meaning |
|---|---|
| 404 | The timetable is not in the list. |

### Portal/signups:get

Lists the [sign-ups](sign-up-module.md) that pupils book for themselves: those the pupil has booked, and those they can still book.

#### Access {#portalsignupsget-access}

- Scope: `timetable:read`
- Connection: parent or pupil
- Portal permission: **View and allow sign-ups**
- AI agent tool: `list_pupil_signups`

#### Request {#portalsignupsget-request}

```
GET /api/portal/signups/<pupil>
```

#### Parameters {#portalsignupsget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalsignupsget-response}

```json
{
    "data": {
        "booked": [],
        "available": [
            {
                "category": "Extramurals",
                "event": "Summer Sport",
                "description": "Choose one sport.",
                "appointment": "Swimming",
                "start": "2027-01-18 14:30:00",
                "end": "2027-01-18 16:00:00",
                "bookings_open": "2026-11-30 08:00:00",
                "bookings_close": "2027-01-15 12:00:00",
                "cancelled": false,
                "notes": null
            }
        ]
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `booked` | The appointments booked. An appointment stays in this list for 30 days after it ends. |
| `available` | The appointments whose bookings have not closed. They include appointments whose bookings have not opened yet, so check `bookings_open`. |
| `category` | The sign-up category. `event` is the event in it, `description` is the event’s description, and `appointment` is the appointment’s name. |
| `start` | The date and time of the start, or `null`. `end`, `bookings_open` and `bookings_close` have the same form. |
| `cancelled` | `true` when the school cancelled the appointment. |
| `notes` | The notes made with the booking, or `null`. |

### Portal/signups/family:get

Lists the [sign-ups](sign-up-module.md) that families book, such as parent evenings: those the family has booked, and those it can still book.

#### Access {#portalsignupsfamilyget-access}

- Scope: `timetable:read`
- Connection: parent only
- Portal permission: **View and allow sign-ups**, for at least one child
- AI agent tool: `list_family_signups`

#### Request {#portalsignupsfamilyget-request}

```
GET /api/portal/signups/family
```

#### Parameters {#portalsignupsfamilyget-parameters}

This endpoint takes no parameters.

#### Response {#portalsignupsfamilyget-response}

```json
{
    "data": {
        "booked": [
            {
                "category": "Parent Evenings",
                "event": "Term 4 Parent Evening",
                "description": "Meet your child’s teachers.",
                "appointment": "Mr Smith, 18:10",
                "start": "2026-10-28 18:10:00",
                "end": "2026-10-28 18:20:00",
                "bookings_open": "2026-10-12 08:00:00",
                "bookings_close": "2026-10-27 12:00:00",
                "cancelled": false,
                "notes": null
            }
        ],
        "available": []
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `booked` | The appointments booked. An appointment stays in this list for 30 days after it ends. |
| `available` | The appointments whose bookings have not closed. They include appointments whose bookings have not opened yet, so check `bookings_open`. |
| `category` | The sign-up category. `event` is the event in it, `description` is the event’s description, and `appointment` is the appointment’s name. |
| `start` | The date and time of the start, or `null`. `end`, `bookings_open` and `bookings_close` have the same form. |
| `cancelled` | `true` when the school cancelled the appointment. |
| `notes` | The notes made with the booking, or `null`. |

### Portal/birthdays:get

Lists the pupils whose birthday is today, as the portal shows them. See [Today’s Birthdays](parent-and-pupil-portal.md#todays-birthdays).

#### Access {#portalbirthdaysget-access}

- Scope: `birthdays:read`
- Connection: parent or pupil
- Portal permission: **View birthdays**, for at least one child. Without it, the list is empty
- AI agent tool: `list_todays_birthdays`

#### Request {#portalbirthdaysget-request}

```
GET /api/portal/birthdays
```

#### Parameters {#portalbirthdaysget-parameters}

This endpoint takes no parameters.

#### Response {#portalbirthdaysget-response}

```json
{
    "data": [
        {
            "name": "Thabo M.",
            "age": "16",
            "photo": 1
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `name` | The name, as much of it as the school chose to show. |
| `age` | The age in years, as a string. |
| `photo` | The number to use with [Portal/birthdayphoto:get](#portalbirthdayphotoget), or `null` when the school does not show photographs. |

### Portal/birthdayphoto:get

Returns the photograph shown beside one of today’s birthdays.

#### Access {#portalbirthdayphotoget-access}

- Scope: `birthdays:read`
- Connection: parent or pupil
- Portal permission: **View birthdays**, for at least one child
- AI agent tool: `get_birthday_photo`

#### Request {#portalbirthdayphotoget-request}

```
GET /api/portal/birthdayphoto/<photo>
```

#### Parameters {#portalbirthdayphotoget-parameters}

- `<photo>`: The `photo` number (required) of an entry in [Portal/birthdays:get](#portalbirthdaysget).

#### Response {#portalbirthdayphotoget-response}

Returns an image file, not a JSON object. The `Content-Type` header gives its type.

#### Errors {#portalbirthdayphotoget-errors}

| Code | Meaning |
|---|---|
| 404 | The number is not in today’s list, the school does not show photographs, or the pupil has no photograph. |

## Teachers and Records

### Portal/teachers:get

Lists the teachers of a pupil’s current classes.

#### Access {#portalteachersget-access}

- Scope: `contacts:read`
- Connection: parent or pupil
- Portal permission: **View class teachers**
- AI agent tool: `list_teachers`

#### Request {#portalteachersget-request}

```
GET /api/portal/teachers/<pupil>
```

#### Parameters {#portalteachersget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalteachersget-response}

```json
{
    "data": [
        {
            "subject": "Mathematics",
            "class": "Grade 10 A",
            "teacher": "Mr John Smith",
            "email": "jsmith@school.example.com"
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `subject` | The subject’s name. |
| `class` | The grade and class. |
| `teacher` | The teacher’s name. |
| `email` | The teacher’s email address, or `null` when there is no valid one. |

A subject that the school does not show in the portal is left out.

### Portal/records:get

Lists the [Records and Points](records-and-points-administration.md) entries that the school publishes to the portal for a pupil, newest first.

#### Access {#portalrecordsget-access}

- Scope: `records:read`
- Connection: parent or pupil
- Portal permission: **View Records and Points**
- AI agent tool: `list_records`

#### Request {#portalrecordsget-request}

```
GET /api/portal/records/<pupil>
```

#### Parameters {#portalrecordsget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalrecordsget-response}

```json
{
    "data": [
        {
            "group": "Merits",
            "category": "Academic merit",
            "date": "2026-10-05",
            "quantity": 1,
            "notes": "Excellent project",
            "recorded_by": "Mr Smith",
            "attended": null
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `group` | The name of the category’s group. |
| `category` | The category. |
| `date` | The date of the entry. |
| `quantity` | The number of points or items. |
| `notes` | The option chosen and the notes. |
| `recorded_by` | The staff member, or `null` when the category does not show the teacher in the portal. |
| `attended` | `true` or `false` for a category with an attendance register, such as detention. `null` for any other category. |

The answer has at most 500 entries. An entry in a category that is published only after attendance appears once attendance is recorded.

## Messages, Notices and Alerts

### Portal/notices:get

Lists the notices the portal shows the person now.

#### Access {#portalnoticesget-access}

- Scope: `messages:read`
- Connection: parent or pupil
- Portal permission: none needed
- AI agent tool: `list_notices`

#### Request {#portalnoticesget-request}

```
GET /api/portal/notices
```

#### Parameters {#portalnoticesget-parameters}

This endpoint takes no parameters.

#### Response {#portalnoticesget-response}

```json
{
    "data": [
        {
            "heading": "Sports day",
            "text": "Sports day is on Friday.",
            "html": "<p>Sports day is on <strong>Friday</strong>.</p>",
            "date": "2026-10-12 09:00:00",
            "important": false
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `heading` | The notice’s heading. |
| `text` | The notice without formatting. |
| `html` | The notice as the school wrote it, in HTML. |
| `date` | The date and time of the notice. |
| `important` | `true` for a notice marked as urgent. |

Reading a notice here does not count as a view, for a notice that is shown only a limited number of times.

### Portal/links:get

Lists the [useful links](useful-links.md) that the school shows in the portal.

#### Access {#portallinksget-access}

- Scope: `messages:read`
- Connection: parent or pupil
- Portal permission: none needed
- AI agent tool: `list_links`

#### Request {#portallinksget-request}

```
GET /api/portal/links
```

#### Parameters {#portallinksget-parameters}

This endpoint takes no parameters.

#### Response {#portallinksget-response}

```json
{
    "data": [
        {
            "name": "Uniform shop",
            "url": "https://shop.example.com",
            "description": "Opening times and prices."
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `name` | The link’s name. |
| `url` | Its address. |
| `description` | Its description. |

### Portal/alerts:get

Lists what the school’s [family alert emails](family-alerts.md) report about a pupil for the last few days, newest first.

#### Access {#portalalertsget-access}

- Scope: `messages:read`
- Connection: parent or pupil
- Portal permission: **Receive Family Alerts**
- AI agent tool: `list_recent_alerts`

#### Request {#portalalertsget-request}

```
GET /api/portal/alerts/<pupil>/<days>
```

#### Parameters {#portalalertsget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).
- `<days>`: How many days to look back (required), from 1 to 31.

#### Response {#portalalertsget-response}

```json
{
    "data": [
        {
            "date": "2026-10-12",
            "source": "Absentee Records",
            "heading": "Mon, 12 Oct",
            "details": "Ill",
            "notes": "",
            "teacher": null
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `date` | The date, sometimes with a time. |
| `source` | `Absentee Records`, `Roll Call`, `Records and Points` or `Assessment Results`. The school chooses which of them each permission group receives. |
| `heading` | The alert’s heading. `details` and `notes` hold the rest of it. |
| `teacher` | The staff member, or `null`. |

#### Errors {#portalalertsget-errors}

| Code | Meaning |
|---|---|
| 400 | “Bad request”. `<days>` is not from 1 to 31. |

### Portal/messages:get

Lists the emails and SMS messages that the school sent to a pupil, newest first.

#### Access {#portalmessagesget-access}

- Scope: `messages:read`
- Connection: parent or pupil
- Portal permission: **View pupil's message log**
- AI agent tool: `list_pupil_messages`

#### Request {#portalmessagesget-request}

```
GET /api/portal/messages/<pupil>
```

#### Parameters {#portalmessagesget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalmessagesget-response}

```json
{
    "data": [
        {
            "message": 88123,
            "date": "2026-10-12 15:30:02",
            "from": "Mrs Anne Bell",
            "to": "themba@example.com",
            "subject": "Term 4 dates",
            "delivered": "2026-10-12 15:30:05",
            "status": "Delivered"
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `message` | The message’s identifier. |
| `date` | The date and time ADAM sent it. |
| `from` | The staff member who sent it, or `ADAM`. |
| `to` | The addresses or numbers it was sent to. |
| `subject` | The subject line. |
| `delivered` | The date and time of delivery, or `null` when it is not known. |
| `status` | The delivery status that the mail or SMS service reported. It can be empty. |

The list has the newest 50 messages. It leaves out messages that were sent as a [Confidential Message](messaging-centre.md).

### Portal/message:get

Returns one message that the school sent to a pupil.

#### Access {#portalmessageget-access}

- Scope: `messages:read`
- Connection: parent or pupil
- Portal permission: **View pupil's message log**
- AI agent tool: `get_pupil_message`

#### Request {#portalmessageget-request}

```
GET /api/portal/message/<pupil>/<message>
```

#### Parameters {#portalmessageget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).
- `<message>`: A message’s identifier (required), from [Portal/messages:get](#portalmessagesget).

#### Response {#portalmessageget-response}

```json
{
    "data": {
        "message": 88123,
        "date": "2026-10-12 15:30:02",
        "subject": "Term 4 dates",
        "text": "Term 4 starts on 13 October.",
        "truncated": false
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `message` | The message’s identifier. |
| `date` | The date and time ADAM sent it. |
| `subject` | The subject line. |
| `text` | The message without formatting, or `null` when `truncated` is `true`. |
| `truncated` | `true` for an older message that has passed the period for which the school keeps embedded pictures. The answer then does not include the text. |

#### Errors {#portalmessageget-errors}

| Code | Meaning |
|---|---|
| 404 | The message was not sent to this pupil, or was sent as a Confidential Message. |

### Portal/familymessages:get

Lists the emails and SMS messages that the school sent to the family, newest first.

#### Access {#portalfamilymessagesget-access}

- Scope: `messages:read`
- Connection: parent only
- Portal permission: **View family's message log**, for at least one child
- AI agent tool: `list_family_messages`

#### Request {#portalfamilymessagesget-request}

```
GET /api/portal/familymessages
```

#### Parameters {#portalfamilymessagesget-parameters}

This endpoint takes no parameters.

#### Response {#portalfamilymessagesget-response}

```json
{
    "data": [
        {
            "message": 88123,
            "date": "2026-10-12 15:30:02",
            "from": "Mrs Anne Bell",
            "to": "themba@example.com",
            "subject": "Term 4 dates",
            "delivered": "2026-10-12 15:30:05",
            "status": "Delivered"
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `message` | The message’s identifier. |
| `date` | The date and time ADAM sent it. |
| `from` | The staff member who sent it, or `ADAM`. |
| `to` | The addresses or numbers it was sent to. |
| `subject` | The subject line. |
| `delivered` | The date and time of delivery, or `null` when it is not known. |
| `status` | The delivery status that the mail or SMS service reported. It can be empty. |

The list has the newest 50 messages. It leaves out messages that were sent as a [Confidential Message](messaging-centre.md).

### Portal/familymessage:get

Returns one message that the school sent to the family.

#### Access {#portalfamilymessageget-access}

- Scope: `messages:read`
- Connection: parent only
- Portal permission: **View family's message log**, for at least one child
- AI agent tool: `get_family_message`

#### Request {#portalfamilymessageget-request}

```
GET /api/portal/familymessage/<message>
```

#### Parameters {#portalfamilymessageget-parameters}

- `<message>`: A message’s identifier (required), from [Portal/familymessages:get](#portalfamilymessagesget).

#### Response {#portalfamilymessageget-response}

```json
{
    "data": {
        "message": 88123,
        "date": "2026-10-12 15:30:02",
        "subject": "Term 4 dates",
        "text": "Term 4 starts on 13 October.",
        "truncated": false
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `message` | The message’s identifier. |
| `date` | The date and time ADAM sent it. |
| `subject` | The subject line. |
| `text` | The message without formatting, or `null` when `truncated` is `true`. |
| `truncated` | `true` for an older message that has passed the period for which the school keeps embedded pictures. The answer then does not include the text. |

#### Errors {#portalfamilymessageget-errors}

| Code | Meaning |
|---|---|
| 404 | The message was not sent to this family, or was sent as a Confidential Message. |

## Documents, Agreements and Stationery

### Portal/documents:get

Lists the documents in a pupil’s document repository that the portal shows.

#### Access {#portaldocumentsget-access}

- Scope: `documents:read`
- Connection: parent or pupil
- Portal permission: **View pupil's document repository**
- AI agent tool: `list_pupil_documents`

#### Request {#portaldocumentsget-request}

```
GET /api/portal/documents/<pupil>
```

#### Parameters {#portaldocumentsget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portaldocumentsget-response}

```json
{
    "data": [
        {
            "document": 40211,
            "name": "Birth certificate.pdf",
            "category": "Admissions",
            "type": "application/pdf",
            "uploaded": "2026-01-14 09:12:44"
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `document` | The document’s identifier. |
| `name` | Its file name. |
| `category` | The name of its category. |
| `type` | Its file type. |
| `uploaded` | When it was uploaded. |

The list has only the categories that the pupil’s permission group may see. See [Document Repository](document-repository.md#document-repository).

### Portal/document:get

Downloads one document from a pupil’s document repository.

#### Access {#portaldocumentget-access}

- Scope: `documents:read`
- Connection: parent or pupil
- Portal permission: **View pupil's document repository**
- AI agent tool: `get_pupil_document`

#### Request {#portaldocumentget-request}

```
GET /api/portal/document/<pupil>/<document>
```

#### Parameters {#portaldocumentget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).
- `<document>`: A document’s identifier (required), from [Portal/documents:get](#portaldocumentsget).

#### Response {#portaldocumentget-response}

Returns the document’s binary file content, not a JSON object. The `Content-Type` header gives its file type.

#### Errors {#portaldocumentget-errors}

| Code | Meaning |
|---|---|
| 404 | The document is not in the list, or its file is missing. |

### Portal/familydocuments:get

Lists the documents in the family’s document repository that the portal shows.

#### Access {#portalfamilydocumentsget-access}

- Scope: `documents:read`
- Connection: parent only
- Portal permission: **View family's document repository**, for at least one child
- AI agent tool: `list_family_documents`

#### Request {#portalfamilydocumentsget-request}

```
GET /api/portal/familydocuments
```

#### Parameters {#portalfamilydocumentsget-parameters}

This endpoint takes no parameters.

#### Response {#portalfamilydocumentsget-response}

```json
{
    "data": [
        {
            "document": 40211,
            "name": "Birth certificate.pdf",
            "category": "Admissions",
            "type": "application/pdf",
            "uploaded": "2026-01-14 09:12:44"
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `document` | The document’s identifier. |
| `name` | Its file name. |
| `category` | The name of its category. |
| `type` | Its file type. |
| `uploaded` | When it was uploaded. |

The list has only the categories that the permission groups of the family’s children may see. See [Document Repository](document-repository.md#document-repository).

### Portal/familydocument:get

Downloads one document from the family’s document repository.

#### Access {#portalfamilydocumentget-access}

- Scope: `documents:read`
- Connection: parent only
- Portal permission: **View family's document repository**, for at least one child
- AI agent tool: `get_family_document`

#### Request {#portalfamilydocumentget-request}

```
GET /api/portal/familydocument/<document>
```

#### Parameters {#portalfamilydocumentget-parameters}

- `<document>`: A document’s identifier (required), from [Portal/familydocuments:get](#portalfamilydocumentsget).

#### Response {#portalfamilydocumentget-response}

Returns the document’s binary file content, not a JSON object. The `Content-Type` header gives its file type.

#### Errors {#portalfamilydocumentget-errors}

| Code | Meaning |
|---|---|
| 404 | The document is not in the list, or its file is missing. |

### Portal/uploadrequests:get

Lists the documents that the school asked to be uploaded for a pupil. They are uploaded in the portal.

#### Access {#portaluploadrequestsget-access}

- Scope: `documents:read`
- Connection: parent or pupil
- Portal permission: **Upload pupil documents**
- AI agent tool: `list_pupil_upload_requests`

#### Request {#portaluploadrequestsget-request}

```
GET /api/portal/uploadrequests/<pupil>
```

#### Parameters {#portaluploadrequestsget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portaluploadrequestsget-response}

```json
{
    "data": [
        {
            "request": "New pupil documents",
            "description": "We need these before the first day of term.",
            "files": [
                {
                    "document": "Birth certificate",
                    "description": "A certified copy.",
                    "accepted_types": "PDF, JPEG image",
                    "last_uploaded": null,
                    "awaiting_review": 0
                }
            ]
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `request` | The name of the request. `description` is what the school wrote about it. |
| `files` | One object for each document asked for. `document` is its name, and `description` explains it. |
| `accepted_types` | The file types the school accepts, as text. |
| `last_uploaded` | When a file was last uploaded for it, or `null`. |
| `awaiting_review` | The number of uploaded files that the school has not reviewed yet. |

### Portal/familyuploadrequests:get

Lists the documents that the school asked the family to upload. They are uploaded in the portal.

#### Access {#portalfamilyuploadrequestsget-access}

- Scope: `documents:read`
- Connection: parent only
- Portal permission: **Upload family documents**, for at least one child
- AI agent tool: `list_family_upload_requests`

#### Request {#portalfamilyuploadrequestsget-request}

```
GET /api/portal/familyuploadrequests
```

#### Parameters {#portalfamilyuploadrequestsget-parameters}

This endpoint takes no parameters.

#### Response {#portalfamilyuploadrequestsget-response}

```json
{
    "data": [
        {
            "request": "New pupil documents",
            "description": "We need these before the first day of term.",
            "files": [
                {
                    "document": "Birth certificate",
                    "description": "A certified copy.",
                    "accepted_types": "PDF, JPEG image",
                    "last_uploaded": null,
                    "awaiting_review": 0
                }
            ]
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `request` | The name of the request. `description` is what the school wrote about it. |
| `files` | One object for each document asked for. `document` is its name, and `description` explains it. |
| `accepted_types` | The file types the school accepts, as text. |
| `last_uploaded` | When a file was last uploaded for it, or `null`. |
| `awaiting_review` | The number of uploaded files that the school has not reviewed yet. |

### Portal/agreements:get

Lists [online agreements](online-agreements.md#online-agreements), with their text and the person’s response.

#### Access {#portalagreementsget-access}

- Scope: `documents:read`
- Connection: parent or pupil
- Portal permission: none needed
- AI agent tool: `list_agreements`

#### Request {#portalagreementsget-request}

```
GET /api/portal/agreements
```

#### Parameters {#portalagreementsget-parameters}

This endpoint takes no parameters.

#### Response {#portalagreementsget-response}

```json
{
    "data": [
        {
            "agreement": "Code of Conduct",
            "current": true,
            "version": 2,
            "text": "Pupils agree to …",
            "response": "I agree",
            "status": "Responded",
            "responded": "2026-01-13 19:04:51"
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `agreement` | The agreement’s name. |
| `current` | `false` for an agreement that the school has disabled, or a response that was rescinded. |
| `version` | The agreement’s version number. |
| `text` | The agreement without formatting. |
| `response` | The answer given, or `null`. |
| `status` | `Responded`, `Seen`, `Unseen` or `Cleared` (rescinded), or `null` when the person has not opened the agreement yet. |
| `responded` | The date and time that the person responded. Until they respond, it is the time that they were first shown the agreement, or `null` when they have not seen it. |

For a parent, the list has the family’s current and past agreements, starting from when the portal first showed each one to the family. For a pupil, it has only the agreements that still need an answer.

### Portal/stationery:get

Lists the textbooks and stationery that a pupil needs for their subjects.

#### Access {#portalstationeryget-access}

- Scope: `documents:read`
- Connection: parent or pupil
- Portal permission: **View textbook requirements**
- AI agent tool: `list_stationery`

#### Request {#portalstationeryget-request}

```
GET /api/portal/stationery/<pupil>
```

#### Parameters {#portalstationeryget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalstationeryget-response}

```json
{
    "data": [
        {
            "type": "Textbooks",
            "subject": "Mathematics",
            "item": "Classroom Mathematics Grade 10",
            "notes": ""
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `type` | `Textbooks`, `Stationery`, `Workbooks` or `Miscellaneous`. |
| `subject` | The subject. |
| `item` | What the pupil needs. |
| `notes` | The school’s notes. |

## Medical

### Portal/medical:get

Lists a pupil’s medical examinations, of the kinds that the school shows in the portal. The answer has the five newest of each kind.

#### Access {#portalmedicalget-access}

- Scope: `medical:read`
- Connection: parent or pupil
- Portal permission: **View medical reports**
- AI agent tool: `list_medical_examinations`

#### Request {#portalmedicalget-request}

```
GET /api/portal/medical/<pupil>
```

#### Parameters {#portalmedicalget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalmedicalget-response}

```json
{
    "data": [
        {
            "examination": "Eye test",
            "date": "2026-03-11",
            "notes": "",
            "measurements": [
                {
                    "measure": "Left eye",
                    "reading": "6/6"
                }
            ]
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `examination` | The kind of examination. |
| `date` | The date of the examination. |
| `notes` | The notes made with it. |
| `measurements` | Each `measure`, and its `reading` as text. |

### Portal/medicaltocomplete:get

Lists the medical examinations that the school asks to be completed in the portal for a pupil.

#### Access {#portalmedicaltocompleteget-access}

- Scope: `medical:read`
- Connection: parent or pupil
- Portal permission: **Complete medical exams**
- AI agent tool: `list_medical_examinations_to_complete`

#### Request {#portalmedicaltocompleteget-request}

```
GET /api/portal/medicaltocomplete/<pupil>
```

#### Parameters {#portalmedicaltocompleteget-parameters}

- `<pupil>`: The pupil’s identifier (required), from [Portal/pupils:get](#portalpupilsget).

#### Response {#portalmedicaltocompleteget-response}

```json
{
    "data": [
        {
            "examination": "Annual health check",
            "instructions": "Measure without shoes.",
            "measurements": [
                {
                    "measure": "Height",
                    "unit": "cm"
                }
            ],
            "last_completed": null
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `examination` | The kind of examination. |
| `instructions` | The school’s instructions, without formatting. |
| `measurements` | Each `measure` that the form asks for, and its `unit`. |
| `last_completed` | The date it was last completed, or `null`. |

## Family Details

A parent is asked for their password again when they approve the `family:read` scope.

### Portal/family:get

Returns the family’s details, and those of the children, as the school’s [online update form](family-detail-updates.md) shows them.

#### Access {#portalfamilyget-access}

- Scope: `family:read`
- Connection: parent only
- Portal permission: **Request online detail update form**, for at least one child
- AI agent tool: `get_family_details`

#### Request {#portalfamilyget-request}

```
GET /api/portal/family
```

#### Parameters {#portalfamilyget-parameters}

This endpoint takes no parameters.

#### Response {#portalfamilyget-response}

```json
{
    "data": {
        "family": [
            {
                "section": "Primary Parent",
                "field": "family_primary_cell",
                "label": "Cell number",
                "value": "083 555 0142"
            }
        ],
        "children": [
            {
                "pupil": 5250,
                "name": "Lindiwe Nkosi",
                "fields": [
                    {
                        "section": "Personal",
                        "field": "pupil_cell",
                        "label": "Cell number",
                        "value": null
                    }
                ]
            }
        ]
    },
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `family` | The fields on the form for the family. |
| `children` | The children whom the app may read. Each has the pupil’s identifier (`pupil`), `name`, and the `fields` on the form for a pupil. |
| `section` | The heading the field is under. |
| `field` | ADAM’s name for the field. |
| `label` | The field’s name on the form. |
| `value` | The value as text, or `null` when it is empty. For a field with options, it is the text of the option. |

The school decides which fields are on the form. The values include changes that a parent submitted and the school has not approved yet.

#### Errors {#portalfamilyget-errors}

| Code | Meaning |
|---|---|
| 404 | The school has not set up an online update form. |

### Portal/communication:get

Returns which kinds of communication each of the parent’s email addresses receives.

#### Access {#portalcommunicationget-access}

- Scope: `family:read`
- Connection: parent only
- Portal permission: none needed
- AI agent tool: `get_communication_preferences`

#### Request {#portalcommunicationget-request}

```
GET /api/portal/communication
```

#### Parameters {#portalcommunicationget-parameters}

This endpoint takes no parameters.

#### Response {#portalcommunicationget-response}

```json
{
    "data": [
        {
            "email": "themba@example.com",
            "preferences": [
                {
                    "communication": "Academic Reports",
                    "description": "Emails about academic reports.",
                    "receives": true,
                    "school_expects_one_contact_per_child": true
                }
            ]
        }
    ],
    "message": "",
    "response": {
        "error": "OK",
        "code": 200
    }
}
```

| Property | Description |
|---|---|
| `email` | An email address of the parent who approved the app. The other parent’s addresses are not included. |
| `preferences` | One object for each kind of communication. |
| `communication` | The kind of communication. `description` explains it. |
| `receives` | `true` when this address receives it. |
| `school_expects_one_contact_per_child` | `true` when the school requires at least one address in the family to receive it. See [Communication Policies](communication-policies.md). |

Kinds of communication that the school always sends, or has switched off, are left out.
