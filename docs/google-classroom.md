---
description: How to connect ADAM to Google Workspace and keep Google Classroom in step with ADAM classes, for Google and ADAM administrators and for teachers.
---

# Google Classroom

ADAM can connect to your school’s Google Workspace for Education domain and keep Google Classroom classes in step with ADAM’s classes. Each class in a subject that the school chooses gets a Google class with:

-   the class’s teacher as its owner;
-   the class’s teaching assistants as co-teachers;
-   the class’s current pupils as students.

When a pupil joins or leaves the class in ADAM, ADAM adds or removes them in Google Classroom that night, or straight away when an administrator chooses **Sync now**. Each teacher decides, class by class, whether ADAM creates a new Google class or uses one that the teacher already has, such as a copy of last year’s class. When a class is deleted in ADAM, ADAM archives its Google class, so that teachers and pupils can still read it.

Nothing is changed in Google until an administrator has looked at a preview of the sync and chosen to start it.

This page has a part for each group of people involved:

-   The school’s **Google Workspace administrator** does the one-off setup in the Google Cloud console and the Google Admin console. See [Setting up the connection](#setting-up-the-connection).
-   **ADAM administrators** choose the subjects, start the sync and deal with the problems it finds. See [Choosing the classes to sync](#choosing-the-classes-to-sync) onwards.
-   **Teachers** choose a Google class for each of their classes. See [My Google classes](#my-google-classes).

Pupils and parents see nothing of this in ADAM. Pupils see their classes in Google Classroom.

## Who can use it

The administrators’ pages are on **Administration → Import & Export → Google Workspace**. They need the **Manage Google Workspace sync** permission, which is on the **Administration** tab under the **Google Workspace** heading when [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group). The **Google Workspace** page links to four more pages:

-   **Connection**: the link to your Google Workspace domain.
-   **Google Classroom settings**: the switch, the subjects, where Google addresses come from, and the deadline for teachers.
-   **Google classes**: every class that syncs to Google Classroom.
-   **Mailing list settings**: the mailing lists that ADAM keeps in Google Groups. See [Google Workspace mailing lists](google-workspace-mailing-lists.md#google-workspace-mailing-lists).

The teachers’ page is **Classes → Class Administration → My Google classes**. Every member of staff can open it, and it shows only the classes of which they are the teacher. Teaching assistants do not see the classes that they assist in. The menu option appears only while **Sync classes to Google Classroom** is on. A user with **Manage Google Workspace sync** can choose for any class, from [the Google classes list](#the-google-classes-list).

## Setting up the connection

ADAM connects to Google as a **service account** with **domain-wide delegation**. The service account acts on behalf of one of your Google Workspace administrators. Someone with administrator access to your Google Workspace domain must do the first two steps: [In the Google Cloud console](#in-the-google-cloud-console) and [In the Google Admin console](#in-the-google-admin-console).

### In the Google Cloud console

1.  Create a project, or choose an existing one.
2.  Turn on the **Google Classroom API** and the **Admin SDK API** for the project.
3.  Create a service account in the project.
4.  Create a key for the service account, and download it as a JSON file.

If you also use [mailing lists](google-workspace-mailing-lists.md#setting-up-the-connection), turn on the **Groups Settings API** as well.

Keep the key file safe. Anyone who has it can act in your Google Workspace domain with the access that you grant in [the Google Admin console](#in-the-google-admin-console).

### In the Google Admin console

Go to **Security → Access and data control → API controls → Domain-wide delegation**, and add a new API client:

-   **Client ID**: the service account’s client ID. ADAM shows it on the **Connection** page once the key file is uploaded.
-   **OAuth scopes**: these scopes, separated by commas. The **Connection** page lists the same scopes.

```
https://www.googleapis.com/auth/classroom.courses
https://www.googleapis.com/auth/classroom.rosters
https://www.googleapis.com/auth/classroom.profile.emails
https://www.googleapis.com/auth/classroom.coursework.students.readonly
https://www.googleapis.com/auth/classroom.courseworkmaterials.readonly
https://www.googleapis.com/auth/classroom.announcements.readonly
https://www.googleapis.com/auth/admin.directory.user.readonly
```

The three `readonly` Classroom scopes let ADAM check whether a teacher has posted in a Google class before it deletes one (see [When ADAM has already created the class](#when-adam-has-already-created-the-class)). The directory scope lets ADAM read your domain’s accounts and their alternative addresses, so that it recognises a person whichever of their addresses ADAM holds. ADAM changes nothing in the directory.

Mailing lists need two more scopes. See [Setting up the connection](google-workspace-mailing-lists.md#setting-up-the-connection) on the mailing lists page.

### In ADAM

Go to **Administration → Import & Export → Google Workspace** and click **Connection**.

![The Google Workspace connection page, listing the OAuth scopes to grant, a message that ADAM is not connected to Google Workspace, the Key file and Administrator account fields and the Save button](assets/screenshots/google-classroom/google-classroom-01.png)

1.  Under **Key file**, choose the JSON key file that you downloaded.
2.  Under **Administrator account**, enter the email address of a Google Workspace administrator in your domain. ADAM acts as this account.
3.  Click **Save**.

The page then shows the service account, the account that ADAM acts as, and the client ID to add in the Google Admin console. ADAM never shows the key again. To replace it, choose a new file under **Key file** and save.

> [!NOTE]
> If you change the service account or the administrator account, ADAM stops syncing. Test the connection, preview the sync and choose **Start syncing** again.

### Testing the connection

Click **Test the connection**. ADAM signs in to Google and reads your domain’s directory. When it works, ADAM says “Connected. Google signed ADAM in as …”. Otherwise it says what is wrong:

| ADAM says | What to do |
|---|---|
| Google has not granted this service account access to your domain. | Add the client ID and the scopes under domain-wide delegation in the Google Admin console. ADAM repeats the client ID in the message. |
| Google does not accept … as the account to act as. | Check the **Administrator account** address, and that the account is a Google Workspace administrator. |
| Turn on the Google Classroom API and the Admin SDK API in your Google Cloud project. | Turn on both APIs in the Google Cloud console. |

Changes in the Google Admin console can take some time to reach Google’s servers. If the test fails straight after you have added the delegation, try again later.

### Removing the connection

Click **Remove the connection** and confirm. ADAM stops keeping Google Classroom classes in step, and it pauses every Google class that it looks after. The Google classes stay in Google Classroom as they are. When you connect again, preview the sync and choose **Start syncing**. ADAM then resumes the paused classes.

## Choosing the classes to sync

Go to **Administration → Import & Export → Google Workspace** and click **Google Classroom settings**.

![The Google Classroom settings page, showing the Sync classes to Google Classroom tick box, the Subjects list, Where a Google address comes from, Google domain, Deadline for teachers to choose and Deadline date](assets/screenshots/google-classroom/google-classroom-02.png)

-   **Sync classes to Google Classroom**: the switch for the whole sync. It is off at first. Nothing is sent to Google until you preview the sync and choose **Start syncing**. Switching it off pauses every Google class that ADAM looks after, at the next sync.
-   **Subjects**: only classes in the chosen subjects sync. This list is separate from the subject setting **Add Classes to Third Party Platforms**, which Google Classroom does not use.
-   **Where a Google address comes from**: how ADAM finds each person’s Google account.
    -   **Each person’s email address**: the email address in the pupil’s or staff member’s record.
    -   **Each person’s username and the Google domain**: the person’s ADAM username, followed by `@` and the **Google domain**.
-   **Google domain**: your Google Workspace domain, for example school.example.com. Enter it when addresses come from usernames.
-   **Deadline for teachers to choose**: when ADAM stops waiting for a teacher to choose a Google class. On that date, ADAM creates a new Google class, with its pupils, for each class still waiting.
    -   **Start of the next term**: the first day of the term after the one in which the class started waiting.
    -   **A set date**: the date in **Deadline date**. For a class that starts waiting after this date, ADAM uses the start of the next term.
    -   **No deadline (wait for each teacher)**: ADAM waits until the teacher, or an administrator, chooses.
-   **Deadline date**: the date for **A set date**, as year-month-day, for example 2027-01-31.

Click **Save**.

A Google class gets only the class’s current pupils whose registration in the class covers today.

## Starting the sync

1.  On the **Google Classroom settings** page, tick **Sync classes to Google Classroom**, choose the subjects and save. While the switch is off, the **Google Workspace** page says so, and a preview does nothing.
2.  On the **Google Workspace** page, click **Preview the sync**. ADAM works out what it would change, but changes nothing in Google. The preview takes a minute or so. Reload the page to see it under **Latest preview**.
3.  Read the preview and the **Problems** list. Correct any addresses in ADAM, and preview again until the preview is what you expect.
4.  Click **Start syncing** and confirm. This button appears once a preview has finished.

ADAM then runs the first sync. From then on, it syncs every night. To sync straight away, for example after a change to class registrations, click **Sync now**.

Until you choose **Start syncing**, the nightly run is a preview only.

When syncing starts, each class in the chosen subjects waits for its teacher to choose a Google class (see [My Google classes](#my-google-classes)). ADAM tells each teacher which of their classes are waiting, with a staff notification and an email. It tells them again in the week before the deadline. The email is the **Google Classroom Reminder (to Staff)** [email template](email-message-templates.md#the-email-templates).

## The Google Workspace page

The **Google Workspace** page shows:

-   **Last sync**: when the last sync started, whether it completed or failed, and each change it made, with **Done** or **Failed** against it.
-   **Removals held back**: shown only when ADAM has held back removals. See [Removals held back](#removals-held-back).
-   **Problems**: what the last sync could not do. See [Problems](#problems).
-   **Latest preview**: the changes that the last preview would make.

<!-- screenshot: google-classroom-05.png -->

### Problems

The sync carries on with everything else when it meets a problem. The **Problems** list groups the problems by kind, each with its class, the person and a detail:

-   **Pupils without a Google address**: the pupil has no email address, or no username, in ADAM. ADAM leaves them out of the Google class.
-   **Staff without a Google address**: a teaching assistant has no Google address. ADAM leaves them out of the Google class.
-   **Classes whose teacher has no Google address**: ADAM cannot create the Google class, or pauses it, until the teacher has an address.
-   **Changes Google refused**: Google refused a change. The detail gives Google’s reason. ADAM tries again at the next sync.
-   **Google classes that are missing in Google**: the Google class has been deleted in Google Classroom. ADAM pauses the class, and its teacher can create a new Google class or use one of their own.
-   **Addresses used by more than one person**: see [Addresses used by more than one person](#addresses-used-by-more-than-one-person).
-   **Removals ADAM held back**: see [Removals held back](#removals-held-back).

When a sync finds a new shared address, or holds back removals, ADAM sends a staff notification, “Google Classroom sync needs your attention”, to every member of staff with the **Manage Google Workspace sync** permission. It links to the **Google Workspace** page. ADAM sends it once, when the problem first appears, not every night.

### Addresses used by more than one person

ADAM checks every Google address that it would use against every current pupil and member of staff, and against your Google directory. It notices two people whose addresses lead to the same Google account, even when they are in different classes. For example:

-   one twin’s address typed into the other twin’s record;
-   an alternative address that belongs to someone else’s Google account.

ADAM cannot tell which of the two is right, so it leaves **both** out. It does not add either of them to a Google class, and it does not remove either of them from a Google class that they are already in. The problem names both people.

Correct the address in ADAM. The next sync then adds them as usual. A class whose teacher shares an address is paused, or is not created, until the address is corrected.

### Removals held back

If one sync would remove more than 20 pupils, and more than 30% of all the pupils in the Google classes that ADAM looks after, ADAM removes nobody that night. This protects your Google classes from a mistake, such as a changed address setting, that would empty them.

The **Google Workspace** page lists the removals under **Removals held back**, class by class, with each person’s name and address. If the removals are right (for example, pupils moved between sets at the start of a year):

1.  Click **Carry out these removals**.
2.  ADAM warns: “A pupil removed from a Google class loses access to their work in it.” Confirm.

ADAM starts a sync that removes exactly the people listed. Until that sync has run, the removals are listed under “Released: the next sync will carry these out.” If the list has changed since you opened the page, ADAM asks you to check it again.

Year end does not cause held-back removals. When a class is deleted at year end, ADAM archives its Google class with its pupils and work in place, rather than removing the pupils.

## My Google classes

**Classes → Class Administration → My Google classes** lists each of your classes that ADAM syncs to Google Classroom. For each one, choose whether ADAM creates a new Google class or uses one that you already have.

![The My Google classes page, listing a teacher's classes as Waiting for you, each with Create a new Google class and Use one of my Google classes buttons](assets/screenshots/google-classroom/google-classroom-03.png)

The **Google class** column shows where each class stands:

| Google class | Meaning |
|---|---|
| Waiting for you | Choose **Create a new Google class** or **Use one of my Google classes**. |
| A new Google class is on its way | You, or an administrator, chose a new Google class. ADAM creates it at the next sync. |
| Synced (new) · *n* pupils | ADAM created the Google class and keeps it in step. |
| Synced (linked) · *n* pupils | ADAM uses your own Google class and keeps it in step. |
| Paused: ADAM has stopped changing it | ADAM leaves the Google class as it is. See [Paused classes](#paused-classes). |
| Its Google class has gone from Google Classroom: create a new one or use one of yours | The Google class was deleted in Google Classroom. Choose again. |
| No longer synced | The class’s subject is no longer one of the chosen subjects. |

If you do not choose by the school’s deadline, ADAM creates a new Google class for you.

### Creating a new Google class

Click **Create a new Google class**. ADAM creates the Google class, with you as its owner, and adds the pupils. It names the Google class after the subject and the class, sets the section to the grade and the year, and sets the room to the class’s venue. ADAM sets these only when it creates the class, so you can rename it in Google Classroom.

### Using one of your own Google classes

Use this to keep your materials from last year.

1.  In Google Classroom, use **Copy class** on last year’s class. A copy keeps the materials, but not the pupils or the stream.
2.  In ADAM, click **Use one of my Google classes** next to the class.
3.  Under **Google class**, choose the copy, and click **Next**. ADAM lists only active Google classes that you own and that ADAM does not already look after.
4.  Read the preview. It shows what ADAM will do to the Google class:
    -   **Add**: the pupils in the ADAM class who are not yet in the Google class.
    -   **Remove**: the students in the Google class who are not in the ADAM class, each ticked. Untick a student to keep them. ADAM never removes a student whom you keep.
    -   **Keep**: the students already in both.
    -   **Teachers**: you stay the owner. ADAM adds the class’s teaching assistants as co-teachers, or takes over those who are already co-teachers. Any other co-teacher is left as they are.
5.  Click **Link**.

<!-- screenshot: google-classroom-06.png -->

> [!WARNING]
> A student removed from a Google class loses access to their work in it.

If a pupil or teaching assistant of the class uses a Google address that someone else in ADAM also has, the preview lists them under **Left out until their address is corrected**, and ADAM leaves them out of the Google class. Do not remove a student you do not recognise until the addresses are corrected. If your own address is shared with someone else, ADAM refuses the link until it is corrected.

You can link a class only once your school has started syncing. ADAM also refuses a link when the class is already linked, or when its Google class is paused.

### When ADAM has already created the class

If ADAM has already created a new Google class for your class, you can still link one of your own. **Use one of my Google classes** stays next to the class. ADAM then deletes the Google class that it made, but only if no teacher has posted, added material or set work in it. Otherwise it refuses, with the message “A teacher has already posted in the Google class ADAM made for this class.”

## The Google classes list

On the **Google Workspace** page, click **Google classes**. The list shows every class that syncs to Google Classroom, with:

-   **Class** and **Teacher**;
-   **State**: “Waiting for the teacher”, “Waiting: a new Google class is on its way”, “Managed” with its number of pupils, or “Paused”;
-   **Created or linked**: whether ADAM created the Google class or a teacher linked their own;
-   **Paused because**: why ADAM paused the class (see [Paused classes](#paused-classes));
-   **Deadline**: when ADAM stops waiting for the teacher.

Click **All**, **Waiting**, **Managed** or **Paused** to show only the classes in that state.

![The Google classes page, with All, Waiting, Managed and Paused filters, a Create all waiting classes button, and classes waiting for the teacher with Create now and Choose buttons](assets/screenshots/google-classroom/google-classroom-04.png)

For a class that is waiting:

-   **Create now** creates its Google class within a few minutes, as if the teacher had chosen **Create a new Google class**.
-   **Choose** opens the teacher’s **Use one of my Google classes** page for the class, so that you can link one of the teacher’s own Google classes for them.

**Create all waiting classes** creates a new Google class for every class still waiting for its teacher, and adds its pupils.

## What ADAM changes and what it leaves alone

-   ADAM changes only the Google classes that it created or that were linked to it. A teacher’s other Google classes are never changed.
-   ADAM removes only the teachers and students it added itself, or took over when a class was linked. A co-teacher that someone added in Google Classroom stays.
-   ADAM removes a pupil from a Google class only once the pupil has left the class in ADAM. A pupil who has no Google address in ADAM stays in the Google class.
-   When a person’s Google address changes in ADAM, ADAM adds the new address before it removes the old one.
-   When a class’s teacher changes in ADAM, ADAM makes the new teacher the owner of the Google class.
-   ADAM sets a class’s name, section and room only when it creates the class, so a teacher’s own renaming is kept.
-   ADAM never deletes a Google class that anyone has posted in.

### Paused classes

A class that stops qualifying, without being deleted in ADAM, is **paused**. ADAM leaves its Google class as it is, and resumes looking after it at the next sync after it qualifies again. The **Paused because** column on the Google classes list gives the reason:

| Paused because | Why |
|---|---|
| No longer synced | The class’s subject is no longer one of the chosen subjects. |
| Teacher without address | The class’s teacher has no Google address in ADAM. |
| Not active in google | The Google class was archived in Google Classroom. |
| Missing in google | The Google class was deleted in Google Classroom. The teacher can choose a new one. |
| Classroom off | **Sync classes to Google Classroom** was switched off. |
| Connection removed | The connection to Google Workspace was removed. |

### Deleted classes

When a class is deleted in ADAM, by hand or by the [year-end functions](year-end-functions.md#year-end-functions), ADAM archives its Google class at the next sync. Teachers and pupils can still read an archived Google class. Deleting a subject deletes its classes, so their Google classes are archived as well.

## Sandbox sites

A [sandbox](sandbox-sites.md#sandbox-sites) never connects to Google, and it does not sync to Google Classroom.
