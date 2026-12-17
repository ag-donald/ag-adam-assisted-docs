---
description: How ADAM keeps mailing lists in Google Groups for classes, subjects, grades, teachers, staff and tags, for ADAM and Google Workspace administrators.
---

# Google Workspace mailing lists

ADAM can keep mailing lists in Google Groups for you. You choose the kinds of list you want, such as one list per class or one list of all staff. ADAM then creates a Google group for each list and keeps its members in step with ADAM every night.

-   When a pupil joins a class in ADAM, ADAM adds them to the class’s list.
-   When a pupil leaves the class, ADAM removes them from the list.
-   When a list is no longer needed, ADAM deletes its group in Google.

ADAM decides who is on each list it manages. If someone adds or removes a member in Google, ADAM puts the list back as ADAM has it at the next sync. To put someone on a list as well, add them in ADAM as an [extra member](#extra-members).

Nothing is changed in Google until you have looked at a preview of the sync and chosen **Start syncing mailing lists**.

Mailing lists use the same connection to Google Workspace as [Google Classroom](google-classroom.md#google-classroom). You can use the mailing lists, Google Classroom, or both.

## Who can use it

The pages are on **Administration → Import & Export → Google Workspace**. You need the **Manage Google Workspace sync** permission, which is on the **Administration** tab under the **Google Workspace** heading when [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group).

The **Google Workspace** page links to **Mailing list settings**. Its **Mailing lists** section shows what ADAM manages and what it found at the last sync.

Pupils, parents and teachers see nothing of this in ADAM. They see the lists in Google Groups and in Gmail.

## Setting up the connection

Set up the connection as described in [Setting up the connection](google-classroom.md#setting-up-the-connection) on the Google Classroom page. Mailing lists need more access than Google Classroom does.

In the Google Cloud console, turn on these APIs for the project:

-   the **Admin SDK API**;
-   the **Groups Settings API**.

Turn on the **Google Classroom API** as well if you also use Google Classroom.

In the Google Admin console, add these scopes to the API client under domain-wide delegation:

```
https://www.googleapis.com/auth/admin.directory.user.readonly
https://www.googleapis.com/auth/admin.directory.group
https://www.googleapis.com/auth/apps.groups.settings
```

The **Connection** page lists the scopes that ADAM needs for the parts you have switched on. If you add mailing lists to a connection that you already use for Google Classroom, add the two new scopes to the same API client. Keep the Classroom scopes.

The group scope lets ADAM create, change and delete groups, and change their members. The Groups Settings scope lets ADAM set who may post on each list.

When you test the connection with mailing lists switched on, ADAM also reads your groups and one group’s settings. If an API is off, ADAM says which ones to turn on, for example: “Turn on the Admin SDK API and the Groups Settings API in your Google Cloud project.”

## Choosing the lists

Go to **Administration → Import & Export → Google Workspace** and click **Mailing list settings**.

![The Mailing list settings page, with Keep mailing lists in Google Groups ticked, each kind of list with its On tick box, address pattern, who may post and an example address, and the first subject’s Lists for this subject row](assets/screenshots/google-workspace-mailing-lists/google-workspace-mailing-lists-01.png)

1.  Tick **Keep mailing lists in Google Groups**. Nothing is sent to Google yet.
2.  Tick **On** next to each kind of list that you want.
3.  Check each kind’s address pattern, and choose who may post on its lists. See [Address patterns](#address-patterns) and [Who may post](#who-may-post).
4.  Under **Lists for this subject**, tick the subjects whose classes should have lists.
5.  If you use tag lists, choose the tags under **Tags with a list**.
6.  Click **Save**.

Every list address is in the Google domain that you enter under **Google domain** on the **Google Classroom settings** page. ADAM makes no lists until that domain is set.

### Kinds of list

| Kind of list | Members |
|---|---|
| One list per class, with its pupils | The class’s pupils. The class’s teachers are owners. |
| One list per subject in each grade, with its pupils | The pupils in every class of that subject and grade. |
| One list per subject in each grade, with its teachers | The teachers of every class of that subject and grade. |
| One list per teacher, with the pupils they teach | The teacher, as owner, and the pupils in all their classes. |
| One list per grade, with its pupils | Every pupil in the grade. |
| One list of all current staff | Every current member of staff. |
| One list per grade, with the staff who teach it | The teachers of every class in the grade. |
| One list per subject, with the staff who teach it | The teachers of every class of that subject, in every grade. |
| One list per chosen tag, with the people who have it | The pupils or staff who have the tag. |

The lists for classes, subjects and teachers use only the classes of the subjects that you tick under **Lists for this subject**.

### Address patterns

A pattern makes each list’s address. It may use these placeholders, as each kind of list allows:

| Placeholder | Value |
|---|---|
| `{subject}` | The subject’s short name for addresses, or else its name. |
| `{grade}` | The grade. |
| `{class}` | The class’s description. |
| `{surname}` and `{firstname}` | The teacher’s names, for the teacher lists. |
| `{year}` | The school year. |
| `{tag}` | The tag’s name, for the tag lists. |

These are the patterns that ADAM suggests:

| Kind of list | Pattern |
|---|---|
| One list per class, with its pupils | `{subject}-{grade}-{class}` |
| One list per subject in each grade, with its pupils | `{subject}-{grade}` |
| One list per subject in each grade, with its teachers | `staff-{subject}-{grade}` |
| One list per teacher, with the pupils they teach | `{surname}-{firstname}` |
| One list per grade, with its pupils | `grade-{grade}` |
| One list of all current staff | `staff` |
| One list per grade, with the staff who teach it | `staff-grade-{grade}` |
| One list per subject, with the staff who teach it | `staff-{subject}` |
| One list per chosen tag, with the people who have it | `tag-{tag}` |

ADAM turns each value into something Google accepts in an address:

-   letters become lower case, and accents are dropped;
-   a space becomes a hyphen, except in `{subject}`, where spaces are removed;
-   any character other than a letter, a digit, a full stop, an underscore or a hyphen is dropped.

For example, with the domain `example.com`, the class 10A in Advanced Programme Maths in grade 10 gets the address `advancedprogrammemaths-10-10a@example.com`.

Long subject names make long addresses. Enter a short name next to the subject, such as `apm`, and ADAM uses it in place of the subject’s name. A short name can have up to 30 characters.

Under each pattern, the page shows an example address, such as “For example: …”. If the pattern cannot make an address, it says “This pattern gives no usable address.” This happens when the pattern uses a placeholder that its kind of list does not have.

> [!NOTE]
> The address is how ADAM recognises a list. If you change a pattern, the lists at the old addresses are no longer needed, so ADAM deletes them and creates lists at the new addresses. Leave `{year}` out of a pattern if you want a list to keep its address from one year to the next.

### Who may post

For each kind of list, choose who may send messages to its lists:

-   **Only the list’s owners and managers**;
-   **The list’s members**;
-   **Anyone in the school’s Google domain**.

ADAM suggests **Only the list’s owners and managers** for lists of pupils, so that a pupil cannot write to a whole grade. It suggests **The list’s members** for lists of staff.

ADAM sets this once, when it creates a group or takes one over. After that you can change it in Google, and ADAM leaves your change alone. A change to this setting in ADAM applies only to lists that ADAM creates or takes over afterwards.

### Groups ADAM leaves alone

Under **Groups ADAM leaves alone**, enter the address of each Google group that ADAM must never touch, one to a line. ADAM never creates, changes or deletes these groups, even if a pattern gives the same address. An address without a domain is in the school’s Google domain.

## Starting to sync the mailing lists

Go to **Administration → Import & Export → Google Workspace**. While ADAM is not yet changing the mailing lists, the **Mailing lists** section says: “ADAM is not changing the mailing lists yet. Preview the sync to see what it would change, then choose Start syncing mailing lists.”

1.  Click **Preview the sync**. ADAM works out what it would change, but changes nothing in Google.
2.  When the preview has run, read **Latest preview of the mailing lists**. It lists every group that ADAM would create, take over, change or delete, and every member it would add or remove.
3.  Deal with any [problems](#problems) that the preview found, and change the settings if the lists are not what you want. Preview again.
4.  Click **Start syncing mailing lists**, and confirm.

ADAM warns: “ADAM will create, change and delete Google groups as the preview shows, and keep their members up to date every night. Members added by hand in Google are removed.” From then on, ADAM syncs the lists every night, and whenever you click **Sync now**.

If you also use Google Classroom, each part starts separately. Starting the mailing lists does not start Google Classroom, and the other way round.

![The Mailing lists section of the Google Workspace page, saying that ADAM is not changing the mailing lists yet, with the Lists ADAM manages, Last sync of the mailing lists and Latest preview of the mailing lists headings](assets/screenshots/google-workspace-mailing-lists/google-workspace-mailing-lists-02.png)

## The Mailing lists section

The **Mailing lists** section of the **Google Workspace** page shows:

-   **Mailing list changes held back**: see [Changes held back](#changes-held-back).
-   **Mailing list problems**: see [Problems](#problems).
-   **Lists ADAM manages**: each list’s **Address**, **Kind**, number of **Members**, **Origin** and **State**. Click an address to see the list’s members and [extra members](#extra-members).
-   **Groups ADAM will not touch**: groups that are in Google but are not lists ADAM keeps. ADAM leaves them as they are.
-   **Last sync of the mailing lists** and **Latest preview of the mailing lists**: what each changed, or would change.

The **Origin** column says **Made by ADAM** for a group that ADAM created, and **Taken over** for a group that was already in Google. The **State** column says **Kept in step** or **Paused**.

## What ADAM changes in Google

### ADAM decides who is on the list

ADAM decides every member of a list that it manages:

-   ADAM removes anyone who was added to the group in Google.
-   ADAM adds back anyone who was removed in Google.
-   ADAM puts back each member’s role, such as a teacher’s role as owner.

Do not add or remove members of these lists in Google. Make the change in ADAM, or add the person as an [extra member](#extra-members).

ADAM never removes another group or your whole domain from a list. If a list has one of these as a member, ADAM leaves it there and reports it under **Groups and domains inside a list**.

### Taking over an existing group

If a Google group already has the address of a list that ADAM wants, ADAM takes the group over at the next sync. It does not create a second group. From then on, ADAM decides the group’s members, so anyone in the group whom ADAM would not put on the list is removed. Read the preview before you start syncing, so that you know which groups ADAM will take over.

To stop ADAM from taking over a group, add its address under [Groups ADAM leaves alone](#groups-adam-leaves-alone).

### Deleting lists

When nothing in ADAM needs a list any more, ADAM deletes its group in Google. This happens, for example, when a class is deleted, when you untick a subject or a kind of list, or when you change a pattern. A deleted group’s messages are lost.

ADAM deletes only groups that it manages. It never deletes a group under **Groups ADAM will not touch** or under [Groups ADAM leaves alone](#groups-adam-leaves-alone).

If a group that ADAM manages is deleted in Google, ADAM creates it again at the next sync.

### Pausing deletes nothing

If you untick **Keep mailing lists in Google Groups**, or remove the connection to Google Workspace, ADAM pauses every list. It deletes nothing, and the groups stay in Google as they are. Their **State** shows **Paused**.

When you switch the mailing lists on again, ADAM resumes the paused lists at the next sync.

## Extra members

To put someone on a list as well as the people ADAM puts there anyway, add them as an extra member. For example, add a head of department to a subject’s pupil lists.

1.  On the **Google Workspace** page, under **Lists ADAM manages**, click the list’s address.
2.  Under **Extra members**, click **Add a member of staff** or **Add a pupil**.
3.  Choose the person.
4.  Under **Role**, choose **Member** or **Owner**. An owner may post on the list and manage it in Google.
5.  Click **Add**.

<!-- screenshot: google-workspace-mailing-lists-03.png -->

The next sync adds them in Google. To take someone off, click **Remove** next to their name. The next sync removes them from the list in Google, unless ADAM would put them on it anyway.

An extra member belongs to the list’s address. If next year’s list has the same address, the extra member stays on it.

The page also shows **Members ADAM put on the list**, with each person’s name, address and role.

## Problems

Each sync and preview lists the problems it finds under **Mailing list problems**:

-   **Pupils without a Google address** and **Staff without a Google address**: ADAM cannot put these people on their lists until they have an address in ADAM.
-   **Lists whose pattern gives no usable address**: change the pattern on the **Mailing list settings** page.
-   **Lists that would share an address**: two lists would have the same address. ADAM leaves both out. Change a pattern so that the addresses differ, or give one of the subjects a short name.
-   **Changes Google refused**: Google refused a change. The detail gives Google’s reason. ADAM tries again at the next sync.
-   **Lists that are missing in Google**: the group was deleted in Google. ADAM creates it again.
-   **Addresses used by more than one person**: two people’s addresses lead to the same Google account. ADAM leaves both out of every list until the address is corrected. See [Addresses used by more than one person](google-classroom.md#addresses-used-by-more-than-one-person).
-   **Groups and domains inside a list**: the list has another group, or the whole domain, as a member. ADAM leaves it there.
-   **Removals ADAM held back** and **List deletions ADAM held back**: see [Changes held back](#changes-held-back).

When a sync finds a new shared address, or holds back removals or deletions, ADAM sends a staff notification to every member of staff with the **Manage Google Workspace sync** permission.

## Changes held back

ADAM holds back a large change, in case it is a mistake, such as a changed pattern or setting.

-   **Removals**: if one sync would take more than 20 people off lists, and more than 30% of all the members of the lists ADAM manages, ADAM removes nobody that night.
-   **Deletions**: if one sync would delete more than 3 lists, and more than 20% of the lists ADAM manages, ADAM deletes no list that night.

The rest of the sync goes ahead. The **Mailing lists** section lists the held changes under **Mailing list changes held back**, such as “Delete the list …” and “Take … off …”. If the changes are right:

1.  Click **Carry out these changes**.
2.  ADAM warns: “ADAM will take these people off their lists and delete these lists in Google. A deleted group’s messages are lost.” Confirm.

ADAM starts a sync that carries out the changes. Until that sync has run, the section says “Released: the next sync will carry these out.”

If the changes are not right, correct the settings or the data in ADAM. The next sync then works out the changes again.
