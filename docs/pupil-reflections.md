---
description: How to set up pupil reflection types, readers, permissions and time frames in ADAM, and how staff read, correct and print reflections on reports.
---

# Pupil Reflections

A reflection is a short piece of writing in which a pupil looks back on their learning. Your school chooses which reflections are asked for each term and grade, who reads them, and whether they appear on reports.

Pupils write their reflections on the parent and pupil portal while a time frame is open. Staff read them, can correct or clear them while a second time frame is open, and can print them on reports. ADAM keeps every earlier version of a reflection, so the pupil’s own words can always be recovered.

Setting up reflections takes these steps:

1.  [Create the reflection types](#managing-reflection-types) that your school uses, and choose who reads each one.
2.  [Give the permissions](#permissions-for-pupil-reflections) to the staff who manage and read reflections, and to the pupils who write them.
3.  [Choose what each grade writes](#choosing-what-each-grade-writes) in the reporting period.
4.  [Open the time frame](#opening-the-time-frames) in which pupils write.
5.  If you want reflections on your reports, [add the merge codes](#printing-reflections-on-reports) to your report template.

Reflections do nothing for a reporting period and grade until step 3 is done. Pupils and parents have their own guide, which you can send to them: [Reflections: A Guide for Pupils and Parents](reflections-a-guide-for-pupils-and-parents.md#reflections-a-guide-for-pupils-and-parents).

## Managing Reflection Types

A reflection type is one kind of reflection that pupils write, for example a “Leadership reflection”. Each type has its own instructions for the pupil, an optional word limit, and its own readers.

To manage the types, go to **Administration → Pupil Reflections → Pupil reflection types**. You need the **Manage pupil reflection types** permission.

The page lists every type with its **Name**, **Key** and **Word limit**. Click **new reflection type** to add a type, or **edit** next to a type to change it.

The form has these fields:

-   **Name**: the name that pupils and staff see above the reflection, for example “Leadership reflection”. A type must have a name.
-   **Key**: a short code that report templates use to print this type, for example `leadership`. Use lower-case letters, numbers and underscores only, up to 30 characters. No two types can have the same key. Once pupils have written a reflection of this type, the key cannot change.
-   **Instructions**: the instructions that pupils see above the writing box. Tell pupils what to write about.
-   **Word limit**: the most words a pupil may write. 0 means no limit.
-   **Reader subject**: every teacher of the pupil’s class in this subject reads the pupil’s reflection. Teaching assistants of that class read it too. For example, choose your Sports House subject to make the house teacher the reader. Choose **(none)** if no subject teacher should read this type.
-   **Named readers**: staff who read the reflections of every pupil, for example a school counsellor.

![The Edit pupil reflection type form for a Leadership reflection, showing the Name, Key, Instructions, Word limit of 200, Reader subject set to House, the empty Named readers field and the Save button](assets/screenshots/pupil-reflections/pupil-reflections-01.png)

Click **Save** to keep the type.

> [!WARNING]
> A member of staff who is not a reader does not see the reflection, whatever their position in the school. For example, the academic head cannot read the leadership reflections unless they are a named reader or hold **Read and correct every pupil reflection**.

### The Subject Reflection Type

Every school has one built-in type, **Subject reflection**. It asks a pupil for one reflection on each of a list of subjects. You choose the subjects for each grade in the [reporting period settings](#choosing-what-each-grade-writes).

You can change its **Name**, **Instructions** and **Word limit**. The instructions are shown above every subject’s writing box, and the word limit applies to each subject separately. Its **Key** is always `subject`, and it has no **Reader subject** or **Named readers**. A subject reflection is read by the staff who may enter report comments for that subject (see [Who Reads a Reflection](#who-reads-a-reflection)).

The Subject reflection type cannot be deleted.

### Deleting a Reflection Type

Click **delete** next to the type, and confirm. ADAM stops asking pupils for this type, and it no longer appears in the reporting period settings.

The reflections that pupils have already written are kept. Their readers can still read them on the **Read pupil reflections** page, where the type is marked “(deleted)”, and on the pupil profile. They still print on reports that use the type’s key.

## Who Reads a Reflection

A member of staff reads a pupil’s reflection when one of these is true:

-   They hold **Read and correct every pupil reflection**. They read every reflection of every pupil.
-   They are a named reader of the type. They read that type for every pupil.
-   They teach or assist the pupil’s class in the type’s reader subject. They read that type for the pupils in that class.
-   For a subject reflection: they may enter report comments for the pupil’s class in that subject. This is the case when they teach or assist the class and hold **Enter Own Report Comments**, when they hold **Enter Others’ Report Comments**, or when they [head the subject](subjects.md#heads-of-subject) and hold **Enter report comments for headed subjects**.

No one else reads the reflection.

## Permissions for Pupil Reflections

### Staff Permissions

Two permissions are on the **Reporting Admin** tab, under the **Pupil Reflections** heading, when [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group):

-   **Manage pupil reflection types**: allows the staff member to create, edit and delete reflection types and to choose their named readers.
-   **Read and correct every pupil reflection**: allows the staff member to read every reflection, and to correct or clear any reflection while the **Reflection Editing** time frame is open.

Other readers need no extra permission to read the reflections they read (see [Who Reads a Reflection](#who-reads-a-reflection)). However, the **Read pupil reflections** menu option is shown only to staff who hold **Read and correct every pupil reflection** or **Enter Own Report Comments**. Make sure that every named reader holds one of the two.

The tick boxes in the reporting period settings need **Manage Reporting Periods**, like the rest of those settings.

### Pupil and Family Permissions

Two permissions are on the **Pupil and Family Logins** tab, under the **Pupil Reflections** heading, when [managing a login group’s permissions](security-administration-for-families-and-pupils.md#managing-permissions). Both are off until you give them.

-   **Write reflections**: adds **My reflections** under the **Academic** heading of the portal, where the pupil writes their reflections. A pupil who can write reflections can also read all of their own reflections. Normally, give it to pupils only.
-   **View reflections**: allows parents to read their child’s reflections, but only once the reporting period’s reports are published. Before that, a parent sees nothing, because staff can still change the text. Given to pupils, it lets them read their own reflections without writing.

Give **Write reflections** to parents only when younger pupils need a parent to write for them. What a parent writes is recorded as written by that parent. Staff screens name the parent, so that no reader takes a parent’s words for the pupil’s.

## Setting Up a Reporting Period for Reflections

### Choosing What Each Grade Writes

Go to **Reporting → Reporting Administration → Edit reporting period** and choose the reporting period. On each grade’s tab, under **Other Settings**, the **Pupil Reflections** heading has two settings:

-   **Overall reflections**: a tick box for each reflection type. Each ticked type is asked for once per report. If no types exist yet, ADAM says “No reflection types have been created.” instead.
-   **Subject reflections**: a tick box for each subject in the grade. The pupil writes one reflection for each ticked subject that they take in this reporting period. Click **Tick every academic subject** to tick all the academic subjects at once.

![The Pupil Reflections settings on a grade’s tab of the Edit a Reporting Period page, with Leadership reflection ticked under Overall reflections and the start of the Subject reflections list, where English Home Language and Mathematics are ticked](assets/screenshots/pupil-reflections/pupil-reflections-02.png)

Click **Save** at the bottom of the page. See [Pupil Reflections](reporting-period-administration.md#pupil-reflections) in the Reporting Period Administration page for where these settings sit among the others.

If nothing is ticked for a grade, the pupils in that grade are not asked for any reflections in that reporting period.

> [!NOTE]
> The settings decide what a pupil is asked to write, not what is shown. If you untick a type or a subject after pupils have written their reflections, staff still see those reflections and they still print on reports.

When you add a reporting period and copy the settings from an earlier one, the reflection settings are copied too.

### Opening the Time Frames

Go to **Reporting → Reporting Administration → Edit reporting period time frames**. Two lines control reflections:

-   **Pupil Reflections (for pupils)**: pupils write and change their reflections only while this time frame is open.
-   **Reflection Editing**: the readers of a reflection can correct or clear it only while this time frame is open. This line is in the **Editing Time Frames** section. If that section is hidden, tick **Show the editing time frames** below the table.

Both time frames are closed until you add them, and each one applies to every reflection type in the reporting period. For how to add a time frame, see [Reporting Period Time Frames](reporting-period-administration.md#reporting-period-time-frames).

## Reading and Correcting Reflections

### Reading Overall Reflections

1.  Go to **Reporting → Pupil Reflections → Read pupil reflections**.
2.  Choose the **Reporting period** and the **Reflection**. The **Reflection** list shows only the types that you read.
3.  Click **Next**.

ADAM shows the reflection type and the reporting period, and a count such as “4 of 28 pupils have not written this reflection.” Below it, each pupil you read is listed with their **Reflection**, or “Not written yet.”. A teacher who reads through the reader subject sees one table for each of their classes. A named reader, or a member of staff who reads every reflection, sees one table.

The list includes every pupil in the grades asked for this type, and any other pupil who has written one.

![The Read pupil reflections page for the Leadership reflection, showing the count of pupils who have not written it and a house class table with written reflections in text boxes and rows reading Not written yet.](assets/screenshots/pupil-reflections/pupil-reflections-03.png)

This page shows overall reflections only. If you read subject reflections only, ADAM tells you that they are shown on the report entry screen and on each pupil’s profile.

### Reading Subject Reflections

Subject reflections are shown on the report entry screen. If the pupil has written a reflection on the subject, it appears above the teacher’s comment for that subject, under the heading **Pupil reflection**. See [Report Comments](report-comments.md#basic-principles-of-the-reporting-screen).

![The report entry screen for one pupil, showing the pupil’s reflection under the Pupil reflection heading above the empty comment box for the subject](assets/screenshots/pupil-reflections/pupil-reflections-04.png)

### The Pupil Profile

The pupil profile has a **Pupil Reflections** tab when the pupil has written a reflection that you read. The tab lists the pupil’s reflections by reporting period, with the newest period first. Below each reflection, ADAM shows who last changed it and when.

If the reflection has been changed, a table lists each earlier version, with the columns **Earlier text**, **Written by** and **When**. The pupil’s original words can always be found here. A reflection that has been cleared shows “This reflection was cleared.”, with its earlier versions below.

![The Pupil Reflections tab of a pupil profile, showing a subject reflection and a Leadership reflection corrected by a teacher, with the Earlier text, Written by and When table holding the pupil’s original words](assets/screenshots/pupil-reflections/pupil-reflections-05.png)

### Who Wrote It

When a parent wrote the reflection, the staff screens say so and name the parent: “Written by” on the **Read pupil reflections** page, and “Pupil reflection — written by” on the report entry screen. After a member of staff corrects a reflection, ADAM shows “Last corrected by” and the staff member’s name.

The pupil sees the current text, and is not told who changed it.

### Correcting or Clearing a Reflection

A reader can correct a reflection, for example to fix spelling, or clear it, for example when it is not suitable to print. You can do this only while the **Reflection Editing** time frame is open. Staff who hold **Ignore reporting timeframes** can also do it in the current reporting period when the time frame is closed.

While you may correct a reflection, it is shown in a text box on the **Read pupil reflections** page and on the report entry screen.

1.  Change the text in the box. To clear the reflection, delete all the text.
2.  Click outside the box. ADAM saves the change and shows “Saved.” with your name and the time.

The word limit of the type applies to corrections too. If the text is too long, ADAM does not save it and says how many words it has.

A cleared reflection counts as not written, and it does not print on reports. Staff cannot write a reflection for a pupil who has not written one.

## Printing Reflections on Reports

Reflections print only where a report template asks for them. Report templates print nothing new until someone adds these merge codes:

-   `{subject_reflection}`, inside a subject section: the pupil’s reflection on that subject.
-   `{reflection(key)}`: the pupil’s reflection of the type with that key, for example `{reflection(leadership)}`.
-   A term index prints another reporting period of the report, for example `{subject_reflection[2]}` or `{reflection[2](leadership)}`.

Four classes remove a heading or a block from the report:

-   `-delete-if-no-reflection` and `-delete-if-reflection-present`, inside a subject section, for the subject reflection.
-   `-delete-if-no-reflection-{key}` and `-delete-if-reflection-present-{key}`, for example `-delete-if-no-reflection-leadership`, for an overall reflection.

A pupil who wrote nothing, or whose reflection was cleared, prints nothing. A reflection keeps printing after you untick it in the reporting period settings, or delete its type. To stop it printing, remove its merge code from the template.
