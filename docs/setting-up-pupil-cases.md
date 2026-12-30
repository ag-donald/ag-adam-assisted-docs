---
description: How an administrator sets up pupil cases in ADAM, with the permissions, class overseers, categories and reply templates, and what to do when the viewing log was altered.
---

# Setting Up Pupil Cases

This page is for the administrator who gets [pupil cases](pupil-cases.md#pupil-cases) ready for a school. Nobody can open a case until step 2 is done.

1.  **Record which staff are closely related to pupils.** ADAM finds parents by their ID number, but not an aunt or a family friend. See [Closely Related Parties](closely-related-parties.md#closely-related-parties).
2.  **Give the “Oversee the cases of all pupils” permission** to at least one person, and preferably two. Administrators do not count. See [Permissions for Cases](#permissions-for-cases).
3.  **Give other staff permission** to open cases, or to oversee the cases of their own class. For the second, also [choose the subjects](#class-overseers).
4.  **Check the [categories](#case-categories)**, and write [reply templates](#reply-templates) if you like.
5.  **Choose [how long to keep](#deleting-the-cases-of-past-pupils)** the cases of past pupils.
6.  **If you run your own server,** keep a safe copy of [the key file](#the-key-file).

## Permissions for Cases

The permissions are on the **Pupil Admin** tab, under the **Cases** heading, when [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group):

| Permission | What it allows |
| --- | --- |
| **Open cases for pupils I teach** | Open a case for a pupil in one of your classes |
| **Open cases for any pupil** | Open a case for any pupil |
| **Oversee the cases of all pupils** | Open, see and manage every case, also the confidential ones. For example, for the principal |
| **Oversee the cases of pupils in my grade or form class** | The same, for the pupils you teach now in a subject that the school chose. See [Class Overseers](#class-overseers) |
| **Manage case categories and settings** | Change the settings on this page, without seeing any case |

Permission to open cases does not show anybody the cases of others. Staff without any of these permissions can still be given an action, and find it under **My cases**.

[Who Can See a Case](pupil-cases.md#who-can-see-a-case) explains what each person sees. Nobody sees a case that they are excluded from, or the cases of a pupil to whom they are closely related, whatever their permissions.

## Class Overseers

Grade tutors or form teachers can oversee the cases of their own pupils. This needs two things:

1.  Give them the **Oversee the cases of pupils in my grade or form class** permission.
2.  Go to **Administration → Cases → Case settings**. Under **Subjects of class overseers**, choose the subjects that your school uses for grade tutors or register classes. Click on **Save**.

![The Case settings page, with Register Class chosen under Subjects of class overseers, and the Save button](assets/screenshots/setting-up-pupil-cases/setting-up-pupil-cases-01.png)

Whoever has the permission and teaches a pupil in one of these subjects can see and manage that pupil’s cases. When the class gets another teacher, the new teacher oversees the cases instead.

No subject is chosen at first. Until you choose one, nobody oversees cases by class.

## Case Categories

Every case has a category. Go to **Administration → Cases → Case categories** to add, edit or remove them. ADAM starts with **Academic**, **Attendance**, **Behaviour**, **Family** and **Wellbeing**.

![The Case categories page, with the add a category link and a table of five categories, each with edit and remove links](assets/screenshots/setting-up-pupil-cases/setting-up-pupil-cases-02.png)

Lists of cases show the category, so keep the names neutral. If you rename a category, the cases that have it show the new name. If you remove one, nobody can choose it for a new case, but the cases that have it keep it.

## Reply Templates

A reply template is an outline that is already in the box when somebody first replies to an action, such as “Work in class”, “Homework” and “What have you tried?”. The case manager chooses one for each action, or none. There are no templates at first.

1.  Go to **Administration → Cases → Reply templates for cases**.
2.  Click on **add a reply template**.
3.  Type a **Name**, by which case managers choose the template, and the **Text**.
4.  Click on **Save reply template**.

The template is only a guide. Whoever replies can change it, and ADAM does not check that every part is filled in.

## Deleting the Cases of Past Pupils

Cases hold sensitive personal information, and a school should not keep it for longer than it needs. We recommend that you choose a period:

1.  Go to **Administration → Site Administration → Edit site settings** and open the **Data Management** tab.
2.  Under the **Data Retention** heading, find **Delete the cases of past pupils**.
3.  Choose a period, from **Within 48 hours** to **Five years**. It is counted from the date that the pupil left.
4.  Click on **Save Settings**.

ADAM checks every night, and deletes the cases with all their text. **This cannot be undone.** The setting starts at **Never**.

## The Key File

ADAM encrypts the text of every case. The key is in a file on the server, whose name starts with `keyring`, next to ADAM’s configuration file.

> [!WARNING]
> If you run your own server, keep a copy of the key file in a safe place away from the server. It is not part of [ADAM’s backups](backups.md#backups). Without the key, no case can ever be read again.

ADAM also sends ADAM EduTech a sealed backup of the keys. Nobody can open a case until that backup exists. If somebody tries before then, ADAM says that the keys “have not been backed up”. This usually puts itself right within a few minutes. If the message stays, contact ADAM support at [help@adam.co.za](mailto:help@adam.co.za).

## When ADAM Says “The Viewing Log Was Altered” { #the-viewing-log-was-altered }

ADAM keeps a [log of everybody who opens a case](pupil-cases.md#who-has-read-a-case), and signs every line of it. Every five minutes, it also tells ADAM’s own ping server how far the log has reached. It sends only a number and a signature, and nothing about a pupil, a case or a staff member. So ADAM notices when somebody changes or deletes lines in the database, even the newest ones.

The message then appears on every case. Those who oversee the cases of all pupils also get an email, once for each fault.

### Finding the Cause

There are two usual causes:

-   **An older copy of the database was restored.** The views since that copy are gone. This is expected, and there is nothing to investigate.
-   **Somebody changed the database outside ADAM.** Find out who has access to it.

### Starting a New Log

Once you know the cause, somebody with the **Oversee the cases of all pupils** permission records it:

1.  Go to **Pupils → Cases → All cases**.
2.  Type the **Reason**, in at most 200 characters. Do not write about a pupil or a case.
3.  Click on **Record the reason and start a new log**.

![The message that the viewing log was altered, above the Start a new viewing log form with a Reason field and the Record the reason and start a new log button](assets/screenshots/setting-up-pupil-cases/setting-up-pupil-cases-03.png)

An administrator without that permission cannot do this, not even by using **Login as** for somebody who has it.

ADAM keeps the old log, stores the name and the reason in the new one, and the message goes away. If the log is changed again later, ADAM reports it again. At the bottom of **All cases**, under **New viewing logs**, everybody with the permission can see who started each new log, when and why.

### When No Case Can Be Opened

The message “ADAM cannot write in the viewing log, so no case can be opened” can appear when the server was moved or its [key file](#the-key-file) was lost. Have the key file put back first. That may be all that is needed. If it is not possible, an overseer starts a new log in the same way.

### What ADAM Cannot Notice

ADAM does not notice when the newest lines are deleted within minutes of being written, before it has reported them. It also cannot protect the log from somebody who controls the whole server.

### If You Run a Second Copy of Your ADAM

If a full copy of your database is used as a live site, it can cause this message at your real school. Ask ADAM support to give the copy its own server ID. A [sandbox](sandbox-sites.md#sandbox-sites) that ADAM support set up does not cause it.
