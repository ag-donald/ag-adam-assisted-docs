---
description: How to review the audit trails ADAM keeps of changes to staff security groups, site settings and assessment marks and comments.
---

# Change History Reports

ADAM keeps an audit trail of several areas that were previously hard to review after the fact: changes to your **staff security groups**, changes to your **site settings**, and changes to **assessment marks and comments**. Each area has its own history report, described in [Group Change Audit](#group-change-audit), [Site Settings History](#site-settings-history) and [Assessment Mark Change History](#assessment-mark-change-history).

These reports only show what has happened – they are read-only. They do not let you undo a change, but they do let you see exactly who did what, and when.

## Group Change Audit

Whenever a staff security group is created, renamed, disabled, locked, or has its notes, members or permissions changed, ADAM records the change. The Group Change Audit report lets you review this history.

To open the report, navigate to **Administration → Change Log → Group changes (audit)**.

![The opening page of the Group Change Audit, with a By group list of staff groups and a By staff member who made changes list](assets/screenshots/change-history-reports/change-history-reports-01.png)

The opening page is split into two lists:

- **By group** – a list of every staff group. Click a group to see its full change history.
- **By staff member who made changes** – a list of every staff member who has made a group change. Click a name to see everything that person changed. If ADAM has changed a group itself, the process that made the change, such as **ADAM upgrade**, is listed here too.

### Viewing a single group's history

Choosing a group from the **By group** list shows that group's changes in date order.

![The Group Change Audit history for the Class Management group, with When, Change and By columns listing two members added to the group and then removed](assets/screenshots/change-history-reports/change-history-reports-02.png)

The table has three columns:

| Column | Meaning |
| ------ | ------- |
| **When** | The date and time of the change. |
| **Change** | A plain-language description – for example, a member being added or removed, a permission being granted or revoked, the group being renamed, disabled, or locked. A change to the group’s notes reads “Notes changed to:” followed by the new notes, or “Notes cleared”. |
| **By** | The staff member who made the change. When ADAM made the change itself, with nobody signed in, the process that made it is named instead: **ADAM upgrade**, **ADAM scheduled task**, **ADAM command line** or **ADAM background job**. A change that nobody can be named for, such as one that ADAM made before it started naming the process, is shown as **Unknown (not attributed)**. |

> [!TIP]
> You can also reach a group's history directly from the group list. Navigate to **Administration → Staff Groups → Manage staff groups** and click the **history** (clock) icon next to a group. When you open the history this way, the **Back** button returns you to the group list rather than to the audit report.

### Viewing changes by a staff member

Choosing a name from the **By staff member who made changes** list shows every group change made by that person.

![The Group Change Audit list of changes made by one staff member, with the From and To date filter and the Filter button above a table with When, Group, Change and By columns](assets/screenshots/change-history-reports/change-history-reports-03.png)

This view adds a **Group** column so you can see which group each change affected. Because a single person may have made a great many changes, this view also offers a date filter. Enter a **From** and **To** date and time and click **Filter** to narrow the list to a particular period.

> [!NOTE]
> The Group Change Audit is available to staff who hold the **Manage Staff Group Permissions** permission – the same permission that allows a user to change a group's permissions in the first place. If you cannot change group permissions, you will not see this report.

## Site Settings History

Every change to a site setting is recorded, and super administrators can review the full audit trail.

To open the report, navigate to **Administration → Change Log → Site settings history**.

![The Site Settings History table, with Time and Date, Setting, Old Value, New Value and Changed By columns, listing changes to Pupils & Families and Academics settings](assets/screenshots/change-history-reports/change-history-reports-04.png)

The table lists every setting change, newest first:

| Column | Meaning |
| ------ | ------- |
| **Time and Date** | When the setting was changed. |
| **Setting** | The section and name of the setting that changed. |
| **Old Value** | The value before the change. |
| **New Value** | The value after the change. |
| **Changed By** | The staff member who made the change, or the ADAM process that made it, as in the Group Change Audit. A change that nobody can be named for is shown as **Unknown (not attributed)**. |

> [!WARNING]
> Secret settings – such as passwords – are never written to the history, so their values are not exposed here.

> [!NOTE]
> The Site Settings History page is visible to **super administrators** only.

Separately from this report, ADAM also emails a digest whenever someone changes a site setting, so that administrators are alerted even if they do not check the history page. See [Changing Site Settings](changing-site-settings.md) for more on the settings themselves, and [Change Log Alerts](change-log-notifications.md) for how to watch individual settings for change alerts.

## Assessment Mark Change History

ADAM records every change to a pupil’s assessment marks and comments, so you can see who entered or changed a mark, and when. Unlike the [Group Change Audit](#group-change-audit) and [Site Settings History](#site-settings-history) reports, these views live with the mark book rather than under the Change Log menu, and they are read-only.

There are two ways in:

- **For one pupil on one assessment** – open the pupil’s marks and click the **View mark change history for this pupil...** link. This shows a **When / Who / Change** table of every recorded change to that pupil’s marks and comments. It is available to management (any class) and to a subject head (their own subject only).
- **For one member of staff, across all subjects** – navigate to **Assessment → Assessment Analysis → Mark change history by staff**, choose the staff member, and ADAM lists every mark change that person made, with **When / Pupil / Change** columns. This is available to management only.

Both views are described in more detail, including the columns and the history-start-date caveat, under [Viewing Who Changed a Mark](mark-book-administration.md#viewing-who-changed-a-mark).

> [!NOTE]
> Like the other audit trails, the mark history is only recorded from the date the feature was switched on in mid-July 2026. An empty list means there is no recorded change **since mid-July 2026**, and not necessarily that a mark was *never* changed.

Seeing the mark history is **view-only** and does not grant the ability to change marks – it is deliberately separate from the mark-editing permissions, so that staff such as registrars can review changes without being able to make them.
