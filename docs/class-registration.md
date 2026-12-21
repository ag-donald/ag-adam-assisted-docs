---
description: How to register pupils into classes in ADAM, by class or by pupil, including back-dated registrations and changing registration dates.
---

# Class Registration

While the word “Class” implies an academic group of pupils, please be aware that ADAM uses a very broad definition and this covers any group of pupils that has a teacher in charge. This includes, for example, sports teams, clubs and societies as well as academic classes.

ADAM allows you to approach the registration process from one of two ways. The first, and most commonly used when the classes are all empty, is to choose a class first and then choose which pupils belong in the class.

The second is used more commonly when a pupil arrives at the school late and needs to be added to already existing classes.

To register many pupils into many classes at once from one file, for example at the start of a year, use the [Classes import](importing-and-exporting-data.md#importing-classes-and-class-registrations). Another program, such as a timetabling system, can also enrol, move and remove pupils through ADAM’s API (see [Changing a Pupil’s Classes](api-registration.md#changing-a-pupils-classes)).

> [!WARNING]
> The most common support issue that we find revolves around the fact that a pupil can only be enrolled in a single class per subject. Thus a pupil cannot be in two “English” classes at the same time. The pupil must first be removed from the first class and then added to the second class.

## Registering Pupils into a Class

On the **Classes** tab, under the **Registration Administration** heading, click on **Subject registrations for a class**.

> [!WARNING]
> If the class does not exist, you will need to create the class first (see “**[Creating a new class](class-management.md#creating-a-new-class)**”).

https://www.youtube.com/watch?v=gQMr6nsfMb8

Once you have chosen a class, you will be presented with two lists – the left showing pupils currently in the class, and the right showing pupils who are not registered for any classes in the subject.

![The Subject Registrations page for a class, with the In this class and Not in this class lists, add and remove buttons between them, and the Show students from and Add students from an existing class options below](assets/screenshots/class-registration/class-registration-04.png)

### To add individual pupils to the class

Highlight the names under **Not in this class** (you can hold down “Ctrl” and click on names in order to select more than one at a time) and then click on **add** to have those names added to the class list. Similarly, pupils can be removed from the class by selecting names under **In this class** and clicking on **remove**.

When you add or remove pupils, ADAM confirms how many were actually changed. If some of the pupils you selected were skipped – for example, because they were already registered for the subject in another class, or were not currently enrolled – ADAM reports the real figure, such as “18 of the 25 selected pupils were added to the class”.

### Show students from a different grade

By default, ADAM will show one grade at a time – typically the grade that is associated with the class. It is possible, using the **Show students from** option and the **Show pupils** button, to change which grade is displayed. This can be very useful for compiling sports teams and other non-academic groups that you may need.

### Add pupils from another class into this one

Many schools will use the concept of a “form class” – that is, a group of pupils which attend many classes together as a single cohort. To mimic this in ADAM, one can enrol pupils into the first subject, for example English, and then for subsequent subjects, one can use the **Add students from an existing class** list at the bottom of the page to copy the registrations from English into the new subject. Choose the class and click **Add pupils** to add all of its pupils to the new class.

> [!WARNING]
> Note again, that if a pupil is registered for the same subject in another class, they will not be enrolled when one chooses a form class to copy its registrations.

### Registering a Pupil into a class for past reporting periods

Occasionally it happens that after a reporting period is closed and published, one realises that they are missing a subject or a mark for a subject. This often happens when pupils transfer into schools or change subjects late in the term and the teachers do not realise until too late that they require a report comment or mark captured.

ADAM uses dates to determine which pupils are members of a class at any specific time. ADAM records the dates that a pupil joins and leaves each class and if, on the ending date for the reporting period, that pupil is a member of the class, then ADAM will allow a report comment and mark to be captured for that subject.

Navigate to **Classes → Registration Administration → Enter back-dated registration**.

Choose the reporting period that you would like to register the pupil for:

![The first step of Back-Dated Class Registration, with a Reporting Period drop-down and a Next button](assets/screenshots/class-registration/class-registration-06.png)

Now select the name of the pupil to register:

![The Back-Dated Class Registration page for Term 1, with a pupil chosen in the Pupil field and a Next button](assets/screenshots/class-registration/class-registration-07.png)

ADAM will then show a list of classes that the pupil was registered for when the selected reporting period ended. Choose a new subject from the list at the bottom and click on **Add Subject**.

![The Back-Dated Class Registration page listing the classes a pupil was registered for during Term 1, with a New subject drop-down set to IsiZulu and an Add subject button](assets/screenshots/class-registration/class-registration-08.png)

Finally, choose the class that the pupil should be added to and click on the button:

![The Back-Dated Class Registration page for the IsiZulu subject, with a New class drop-down and a Back-date a registration to this class button](assets/screenshots/class-registration/class-registration-09.png)

The pupil is now registered in that class for that reporting period.

### Changing the Registration Dates for a Pupil

It may be necessary to change the start and end dates for a pupil’s registration into a class - this can be useful if the back-dated registrations (see [Registering a Pupil into a class for past reporting periods](#registering-a-pupil-into-a-class-for-past-reporting-periods)) doesn’t solve the problem. This can also be used to remove pupils from a class retroactively.

Call up the pupil’s profile and visit their **classes** section. Scroll down to view the **Class Change Record**.

![A pupil's Class Change Record, listing each class registration with its start date, the word present and a grey pencil edit icon, beside the Change Class Registrations options](assets/screenshots/class-registration/class-registration-10.png)

Next to each entry is a light-grey pencil icon. You can click on the icon to edit the record.

![The Modify class registration dates page, showing the Pupil, Class, Registration Start Date, Current Registration set to Yes, an empty Registration End Date, Last Change By and a Save dates button](assets/screenshots/class-registration/class-registration-11.png)

Modify the start date to reflect the required date.

If you wish to specify a **Registration End Date**, ensure that the **Current Registration** setting is set to “No”, otherwise ADAM will discard any date that you enter.

Once done, click on **Save dates**.

> [!WARNING]
> Please note that this method is only intended to be used within a single academic year and that changing a pupil’s registration from one year to another may have deleterious effects! This is particularly true when the classes are associated with a specific grade.

## Registering Classes for a Pupil

If you wish to register classes for an **individual pupil**, which you might wish to do if there is a new pupil who is joining existing classes with existing enrolments.

On the “**Classes**” tab, click on “**Subject registrations for a pupil**” under the “**Registration Administration**” heading.

![The Subject Registrations search page, with a Pupil field and a Next button](assets/screenshots/class-registration/class-registration-13.png)

Search for the pupil you wish to enrol and click on the **Next** button.

A list of current classes is shown for the pupil, with a tab for each subject category:

![The Subject Registrations page for a pupil, with a tab for each subject category and a table of Subject, Assigned Class, Teacher and Actions, with drop and change buttons for each subject](assets/screenshots/class-registration/class-registration-14.png)

Next to each subject is an option to **drop** the subject altogether or to **change** classes within the same subject. The distinction is important here. Dropping will remove any marks from open Reporting Periods whereas changing will transfer marks from one class to another.

Below the list, the **Change Class Registrations** options make other changes. The pupil’s first name appears in each option:

-   **Change multiple classes for** the pupil lists all of the pupil’s current classes on one page, so that you can choose a different class for several subjects at once.
-   **Add multiple new classes for** the pupil lists the subjects that the pupil is not yet registered for, with the classes available in the pupil’s grade.
-   **Add a single class for** the pupil adds one class. Choose the subject category and click **Add**, then choose the subject and the class.

The same options are on the **classes** section of the pupil’s profile.

Clicking on **drop** will produce this confirmation page in ADAM:

![A confirmation page asking whether the pupil must drop Basketball, with Yes and No buttons](assets/screenshots/class-registration/class-registration-15.png)

Confirm by clicking on **Yes**.

If you change a class, ADAM will show other available classes in the same grade as the pupil to choose from:

![The Change Classes page for a pupil’s Afrikaans class, with a New Class list and a Save the Change button](assets/screenshots/class-registration/class-registration-16.png)

Once the correct class has been chosen, click on **Save the Change** to confirm.
