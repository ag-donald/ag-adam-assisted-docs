---
description: How to create, edit and delete classes in ADAM, set the effective date of a change, and view or correct a class's history.
---

# Class Management

You will need to make sure that you have created subjects in ADAM first. To read up about subjects, please [click here](subjects.md#subjects).

A class can be considered a container. Its primary purpose is to link a teacher to pupils and link pupils to an activity, whether academic or otherwise.

## Creating a new class

To create a new class, click on the “**Add new class**” option on the “**Classes**” tab, found under the “**Class Administration**” heading.

To create many classes at once and put pupils into them from one file, use the [Classes import](importing-and-exporting-data.md#importing-classes-and-class-registrations).

https://www.youtube.com/watch?v=UZq1j28OFcs

The following screen is shown:

![The Add a New Class form, showing the Subject, Grade Level, Teacher, Grade, Class Description, Teaching Time, Teaching Venue(s), Reporting Teacher, Teaching Assistants and Language Of Teaching and Learning fields and the Add class button](assets/screenshots/class-management/class-management-02.png)

The different headings are explained below:

-   **Subject**

-   Choose the subject or activity that this class or group belongs to.

-   **Grade Level**

-   If this is an academic subject, please make sure that you choose “NSC/GET: Ordinary Grade (100)”. If it is some other form of class, you can leave this as “Non-academic”.

-   **Teacher**

-   This is the primary teacher that is responsible for the class. One teacher must be chosen, although other teachers can be added later on in the “Teaching Assistants” section below.

-   The list starts with the current staff. Staff whose contracts have not started yet, such as teachers hired for next year, follow under **Starting Later**, so next year’s classes can be given their teachers in advance. Staff who have left come last, under **Previous Staff Members**. See [Staff who start later](staff-information.md#staff-who-start-later).

-   A new class cannot be given a teacher who has left the school. If you choose one, ADAM does not add the class, and the message names the teacher and says that they are not employed at the school.

-   **Grade**

-   Some classes, certainly all academic classes, will have a grade associated with them, however, not all groups and activities do. An example of one that does not is a Sports House which has membership from all grades. If you choose a grade here, you will not be able to add pupils from a different grade.

-   **Class Description**

-   This is a short code that allows you to distinguish different classes within the subject. Often this is the teacher’s initials, for example “A” would result in this class being displayed as “Form 2 A”. For non-academic subjects, a qualifier such as “Seniors” might result in a group being displayed as “Rugby: Seniors”.

-   **Teaching Time**

-   This is submitted to LURITS if it is entered. It is not compulsory and LURITS don’t seem to mind too much if it is omitted.

-   **Teaching Venue**

-   This is used by the [timetable module](timetable-module.md#timetable-module) for informational purposes only. It is an optional field to fill in.

-   **Reporting Teacher**

-   Because a class has been assigned a principal teacher already, this block can be left, most of the time, empty. However, when you wish to have multiple teachers, for example, displayed, you might enter those names here. Note that ADAM will only look at the principal teacher and this block when deciding what name to show next to a class. It does *not* consider the Teaching Assistants.

-   **Teaching Assistants**

-   Teaching Assistants, in spite of the actual meaning of the phrase, allow other teachers to be linked to the class. These teachers are able to, for academics, add marks in the mark book, enter and edit report comments and produce class lists for these classes easily.

-   This list shows only current staff.

-   **Language of Teaching and Learning**

-   This field is only important if your school is a parallel medium school with different classes being taught in different languages. Select the language that this class is taught in so that ADAM uses the appropriate [subject translation](subjects.md#translating-subject-names) when displaying the details of this class.

Once you are happy with the options, click on the “**Add class**” button at the bottom of the page.

ADAM then shows you this confirmation screen:

![The Success screen after adding a class, with links to Enrol students now, edit the new class now and Add another class](assets/screenshots/class-management/class-management-03.png)

This allows you to [enrol pupils in this class or group](class-registration.md#class-registration), to edit and change the settings of the class (see “[Edit an existing class](#editing-an-existing-class)” below, bearing in mind that you will skip the first few steps of selecting a class) or to take you back to add a new class, as you’ve just done.

## Editing an existing class

https://www.youtube.com/watch?v=d0HQOHy9e_8

To edit an existing class, click on the “**Edit a class’s details**” option on the “**Classes**” tab under the “**Class Administration**” heading.

Select the class to edit by first selecting its subject category, then the subject and finally, the class you wish to edit.

When changing the details of the class, please take note of the details about the different fields in [Creating a new class](#creating-a-new-class).

Note that a class’s **Subject** and **Grade Level** cannot be changed once the class exists — choosing a different subject or grade really means creating a different class. These two fields are therefore shown for reference only on the editing screen.

### Setting the effective date of a change

When you edit a class, ADAM records what changed and when, so that the class keeps a full history (see “[Viewing a class’s history](#viewing-a-classs-history)” below). At the bottom of the editing screen there is an “**Effective from**” date, which sets the date your changes take effect. It defaults to today, or to 1 January of the next year while ADAM is in [roll-over mode](year-end-functions.md#roll-over-mode), so that changes you make while preparing for the new year apply from the start of that year.

![The bottom of the class editing screen, showing the Effective from date with its help text about roll-over mode and closed reporting periods, and the Delete class and Save class buttons](assets/screenshots/class-management/class-management-06.png)

-   Leave it as today, or choose a future date, when the change reflects something happening now or going forward — for example, a new teacher taking over next term. Reports for earlier periods keep the previous details. A change with a future date takes effect on that date by itself: you don’t need to edit the class again. ADAM checks for such changes once a day.

-   Choose a date in the past when you are correcting the record — for example, noting that a teacher actually changed earlier in the year.

Back-dating a change into a reporting period whose reports have already been published requires an additional permission, “**Edit class details within closed reporting periods**”. Without it, ADAM will refuse the change and tell you why. With it, ADAM will warn you that already-published reports will reflect the change the next time they are regenerated and the archive refreshed.

## Viewing a class’s history

Every change you make to a class — the teacher, class description, teaching venue, teaching time, reporting teacher or language — is recorded over time. To see this history, open the class’s profile page: click the “**Class Info**” option on the “**Classes**” tab, found under the “**Class Administration**” heading, then choose the subject category, the subject and the class. On the class profile, click the “**History**” tab.

The History tab shows a timeline chart showing the class versions and the reporting period dates.

![The History tab of a class profile, showing a timeline of reporting periods and class versions V1 to V4, and a table of versions with Effective from, Teacher, Description, Venue, Teaching time, Language, Report text, Changed by and Actions columns](assets/screenshots/class-management/class-management-04.png)

This is followed by a table. Each row is the state of the class from a particular effective date, with the most recent at the top. Cells that changed from the previous version are highlighted, and a change of teacher is shown in bold, so you can see at a glance who the teacher was during any part of the year and exactly when something changed. The “**Changed by**” column shows who recorded each change — the earliest entry is marked “cut-over”, meaning it pre-dates history tracking. A change that another program made through ADAM’s API names the API token, for example “**API: Timetabling system**” (see [Changes Made Through a Token](api-access-to-adam.md#changes-made-through-a-token)). The chart above the table shows which version each reporting period’s end date falls into, which helps you understand the details a particular report would have used.

The History tab is shown to staff who can administer the class: those with class administration permission, the class’s own teacher or teaching assistants, and the head of the class’s subject.

### Editing or removing a history entry

If a change was recorded with the wrong details or the wrong date, you can put it right. In the “**Actions**” column of the History table, click the pencil icon next to a version to open the “**Edit class version**” screen. Here you can adjust the teacher, class description, teaching venue, teaching time, reporting teacher, language and the “**Effective from**” date, then click “**Save version**”.

![The Edit class version screen, showing the Subject, Teacher, Class Description, Teaching Time, Teaching Venue(s), Reporting Teacher, Language Of Teaching and Learning and Effective from fields and the Save version button](assets/screenshots/class-management/class-management-05.png)

A version can also be removed when it is safe to do so. A trash icon appears in the “**Actions**” column — and a “**Delete version**” button on the edit screen — only for versions that may be deleted. When you delete a version, the previous version extends to cover the gap it leaves behind. To protect your records, ADAM will not let you:

-   delete the only remaining version, because a class must always keep at least one, or

-   edit or delete a version when marks, comments or other reporting data already exist for the period it covers.

As when editing a class, moving a change into a reporting period whose reports have already been published requires the “**Edit class details within closed reporting periods**” permission.

## Staged classes for next year

Staged classes let you plan next year’s classes before the [year-end roll-over](year-end-functions.md). They are kept apart from the real classes: teachers, pupils and parents do not see them. After the roll-over, you create the real classes from them. Using staged classes is optional.

Navigate to **Classes → Class Administration → Staged classes for next year**.

![The Staged Classes page for next year, with links to add a class, copy this year’s classes, print all the class lists and create real classes, above a table of four classes with their number of pupils and Real class column](assets/screenshots/class-management/class-management-07.png)

Anybody who may add classes can stage them. If you may add only your own classes, or only classes in subjects that you head, you can stage only those.

### Copying this year’s classes

This is the quickest way to start, one grade at a time:

1.  Click on **Copy this year’s classes**.
2.  Choose the grade that the classes are in now, and click on **Show classes**.
3.  Choose the **Classes** to copy.
4.  Under **How to copy them**, choose what happens to the grade and the pupils:
    -   **Move the class up a grade and keep its pupils**
    -   **Move the class up a grade without pupils**
    -   **Keep the class in the same grade without pupils**
5.  If the classes keep their pupils, check **Keep pupils with these statuses**. **Current Enrolment** is chosen to begin with, so pupils who have given notice are left out. Pupils who finish school this year are always left out.
6.  Click on **Copy classes**.

ADAM does not copy the same class twice, and it does not copy a class that would move past the last grade.

![The Copy Classes form for Grade 8, with four classes selected, three choices under How to copy them, and Current Enrolment selected under Keep pupils with these statuses](assets/screenshots/class-management/class-management-08.png)

### Adding a staged class

To plan a class that does not exist this year, click on **Add a staged class**. The fields are the same as those for [a new class](#creating-a-new-class), except that there are no teaching assistants. Add those to the real class later.

### Choosing the pupils

Click on the name of a staged class to see its pupils. To add more:

1.  Under **Add pupils**, choose the grade that the pupils will be in next year, and their **Registration statuses**. To include applicants, choose a status for them, such as the one for those who have accepted a place.
2.  Click on **Show pupils**.
3.  Choose the pupils and click on **Add pupils**.

Pupils who are due to graduate, and applicants who start in a later year, are not in the list.

To take a pupil out, click on **Remove** next to their name.

![The page of one staged class, with links to edit it, print its list and email its pupils and families, a table of its pupils with Remove buttons, and the Add pupils form](assets/screenshots/class-management/class-management-09.png)

> [!WARNING]
> A pupil can be in more than one staged class of the same subject, and ADAM warns you about it. Only one is kept when the real classes are created: the class that the pupil was added to **last**.

### Printing and emailing the lists

-   **Print all the class lists** on the first page, or **Print the class list** on the page of one class, opens a [scratch list](scratch-lists.md#scratch-lists) of the pupils. This needs the permission for class scratch lists.
-   **Email the pupils and families** opens the [Messaging Centre](messaging-centre.md#messaging-centre) with the pupils of the class. This needs permission to use the Messaging Centre. Applicants are listed only if you may send messages to applicants.

### Creating the real classes

You can do this only once the roll-over into the new year has been done.

1.  On the **Staged classes for next year** page, click on **Create real classes**.
2.  Choose the staged classes and click on **Create real classes**.

ADAM creates each class and enrols its pupils:

-   If a class with the same subject, grade and description already exists, ADAM does not make a second one. The pupils join that class, and those already in it stay.
-   A pupil who is in another class of the same subject is moved out of it.
-   Pupils without a current registration status, such as applicants who have not been enrolled yet, are left out, and ADAM names them. Use **Create real classes** again once they are enrolled.

The **Real class** column on the first page shows which classes have been created, and how many pupils still have to be enrolled in each. Once a real class exists, change its details there and not in the staged class.

## Deleting a class

Please follow the same instructions for “Editing an existing class”. On the editing screen, at the bottom, there will be a button to “DELETE CLASS”. Clicking on this will confirm that you are sure you want to continue. Clicking on “Yes, delete this class” will result in the class being deleted and all pupils will be un-enrolled from it.

If the class syncs to Google Classroom, ADAM archives its Google class at the next sync. See [Deleted classes](google-classroom.md#deleted-classes).
