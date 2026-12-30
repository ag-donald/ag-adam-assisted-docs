---
description: How to record in ADAM that a staff member is related to a pupil, what the record does and does not hide, and how ADAM finds parents by ID number.
---

# Closely Related Parties

Use this section to record that a staff member is related to a pupil, for example as a parent or an aunt.

> [!IMPORTANT]
> **This record does not hide marks, reports or comments.** Only [pupil cases](pupil-cases.md#pupil-cases) act on it. See [What Is Not Hidden](#what-is-not-hidden).

The records do not appear on the parent or pupil portal.

## What Is Not Hidden

A staff member who is recorded as closely related to a pupil still sees everything about the pupil that their [permissions](security-administration-for-staff.md#security-administration-for-staff) allow. This includes marks, reports and [personal comments](pupil-comments.md#pupil-comments).

At the moment, only pupil cases act on the record. A closely related staff member:

-   sees none of the pupil’s cases, whatever their permissions, even as an administrator;
-   cannot open a case for the pupil;
-   cannot be the manager of a case, join its team or be given an action in it.

If the staff member already had a role in one of the pupil’s cases when the record was added, ADAM ends that role. Removing the record later does not give the role back.

## Who Can Use It

You need the **Manage closely related parties** permission, which is on the **Pupil Admin** tab, under the **Closely Related Parties** heading, when [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group). It covers seeing, adding, changing and removing records. Staff without it do not see the section at all.

## Seeing the Records

There are two places to look:

-   **For a pupil:** open the pupil’s profile and choose **closely related parties**. ADAM lists the staff members who are related to the pupil. Records are added here.
-   **For a staff member:** open the staff member’s profile and choose **closely related parties**. ADAM lists the pupils to whom the staff member is related.

![The Closely Related Parties section of a pupil's profile, with the add a staff member link, a table with a parent found by ID number and an aunt, each with edit and remove links, and the History table below](assets/screenshots/closely-related-parties/closely-related-parties-01.png)

The **History** table shows every change that was ever made: what changed, who did it and when. It stays after a record is removed.

## Adding a Record

1.  Open the pupil’s profile and choose **closely related parties**.
2.  Click on **add a staff member**.
3.  Choose the **Staff Member**.
4.  Type the **Relationship** in your own words, such as “Father” or “Aunt”.
5.  Add a **Note** if you like.
6.  Click on **Save**.

![The Add a closely related party form, with the Staff Member, Relationship and Note fields, the Save button, and a message that marks, reports and comments are not hidden](assets/screenshots/closely-related-parties/closely-related-parties-02.png)

To correct a record, click on **edit** next to it. To end it, click on **remove**.

When a record is removed, ADAM emails those who oversee the pupil’s cases, because the staff member may now be able to see them.

## Records That ADAM Adds

ADAM compares the ID numbers of staff with the ID numbers of the parents in each pupil’s families. When they match, ADAM adds a record by itself, with the relationship “Parent” and the note “Found by ID number”. It does this every night, and also whenever somebody opens the section.

-   ADAM can find only parents. Record every other relationship yourself, such as an aunt, a grandparent or a family friend.
-   ADAM ignores a number that is clearly not a real one, such as “123456”.
-   If a match is wrong, remove the record. ADAM does not add it again.
-   Correcting an ID number later does not remove the record. Remove it yourself.

## Records About You

Nobody can add, change or remove a record about themselves, whatever their permissions. If you have the permission, you can see a record about yourself, but without the **edit** and **remove** links. Ask a colleague who has the permission.

This also applies when you use [Login as](logging-on-to-adam.md#using-login-as). You cannot change a record about yourself, or about the person you are logged in as.

ADAM also changes nothing when it cannot tell who is using the account, for example during an ADAM support session.

## When Two Pupils Are Merged

When two records of the same pupil are merged, the pupil who is kept has the closely related parties and the history of both.
