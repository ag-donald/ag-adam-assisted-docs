---
description: 'How to run the ADAM year-end roll-over: deregister leavers, finalise promotions, choose an action for each class, enrol new admissions and prepare the new year.'
---

# Year-end Functions

The following video provides a walk through of the process. Each step is also described below.

https://www.youtube.com/watch?v=HsoeHjKWUcw

## Before You Begin

Please ensure that your ADAM installation meets the following requirements:

-   **Ensure that there are no open [reporting periods](reporting-period-administration.md#reporting-period-administration).** ADAM will warn you during the upgrade if there are any open. In particular, check that the reporting **period end-date** has passed and that the reporting period is **published**.
-   **Download a copy of your [SA-SAMS database](sa-sams-export.md#sa-sams-export)** before you proceed with the roll-over. Most provinces require a submission of the SA-SAMS database at year-end. Now is a good time to download it before you change any pupil registrations.
-   **The roll-over process will affect your class lists.** Until you have an opportunity to add in your classes for the following year, we suggest that you temporarily [remove the permission which allows pupils and families to see a list of teachers](security-administration-for-families-and-pupils.md#security-administration-for-families-and-pupils) in the pupil and parent portal. This will, of course, depend on how you perform the roll-over and which options you choose when processing your classes in [Step 3: The Roll-Over](#step-3-the-roll-over).
-   **Check your graduating grades.** ADAM allows for a school to have multiple exit points. These are defined by the [graduating grades](grade-settings.md#grade-settings). During the roll-over, any pupil in a graduating grade is moved to the alumni status.

You can also plan next year’s classes before the roll-over, with their teachers and pupils, without changing this year’s. See [Staged classes for next year](class-management.md#staged-classes-for-next-year). This is optional. If you do, [Staged classes in the roll-over](#staged-classes-in-the-roll-over) explains what to choose for them.

## Step 1: Process any Transferring Students

Once your academic year is over, it is time to process the pupils who are leaving the school for any reason *other than graduation* from last year offered by your school. If you are a primary school, for example, then this would exclude your Grade 7 learners and, if you are a high school, this would exclude your Grade 12 learners. ADAM takes care of graduating pupils separately and automatically.

If you **don’t know** which pupils might be transferring, don’t worry: deregistering pupils can be done later and their date of leaving set retroactively. You can deregister a pupil at any time using this same process.

-   On the **Pupils** tab, click on **Pupil Info** which is found under the **Pupil Administration** heading and search for the pupil to be deregistered.
-   Once their profile is loaded, click on the **Admissions Record** section within their profile.
-   Under **Registration Options**, click on the option to deregister the pupil. It names the pupil, for example **Deregister current pupil, Kuhle Young, now**.

![A pupil’s Admissions Record, with the Registration Options Deregister current pupil, Change entry date, Update the current registration status and Print a transfer card, beside the pupil’s registration record](assets/screenshots/year-end-functions/year-end-functions-02.png)

-   Choose a reason for their exit and enter a note if you’d like to record more detail about why they have left.
-   In **First day no longer at the school**, enter the day *after* the pupil's last day. **Do not enter the last day of term.** The pupil's status and classes change on the date you enter, so a pupil deregistered on the last day of a reporting period drops off that period's class lists, grade lists and reports.

![The Deregister a pupil page, with the New Registration Status set to Transferred/Leaver, the First day no longer at the school and Notes fields, and the Deregister button](assets/screenshots/year-end-functions/year-end-functions-03.png)

Repeat these steps for each transferring pupil.

To print a transfer card for each of these pupils, see [Transfer Cards](transfer-cards.md).

## Step 2: Finalising Promotion Decisions

This step tells ADAM which pupils should be moved up into the next grade and which pupils should not be. Although ADAM can calculate promotion decisions based on results, these calculated decisions may not always reflect accurate promotions and transfers to subsequent grades. For this reason, ADAM asks you to check which pupils must be moved to the next grade, and which should be kept in the same grade.

ADAM starts with every pupil ticked, which means that every pupil will be promoted unless you untick them. The promotion decision calculated by ADAM’s promotion results is only a guide and is not used here: a pupil whose promotion decision is “Fail” (or the result your school gave the [final promotion decision](promotion-requirements.md#the-final-promotion-decision)) is still ticked until you untick them.

Additionally, if a decision regarding a pupil’s promotion is made only after the roll-over is complete, don’t worry: it is possible to change the promotions later. Changing it after the roll-over requires a [slightly more manual approach](pupil-information.md#how-adam-works-out-a-pupils-grade) which is otherwise automated in the roll-over process.

-   On the **Administration** tab, click on **Finalise promotion results** under the **Year-end Functions** heading.
-   Choose the **Academic Year** to process and click on **Next**. ADAM allows you to choose a previous year, but this *should only be used in special circumstances and under guidance from support staff!* For a standard end-of-year procedure, you will always choose the year of the academic cycle just past.

![The Finalise Promotion Results page, asking for the Academic Year, with a Next button](assets/screenshots/year-end-functions/year-end-functions-04.png)

-   ADAM lists the pupils who were in the school at the end of the year’s last reporting period and are still in the school on 31 December, with a tab for each grade, starting with the highest grade. A pupil you have already deregistered from a date before 31 December is not listed and is not affected by these decisions. A pupil who joined after the last reporting period is not listed either, and is promoted with their grade. Each tab shows how many of its pupils are ticked: “Grade 12 (140/141)” means that 140 of the 141 pupils in Grade 12 will be promoted. Untick each pupil who is being held back a year. **Select All**, at the top of each tab, ticks or unticks every pupil in that grade.

![The Promotion Results page, with a tab for each grade showing how many of its pupils are ticked, such as Grade 12 (140/141), a Select All tick box and a ticked list of the grade’s pupils with one pupil unticked](assets/screenshots/year-end-functions/year-end-functions-05.png)

-   Click on the **Save Promotion Decisions** button, at the bottom of the page, to record these changes. It is possible to come back and change these promotion decisions, but all changes must be completed before moving to Step 3, below.
-   ADAM shows the page again, with a list of the pupils who are NOT progressing to a higher grade above the tabs. Double check this list and, if necessary, change the ticks and save again to ensure that the correct pupils are promoted.

![The Promotion Results page after saving, listing under The following pupils have not been promoted the one pupil held back in Grade 12](assets/screenshots/year-end-functions/year-end-functions-06.png)

## Step 3: The Roll-Over

The largest and most important aspect of the roll-over is telling ADAM how to help you simplify the process of creating new classes for the following academic year.

### Background Information

ADAM will ask you what it should do with each of the classes that you have created on your system for the current academic year. There are four possible actions:

1.  **Move up with pupils** moves the class to the next grade and keeps its pupils in it.

Using this action will cause “Grade 8 C English” to become “Grade 9 C English” and all the pupils that were in “Grade 8 C English” will now be in “Grade 9 C English”.

Use this action if the class will remain largely the same from year to year, even if the teacher will change.

2.  **Move up, empty** moves the class to the next grade and removes all its pupils from it. This is useful when the subject will be carried through to the following year but the class groups will change significantly.

Using this action will cause “Grade 8 C English” to become “Grade 9 C English”, but the pupils who were in “Grade 8 C English” will no longer be registered for an English class. “Grade 9 C English” will still have the same teacher, but none of the pupils.

3.  **Keep, empty** leaves the class in its grade and removes all its pupils from it.

Using this action will cause “Grade 8 C English” to remain as “Grade 8 C English” and all the pupils who were registered for “Grade 8 C English” will no longer be registered for an English class.

Use this action if you have the same classes with the same teachers in the same grades each year, or for a class that runs every year with new pupils, such as a club. This is mostly used with Primary Schools.

4.  **Delete** deletes the class and removes all its pupils from it.

The following table summarises these four actions:

| Action | Keeps the class and the teacher | Changes the grade of the class | Keeps the pupils in the class |
|---|:-:|:-:|:-:|
| Move up with pupils | Yes | Yes | Yes |
| Move up, empty | Yes | Yes | No |
| Keep, empty | Yes | No | No |
| Delete | No | No | No |

Two kinds of class are treated differently from what the action’s name suggests:

-   **A class in a leaving grade.** A class in the final grade of the school, or in any other [graduating grade](grade-settings.md#grade-settings), has no grade to move up to. If you choose either “Move up” action for it, ADAM deletes it instead.
-   **A class that is not assigned to a grade**, such as a sports house or a school club. It cannot move up. “Move up with pupils” leaves it exactly as it is, with all its pupils, and “Move up, empty” only removes its pupils, which is the same as “Keep, empty”.

You do not need to remember these rules: ADAM marks each of these classes with a ⚠ when you choose its action, and says what will happen to it.

The following examples might provide some context for when to use the different actions:

-   In a high school, subjects like “Geography” and “History” in Grades 10 and 11 usually keep the same enrolments from year to year. These classes would be given “Move up with pupils” to merely change the class grade, but keep the pupils enrolled. If the teacher changes, this could be done later.

-   If the class is going to change significantly in its make up, it might help to have a new, empty class ready in the following grade, but to remove the pupils from it which will allow them to be entered into new classes. In this scenario, choose “Move up, empty”. *This action is chosen least often. This is not to say that it is* never *chosen, but you are probably doing something inefficient if you choose it for most of your classes!*
-   In primary schools, class teachers generally remain the same in each grade. It may thus be best to choose “Keep, empty”. This will keep the classes for a particular grade, but deregister the pupils who will have moved up to the next grade.

-   Finally, any class which does not need to be taken into account in the following year should be given “Delete”.

### Staged Classes in the Roll-Over

This section applies only if you planned some of next year’s classes as [staged classes](class-management.md#staged-classes-for-next-year). Schools without staged classes do not see the **Staged** action.

Work in this order:

1.  Stage the classes.
2.  [Finalise the promotion decisions](#step-2-finalising-promotion-decisions).
3.  Perform the roll-over, and leave the staged classes in the **Staged** box.
4.  [Process the new admissions](#step-4-processing-new-admissions).
5.  [Create the Term 1 reporting period](#step-5-create-a-term-1-reporting-period).
6.  [Create the real classes](class-management.md#creating-the-real-classes) from the staged ones.

When a class has a staged class for next year, ADAM offers a fifth action, **Staged**, and puts the class in its box for you. This year’s class ends, and all its pupils are removed from it. The staged class is safe: you create the new class from it after the roll-over. Each class in the box shows its staged class and the number of pupils in it. If that staged class has no pupils, it is marked with a ⚠.

![The Staged box, holding four Grade 8 classes, each showing its Grade 9 class for next year and that 12 pupils are staged, with a button to return all four to the list](assets/screenshots/year-end-functions/year-end-functions-14.png)

ADAM knows that a staged class replaces a class if you [copied it from that class](class-management.md#copying-this-years-classes) and moved it up a grade, or if neither has a grade. Any other class is not in the box:

-   If you **added** the staged class yourself, choose **Delete** for this year’s class that it replaces.
-   If you copied the class and kept it **in the same grade**, choose the action that this year’s class needs. For example, “Grade 8 A” can still move up to “Grade 9 A” while its copy becomes next year’s “Grade 8 A”.

You can take a class out of the **Staged** box and give it another action, but this is seldom what you want. The summary page then warns you:

-   **Pupils will be mixed.** This year’s class keeps its pupils, and the staged class joins it because the two have the same subject, grade and description. Everybody who is already in the class stays in it, and the staged pupils are added.
-   **Two classes will exist.** This year’s class is still there after the roll-over, and the staged class becomes another class.

![Two warnings on the roll-over summary: Pupils will be mixed, naming a class whose 12 pupils move up into a class with 12 staged pupils, and Two classes will exist, naming a class that moves up beside its staged class](assets/screenshots/year-end-functions/year-end-functions-15.png)

These warnings do not stop the roll-over. To correct a class, click on **Go back** and choose **Staged**.

### Performing the Roll-over

-   On the **Administration** tab under the **Year-end Functions** heading, click on the **Perform year-end functions** option.
-   If ADAM detects any problems at this point, you will be notified. Common problems include:

1.  Having a reporting period still open. All reporting periods must be closed and finalised. Ideally, the publishing date should also have passed.

2.  Not having processed the promotions yet (see [Step 2](#step-2-finalising-promotion-decisions)).

3.  Having already performed the roll-over for the year.

4.  Having no academic data for the year: ADAM does not roll over a year that has no reporting periods. This also stops a second roll-over by mistake straight after the first, because the next year has no reporting periods yet.

If, however, ADAM gives you the option of entering in a random string of capital letters to proceed with the roll-over, then your system has met all the requirements.

-   Type the random characters into the **Confirmation** box and click on the “**Go!**” button.

![The Year-end Procedure confirmation page for the roll-over, warning that it cannot easily be reversed and listing what it will do, with the Random Text, the Confirmation box and the Go! button](assets/screenshots/year-end-functions/year-end-functions-08.png)

-   ADAM now lists the classes that do not have an action yet, under **Classes without an action**, grouped by subject. To begin with, this is every class in the school, except those with a staged class for next year: they are already in the [**Staged** box](#staged-classes-in-the-roll-over). ADAM gives no other class an action until you choose one.

![The Classes without an action list, showing 1305 of 1305 classes still need an action, filtered by grade 9 perspectives with Tick all shown ticked, and the Move up with pupils, Move up, empty, Keep, empty and Delete buttons each showing 7](assets/screenshots/year-end-functions/year-end-functions-09.png)

-   To give classes an action, tick them and click on the button for the action, next to **Give the ticked classes this action:**. Each button shows how many classes are ticked. You can also drag a class, or a group of ticked classes, onto one of the boxes below the list.
-   To deal with many classes at once, type in the filter box. ADAM then shows only the classes whose names contain every word that you have typed, for example **grade 12** or **grade 9 perspectives**. Tick **Tick all shown** to tick every class in the filtered list, and click on the action. Each word must match the start of a word in the class’s name (its subject, grade, description or teacher), and a number must match the whole number, so **grade 1** shows the Grade 1 classes but not Grade 10, and **grade 12** still shows a class named “Grade 12A”. A class whose subject name itself contains a number, such as “Mathematics - Paper 1”, can still appear. Add more words to narrow the list.
-   Once a class has an action, it leaves the list and appears in the box for that action, so filtering and ticking again cannot change it by accident. Each box explains its action, and each class in a box shows what will happen to it, for example “Moves up to Grade 11. 24 pupils move with it.” A class that will be treated differently from the box’s name is marked with a ⚠, such as “⚠ Deleted: Grade 12 is a leaving grade.”, and the box’s heading counts how many of its classes are marked.

![The four action boxes, Move up with pupils, Move up, empty, Keep, empty and Delete, each explaining its action and listing its classes with what will happen to each, and two classes marked with a warning sign as handled differently](assets/screenshots/year-end-functions/year-end-functions-12.png)

-   To change your mind about a class, click on the **×** next to it, or on **Return all** at the bottom of its box to return every class in that box. The classes go back to the list, where you can choose again.
-   ADAM remembers your choices in this browser, so you can reload the page or come back to it later. When it restores earlier choices, it says so at the top of the page and offers a **Start again** button, which clears every action.
-   The bar at the top of the page counts the classes that still need an action, and the **Next** button is not available until every class has one. Once the bar reads “Every class has an action. You can continue.”, click on the “**Next**” button.

-   Nothing has changed yet. ADAM now shows a summary of the roll-over to check before it starts:
    -   what the roll-over will do, such as deregistering the pupils in your final grade;
    -   a table with the number of classes and pupils for each action;
    -   a warning if a choice would mix this year’s pupils with [staged pupils](#staged-classes-in-the-roll-over), or leave two classes;
    -   any classes that will be treated differently from their action’s name, such as a Grade 12 class given “Move up with pupils”, which is deleted because Grade 12 is a leaving grade;
    -   every class under its action, with what will happen to it. Click on an action, such as **Delete: 12 classes**, to open its list.

![The roll-over summary, saying nothing has changed yet, listing what the roll-over will do, counting the classes and pupils for each action, and warning about classes in a leaving grade that are deleted although their action moves them up](assets/screenshots/year-end-functions/year-end-functions-13.png)

-   To change what happens to a class, click on **Go back**. ADAM returns to the classes with your choices as you left them.
-   When you are sure, click on **Roll over now**. This is the step that starts the roll-over, and it cannot easily be undone.

-   At this point, **ADAM creates a backup of the database** and, once done, performs the required operations on the classes and processes the promotions and graduations. A progress page shows how far it has got. The backup can take as long as 10 minutes, during which it is normal for the progress bar to remain at 5%. Please be patient! If you end up waiting for much longer than this, please contact us!

![The Queue Monitor page for the Year-end Roll-over, with the progress bar at 5% and the job result saying the database backup can take as long as 10 minutes](assets/screenshots/year-end-functions/year-end-functions-10.png)

-   When the roll-over is finished, ADAM reports “Congratulations! Your roll-over is complete.” Under **What to do next**, it links to the next steps: process admissions and enrolments, add the Term 1 reporting period and, if you have staged classes, create the real classes from them.

![The page after the roll-over, saying that it is complete, with three numbered links under What to do next: Process admissions and enrolments, Add the Term 1 reporting period, and Create real classes from 5 staged classes](assets/screenshots/year-end-functions/year-end-functions-16.png)

ADAM does not start the roll-over, and explains why, if:

-   a roll-over is already in progress, for example because **Back** was clicked during the backup. ADAM offers a link to the roll-over’s progress instead;
-   the roll-over for that year has already been completed, or the year has no reporting periods;
-   the classes have changed since the page was loaded, for example because someone else added a class. Start the year-end procedure again;
-   a class in the **Staged** box no longer has a staged class, for example because someone else deleted it. Choose another action for the class;
-   a backup of the database could not be made.

### Roll-over Mode

Once ADAM has completed the roll-over, you will notice that as you work your way back to the menu and into other functions in ADAM, ADAM will report that it is in “**Roll-over mode**”. This happens only if the roll-over was completed before the end of the calendar year. If the roll-over is performed at the start of the next calendar year (in January), then ADAM will not enter the roll-over mode. “Roll-over mode” stops automatically on 1 January when normal operation can resume.

![The banner saying ADAM is currently running in roll-over mode and is ready for the new year](assets/screenshots/year-end-functions/year-end-functions-11.png)

In roll-over mode, ADAM will assume that the date for a number of operations is 1 January of the following year. This allows you to start working on your classes.

This includes the classes themselves. ADAM shows each class as it will be on 1 January. If a class has a change dated 1 January, such as next year’s teacher, that change appears everywhere the class is named, for example in class lists and drop-down lists. When you edit a class, “**Effective from**” is filled in with 1 January, so your change takes effect on that date unless you choose another. See [Setting the effective date of a change](class-management.md#setting-the-effective-date-of-a-change).

It also includes staff employment contracts. As soon as the roll-over finishes, ADAM checks every contract as at 1 January:

-   A contract that starts on 1 January becomes current. A new teacher can log in straight away, and appears among the current staff, for example in the **Teacher** list when you add or edit a class.
-   A contract that ends on 31 December ends. The staff member can no longer log in, and moves to **Previous Staff Members** in the staff drop-down lists.

Staff whose contracts start later in the new year appear under **Starting Later** in the staff drop-down lists, and can be given classes already. See [Staff who start later](staff-information.md#staff-who-start-later).

## Step 4: Processing New Admissions

New admissions to the school need to be registered as current pupils in order that they can be registered into classes.

-   On the **Admissions** tab, under the **Pupil Administration** heading, click on the **Process admissions and enrolments** option.
-   ADAM will show a list of pupils waiting to be admitted into the school for that year.

-   Note that if someone’s admissions date is set for the following year, in error perhaps, then they will not show up on this list until their entry date has been changed. This can be done by visiting the **Pupil Info** page and clicking on their **Admissions Record**, then on **Change entry date**.

-   Any pupils whose entry dates have passed are automatically selected, but other pupils can also be selected to enrol. These pupils will have their entry dates change to the current date. If ADAM is in roll-over mode, this will automatically be 1 January.

-   Click on “**Enrol pupils**” at the bottom of the screen to process the enrolments.

-   ADAM will show a list of pupils that have been enrolled.

If you have already created the real classes from your [staged classes](class-management.md#pupils-who-become-current-later), ADAM also enrols the new pupils in the classes they were staged for, and says how many pupils it placed.

## Step 5: Create a Term 1 Reporting Period

**Please do this step as part of your roll-over! Don’t leave it until later!**

Until a new reporting period is created, you may find that each pupil, in the search menus, will still have their default class from the year before showing. This can be disconcerting since this often will include the incorrect grade.

In addition, when messaging pupils, ADAM will look to the last class registration that coincided with a reporting period (which, if you like, “confirms” the registration). Without a reporting period created for the new year, the last reporting period will have last year’s classes and - importantly - include any children that might have left and ignore and new pupils that may have arrived.

As soon as a reporting period is created, ADAM will be able to accurately determine the correct – and new – class information to show in that search list.

-   On the Reporting tab, click on the Add reporting period option under the Reporting Period Administration heading.

-   Enter the name, short name and the start and end dates of the reporting period. If you know the rest of the information, then you can add that in also, but it can always be updated later.

## Step 6: Update Class Registrations and Class Details

This final step is to ensure that the class registrations are accurate for the following year.

If you planned your classes as [staged classes](class-management.md#staged-classes-for-next-year), first [create the real classes from them](class-management.md#creating-the-real-classes). Then check:

-   **Pupils who are not in their classes yet.** The report [Pupils not enrolled in their classes](class-management.md#pupils-not-enrolled) lists them with the reason. It includes pupils who were held back after they were staged, for whom you must choose the right class.
-   **Teaching assistants.** They are not part of a staged class. Add them to each class that was newly created.

Then use the steps below for anything that is left.

1.  Add new classes – especially for junior grades if the classes were “moved up” as part of the roll-over procedure.

2.  Edit details of classes where teachers or class descriptions might change.

3.  Enrol pupils into the classes as required.

If you need any help with the year-end procedure, email help is available throughout December with a 24-hour turnaround on requests. Telephonic support may be available, but unfortunately cannot be guaranteed during this holiday time.

---
