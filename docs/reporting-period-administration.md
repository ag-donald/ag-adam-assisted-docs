---
description: How to add and edit reporting periods in ADAM, set each grade's report template, reporting screen and calculation options, and manage reporting time frames.
---

# Reporting Period Administration

A reporting period is equivalent in many ways to a school term. Each reporting period can produce a single report for each of the grades in the school. If your school requires more than one report per term for any particular grade, it is likely that you will require two reporting periods. To clarify your school’s particular requirements, please contact your ADAM support representative who will discuss your options with you.

## Adding a new Reporting Period

https://www.youtube.com/watch?v=i5gUJCNoRqQ

At the start of each new term, a new reporting period needs to be created. These can be created for the year in advance, but it is not advised to create any reporting periods beyond the end of the current academic year.

On the **Reporting** tab, under the **Reporting Administration** section, click on the **Add reporting period** option.

![The Add a Reporting Period form, showing the Period Name, Shortened Name, Period Dates, Publish Date and Copy settings from fields and the Add a new Reporting Period button](assets/screenshots/reporting-period-administration/reporting-period-administration-01.png)

Fill in the appropriate settings for the reporting period. At the bottom, you can also choose which reporting period you’d like to copy the settings from. This enables you to quickly set up a new reporting period with similar settings to a previous report.

These settings are shared across all the grades. They are discussed as follows:

-   The **Period Name** is used in most formal places on the site that refers to this reporting period, including on many of the reporting templates that have been developed. Care should be taken when entering this value. Typically we recommend something along the lines of Term 1, 2012.
-   The **Shortened Name** is used on some of the academic progress graphics and can only be 5 characters long. We recommend using something in the form “T1\-19” to represent Term 1, 2019, or perhaps “S2-19” to represent Semester 2.
-   The **Period Dates** are the start and finish of the term. **The end date is particularly important** since when looking at historical data, ADAM considers the end date of the reporting period to see if a pupil was enrolled in a class for a particular reporting period. The pupil is considered to be enrolled if they were enrolled on the end date.
-   The **Publish Date** and time are used by ADAM to determine at what time parents and pupils are allowed to see these reports on the parent and pupil portal. This date can be set before the end of the reporting period if required. Take note, however, that any changes to classes prior to the end of period date will have an impact on the report.

> [!NOTE]
> The end date must fall on or after the start date. If you enter an end date that is earlier than the start date, ADAM will not create the reporting period and will show the message “The reporting period start date cannot be after the end date. The reporting period was not created.” Correct the dates and try again.

Once you’re happy with these settings, click on the **Add a new Reporting Period**  button at the bottom. ADAM will now show you some additional settings as well as the grade specific settings for this reporting period. Have a look at [Editing a Reporting Period](#editing-a-reporting-period) for more information.

## Editing a Reporting Period

Whether you’ve just added a new reporting period or are editing an existing reporting period, you will see the same screen. Navigate to **Reporting → Reporting Administration → Edit reporting period**.

![The Edit a Reporting Period page, showing the period settings with Formal Report and Show on Parent/Pupil Portals, and a row of grade tabs with arrows pointing from the Report Template setting to the tabs](assets/screenshots/reporting-period-administration/reporting-period-administration-02.png)

> [!WARNING]
> If the correct grades are not shown, you can change the starting and ending grades in the [Site Settings](changing-site-settings.md#changing-site-settings).

At the top of the screen are the same settings for the reporting period which were set when the [period was added](#adding-a-new-reporting-period). These can be changed here if required.

> [!WARNING]
> Please be circumspect about changing the period’s end date. It can have unintended consequences. ADAM uses this date to see who should be in each class. If you change this date after the fact, you may find pupils “disappear” from their classes because they were not enrolled in those classes on that date.

> [!NOTE]
> The end date must fall on or after the start date. If you save the page with an end date that is earlier than the start date, ADAM rejects the change and shows the message “The reporting period start date cannot be after the end date. No changes were saved.” None of the other changes you made on the page are saved either, so correct the dates and save again.

Additional settings control whether this reporting period is considered a **formal report** (in other words, whether it will collect marks for the pupil, as opposed to, say, comments or other behavioural indicators), and whether the reporting period should be shown at all to parents and pupils on their respective **portals**.

### Report Template Options

Each grade is able to have its own reporting template with its own set of requirements. These appear under the heading **Report Template**:

![The Report Template section for a grade, showing the Report Template drop-down list, three Periods to Display slots and the Comment box](assets/screenshots/reporting-period-administration/reporting-period-administration-05.png)

-   The **Report Template** field determines which template will be used with the grade that has been selected. Note that ADAM will only show enabled templates here (unless a selected template has since been disabled, then it, too, will show). A template that belongs to your school has “(school template)” after its name (see [School Templates](report-publishing.md#school-templates)). See the section on [managing reporting templates](report-publishing.md#managing-report-templates) for more information.

    If a grade is set to have “(No Report)”, then ADAM will not generate reports for them, and their list of historical reports will not reflect a report from this reporting period.
    
-   If a template has been chosen that displays results from multiple terms (most likely because you have a mark grid which displays information from other reporting periods), you will have the option to enter which terms are displayed and in which order.

    Choose terms in the order they should be displayed. For earlier terms in the year, it is almost certain that at least one or more of the later terms will need to be set as “-- No term --”. If you are setting up a term 2 reporting period, for example, please do not create and set Terms 3 and 4 in that reporting period. While you might not notice anything odd at the time, if you were to produce a historical “Term 2” report, ADAM would then include Term 3 and 4’s results on that report. This can be confusing! How could an end of year mark be present on a Term 2 report?

    To make these choices easier to check, each reporting period in the dropdown now shows its date range, always ending with the year — for example “Term 1 (10 Jan - 15 Mar 2026)”. The periods are also grouped under a heading for each year. This is especially helpful when you have copied the settings from a previous period, since those slots will still be pointing at the previous year’s terms.

    ![The Periods to Display slots of the Report Template section, where each reporting period shows its date range ending with the year, which is highlighted](assets/screenshots/reporting-period-administration/reporting-period-administration-17.png)

    If a slot is pointing at a reporting period from a different year to the one you are editing, ADAM shows an amber warning next to that slot reading “⚠ from 2025 — different year” (with the relevant year). The warning updates live as you change a slot, so choosing a term from the correct year, or setting the slot to “-- No term --”, clears it immediately.

    ![The Periods to Display slots with the first slot pointing at a 2024 reporting period, highlighted with the amber warning from 2024 — different year](assets/screenshots/reporting-period-administration/reporting-period-administration-18.png)
    
-   The **Verification Page** setting adds a page with a verification code to the end of each report, so that universities and schools can check the report at verify.adam.co.za. The default is **No**. The setting appears only once ADAM has connected your school to report verification. See [Switching the Verification Page On](report-verification.md#switching-the-verification-page-on).
-   The **Comment** is a comment that typically is added to your report template. It may consist of a message giving notice of the term start dates and so on.
-   The **Qualification** field tells ADAM which qualification is associated with this grade. This impacts how ADAM calculates promotion decisions as well as which symbol set it uses for its results.

### Reporting Screen Options

The next set of options, under the heading **Reporting Screen**, determine what fields ADAM will display on the reporting page for these grades:

![The Reporting Screen section for a grade, showing the Marks, Comments, General Syllabus Comment, Learning Outcome Levels, Learning Outcome Comments and Assessment Standard Levels options and the Academic Behavioural Indicators field](assets/screenshots/reporting-period-administration/reporting-period-administration-06.png)

-   The **Marks** field tells ADAM whether marks for the report should be collected or not. “Yes”, indicates that marks are to be collected for this reporting period, “No”, that they aren’t, and “Symbols only” indicates that no marks are collected, but symbols are. Mostly, this is set to “Yes”. Foundation Phase grades would have it set to “No”.
-   The **Comments** field indicates whether comments will be recorded for each subject. Note that if *any* comments are required, then the value of this field must be set to yes, even if many (or most) of the subjects do not require comments.
-   A **General Syllabus Comment** is a comment block that will appear at the top of a class’s reporting screen which allows the teacher to capture a general comment that will apply to all pupils in the class. Unless the template is specifically programmed to deal with it, the general comment will appear as a paragraph before the pupil’s individual comment.
-   It is also possible to have ADAM display the **Learning Outcome Levels**. LO Levels can be drawn automatically from the markbook. Since we have now done away with Outcomes Based Education, many schools prefer to think of Learning Outcomes as “topic areas” instead. Have a look at the section on [managing Learning Outcomes](learning-outcomes-and-assessment-standards.md#managing-learning-outcomes). *Note that your reporting template must specifically support Outcome Levels for them to display.*
-   The **Learning Outcome Comments** field allows a comment to be recorded for each Learning Outcome. *Note that your reporting template must specifically support Outcome Comments for them to display.*
-   The **Assessment Standard Levels** option indicates whether this grade records Assessment Standards for their reports or not. *Note that your reporting template must specifically support Assessment Standard Levels for them to display.*
-   The **Academic Behavioural Indicators** fields allow schools to collect indicators about items such as behaviour, work ethic and so on. There is a field specifically for “Academic” indicators and then a field, in spite of its name, for everything else. To collect these for a report, they should be entered as follows:

```
Effort:1,2,3,4,5
```

It is also possible to have more than one behavioural indicator by separating them with a vertical “pipe” character: |

```
Effort:1,2,3,4,5|Behaviour:Good,Indifferent,Bad|Punctuality:Early,Late
```

The teachers, in this example, will have five options to choose from for “Effort”, three options to choose from for “Behaviour” and two for “Punctuality”.

Once reporting has started, please be careful when changing any of the descriptions or options for the behavioural indicators.

### Calculation Information and Options

The next set of options is titled **Calculation Information** and allows you to determine how ADAM will calculate the results for these reports:

![The Calculation Information section for a grade, showing the Year-to-Date Calculation, Qualification and Aggregate Calculation drop-down lists](assets/screenshots/reporting-period-administration/reporting-period-administration-07.png)

-   The **Year-to-Date Calculation** determines how ADAM calculates the pupils’ year-to-date results (or, at the end of the year, effectively their promotion result). This dropdown shows a list of [Aggregated Results Calculations](aggregated-results.md#aggregated-results). You can choose one here. If you need to set one up first, you can do so and return later to edit this reporting period and select the calculation.
-   The **Qualification** sets a default qualification that should be used for this reporting period. This impacts the levels that are awarded for the differing symbols. For more information, please see the section on [academic qualifications](academic-qualifications.md#academic-qualifications).
-   The **Aggregate Calculation** field indicates how ADAM calculates the aggregate marks. There are four options that can be chosen:

-   Weighted Average calculates an average influenced by the weighting associated with each subject (see [Editing a subject](subjects.md#editing-a-subject)). *This is the normal setting for IP and GET phase pupils.*
-   Top _n_ Subjects calculates a weighted average using only the top seven subjects.
-   Top _n_ Subjects (with compulsory) calculates a weighted average using any subjects that are marked as **compulsory for aggregate calculation** with the highest from the remaining subjects until _n_ subjects have been included. *This is the option typically chosen for* *NSC* *grades.*
-   Top _n_ Subjects (with compulsory, Maths/Lit combo) calculates the average using the above calculation with the added step of checking whether a candidate offers both Mathematics and Mathematical Literacy. Using the Umalusi guidelines, if the result for Mathematics is 50% or higher, the Mathematical Literacy result is discarded. If it is not, the Mathematics mark is discarded.
-   Other uses a calculation built from blocks. Choosing it shows an editor below the field. See [Custom Aggregate Calculations](aggregate-calculations.md#custom-aggregate-calculations).

### Other Settings and Advanced Options

At the bottom, a section on **Other Settings** exists. Here you can toggle the Pupil Goals for the reporting cycle, choose the [pupil reflections](#pupil-reflections) that the grade writes, and show the advanced settings:

![The Other Settings section for a grade with Enable Pupil Goals, and the Pupil Reflections heading with one overall reflection ticked and the first subjects of the list, two of them ticked](assets/screenshots/reporting-period-administration/reporting-period-administration-08.png)

Below the list of subjects, **Show/hide advanced settings…** shows the rest of the grade’s settings:

![The advanced settings of a grade, from Mark Review Template, the comment limit and Learning Outcome options to the mark book, portal and term mark options](assets/screenshots/reporting-period-administration/reporting-period-administration-20.png)

-   If you want to enable the [pupil goals](goal-setting.md#goal-setting) module of ADAM, you can set that option to “Yes”.
-   The **Mark Review Template** field can be ignored for most circumstances. *Since the early days of ADAM, the default mark review template is able to be adapted to meet most schools’ needs and thus this setting is generally redundant. Leave it set on “(No Report)”.*
-   It is possible to **Enforce a Comment Limit** for your comments. Note that this applies to all comments across all subjects in the grade. Once set to “yes”, the **Comment Limit** field is enabled and a value can be entered in there. This is the number of characters allowed in the comment.
-   The **Learning Outcome displays…** field tells ADAM whether to publish the LO symbol or the actual percentage that was attained in that Learning Outcome. This only has an effect if the Assessment Mark Book is being utilised and determines what results from that are carried to the reporting screens. If the Assessment Mark Book is not being used, or Learning Outcomes are not displayed on reports, then this setting can be ignored. Note that the LO results are only calculated as they change. If you adjust this setting towards the end of the reporting period, there is a good chance that the symbols or percentages will not reflect properly. In this case, you can force a [recalculation of the results](mark-book-administration.md#mark-book-results-recalculation).
-   One can **Limit Symbols to Qualification Levels Only**. This can reduce the errors inherent in data capturing. In some circumstances, it can be too limiting, depending on what your reporting template requires. It is generally save to set this to “Yes”.
-   In most normal circumstances, ADAM calculates a result for each of the **LOs based on** the markbook using the term result. However, an end of year result might elect to have the results calculated based on the promotion result instead.
-   The **Non-academic Behavioural Indicators** fields allow schools to collect indicators about items, but specifically for subjects that are not classified as academic. This follows the same structure as the Academic Behavioural Indicators that were discussed in [Reporting Screen Options](#reporting-screen-options).
-   ADAM can set an overriding option to **Show this markbook on the portal**. In cases where schools might want to adopt the portal at a future date, but hide existing markbooks, this option should be turned on. Note that it is grade-specific.
-   Some schools choose to show the unpublished term mark on the portal. Many schools opt not to do this so that teachers can adjust weightings later on in the term without raising questions as to why marks have changed. Your school’s academic policy will determine whether this should be turned on or not. The setting is **Show averages on the parent portal when**: **Unpublished** shows the average before the report is published, **Published** only afterwards, and **Never** not at all. **Unpublished** also puts the unpublished term on the [progress graphs that parents and pupils see](progress-graphs.md#showing-an-unpublished-term).
-   In some cases, schools may not wish to publish a mark for a pupil unless they have written an examination. In this instance, ADAM requires that every assessment category has a mark and the final term mark is calculated as absent unless marks from all categories are present.

#### Pupil Reflections

Below **Enable Pupil Goals**, the **Pupil Reflections** heading decides which [pupil reflections](pupil-reflections.md#pupil-reflections) the pupils in this grade write in this reporting period:

-   **Overall reflections** has a tick box for each reflection type. Each ticked type is asked for once per report.
-   **Subject reflections** has a tick box for each subject in the grade. The pupil writes one reflection for each ticked subject that they take. **Tick every academic subject** ticks all the academic subjects at once.

Leave both empty if the grade writes no reflections in this reporting period. The full setup, including the time frames, is described in [Setting Up a Reporting Period for Reflections](pupil-reflections.md#setting-up-a-reporting-period-for-reflections).

## Reporting Period Time Frames

https://www.youtube.com/watch?v=-pTw7K_SBUI

Each time, after you add or edit a reporting period’s information, or click on the **Edit reporting period time frames** from the main menu (**Reporting → Reporting Administration → Edit reporting period time frames**), you can edit the deadlines associated with each reporting period.

![The Manage the reporting time frames page for a term, with the Reporting Period Dates, Entry Time Frames, Editing Time Frames and Other Time Frames sections, windows set for Pupil Reflections (for pupils) and Reflection Editing, and start times in green and end times in red](assets/screenshots/reporting-period-administration/reporting-period-administration-09.png)

> [!WARNING]
> The deadlines listed under **Editing Time Frames** apply only to staff who hold the matching *editing* permission. Each editing action has its own permission, named under that action in [Reporting Period Actions](#reporting-period-actions) below. The permissions are granted by [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group).

If none of the editing actions has a time frame for this reporting period, ADAM hides the **Editing Time Frames** section, so that schools that do not use editing teams do not see a block of empty lines. A **Show the editing time frames** tick box appears below the table instead. Tick it to show the editing actions.

![The bottom of the time frames table with the Editing Time Frames section hidden, and the Show the editing time frames tick box below the table](assets/screenshots/reporting-period-administration/reporting-period-administration-19.png)

While any editing action has a time frame for the reporting period, the section is always shown and the tick box does not appear. If you clear the last editing time frame, the section is hidden again.

Each line represents a reporting action, which are discussed in [Reporting Period Actions](#reporting-period-actions), and on each line can be multiple windows, each with a start and end time. The start times are listed in green below the dates on which they take effect, and the end times are shown in red.

As you make changes to the time frames below, be aware that the changes you make take effect immediately.

### Adding Time Frames

To add a window to any particular line, click on the **add** option that appears on that line. A pop-up window will appear. Choose the appropriate dates and times that the window should be active for and click on the **Add time frame** button that appears at the bottom of the window.

To add a window to one of the editing actions when the **Editing Time Frames** section is hidden, first tick **Show the editing time frames** below the table. Once the time frame is added, the section stays shown.

![The Add a new Behavioural Indicator Entry time frame pop-up window, showing the Action, From and Until dates and times and the Add time frame button](assets/screenshots/reporting-period-administration/reporting-period-administration-11.png)

To return to the list of time frames without adding a new time frame, either click on the “X” at the top right, click on the dark area around the window, or press the **Esc** key on your keyboard.

### Clearing Time Frames

Removing the time frames set for any particular reporting action can be done by clicking on the **clear** option on that line.

![An older time frames table with an arrow pointing to the clear option on the Report Comment Editing line, which has a window set](assets/screenshots/reporting-period-administration/reporting-period-administration-12.png)

![The same time frames table after clearing, with the Report Comment Editing line now empty and circled](assets/screenshots/reporting-period-administration/reporting-period-administration-13.png)

### Multiple Time Frames

It is possible to have multiple windows per reporting action. For example, say that we wanted to have mark book entry closed for a few days before a mid-term academic assembly, but the re-opened afterwards. This temporary closure will ensure that results are not modified while rankings are taking place:

First, we clear the line, and then add the two windows. The final result could look like this:

![A time frames table where Markbook Entry has two windows, closing at 12:00 on Sun 02/09 and opening again at 00:00 on Mon 10/09, marked with arrows](assets/screenshots/reporting-period-administration/reporting-period-administration-14.png)

### Adding an Overlapping Time Frame

If you add a time frame that overlaps with an existing window, ADAM will merge them. Consider that we want the report comment entry to begin earlier, on 1 July. Look what happens when we add a time frame from 1 July to 1 August:

![The Add a new Report Comment Entry time frame pop-up window, with arrows pointing to From set to 2018-07-01 and Until set to 2018-08-01](assets/screenshots/reporting-period-administration/reporting-period-administration-15.png)

Because the time frame already starts on 17 July, ADAM detects the overlap and merges the two windows. The time frame will now span from 1 July until 7 December - the original ending date:

![The time frames table after the overlapping time frame is added, with Report Comment Entry now running from 00:00 on Sun 01/07 to 12:00 on Fri 07/12, marked with arrows](assets/screenshots/reporting-period-administration/reporting-period-administration-16.png)

### Reporting Period Actions

There are a number of different deadlines that can be set. Note that apart from Markbook Embargo, all other actions have both an “Entry” and an “Editing” option. Broadly speaking, the Entry option is required for normal teachers to perform their reporting functions, while the Editing is rather for teachers who may be required to Edit comments after the teachers have finished capturing their results. Not all schools use editing teams and thus not all schools will make use of the Editing options in this list.

Each of the four report editing actions has its own permission, on the **Reporting Admin** tab under the **Reports** heading. While an editing window is open, staff who hold its permission can edit that part of the report for any class, not only the classes they teach. At other times the permission does nothing. While only the entry window is open, these staff can enter reports only for the classes that they may normally enter.

A head of subject who holds **Edit report marks for headed subjects** can use all four report editing windows, not only Report Mark Editing, but only for the classes in the subjects that they head. This permission does nothing on its own: the staff member must also be assigned as a [head of the subject](subjects.md#heads-of-subject) concerned.

#### Markbook Entry

This determines when teachers have access to add marks to the mark book. This is typically closed off before the reports are published in order to allow time for checking of those marks and reports.

#### Markbook Editing

This window re-opens the mark book after **Markbook Entry** has closed, but only for those staff who specifically have the permission to edit mark book results. It is meant for the two-stage close-off that many schools use: all teaching staff lose mark entry on the entry deadline, and then heads of department keep working for a further few days to settle any final adjustments.

As with Report Mark Editing, this window should only start once the Markbook Entry window has closed. While it is open, term and year-to-date calculations may also be adjusted, so those figures stay in step with any marks that are changed.

Two permissions decide who may use the window. Both appear on the **Assessments** tab, under the **Class Assessments** heading, when [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group):

-   **Edit assessment results during the mark book editing window** — allows the staff member to edit results for any class.
-   **Edit assessment results for headed subjects during the mark book editing window** — allows the staff member to edit results only for classes in the subjects that they head. This permission does nothing on its own: the staff member must also be assigned as a [head of the subject](subjects.md#heads-of-subject) concerned.

> [!NOTE]
> If you do not set a Markbook Editing time frame, nothing changes for your school. The mark book simply closes at the Markbook Entry deadline, exactly as before. Neither of the two permissions above is granted by any of the permission groups that ship with ADAM, so the window has to be opened deliberately.

#### Markbook Embargo

This deadline is a feature that allows the administrator to block access to any marks that are entered while the embargo was enforced. Typically this is used in examination periods in order to prevent pupil stress.

> [!WARNING]
> Note that the embargo only affects assessments that are dated between the start and end of the embargo. Setting an embargo from “today” will not hide the results from an assessment dated “yesterday”. Either the embargo’s window must be widened, or the assessment edited to move into the embargo window.

If a new assessment is added while an embargo is in force, ADAM will automatically set the results release time of the assessment to match that of the embargo. While this can be changed, the effect of the embargo cannot be overridden.

The time of day set with the embargo is generally ignored except in the results release time mentioned above.

#### Report Comment Entry

This deadline determines when teachers are able to enter their report comments. Normally this will start about a month before the publishing dates and close about a week before the reports are published to give editors and checkers time to read through the comments.

#### Report Mark Entry

Unlike the mark book entry, report mark entry is used when the mark book is not being used. This allows for direct manipulation of the report mark on the report entry screen itself. If the mark book is being used, this allows the mark book’s result to be overridden. In some cases, this is desirable and allows for some marks to be condoned or adjusted without making adjustments to individual assessments in the mark book. If the mark book is being used, there is generally no reason to allow report mark entry.

#### Report Level Entry

In a similar vein to the Report Mark Entry, this permission is required when Learning Outcomes and Assessment Standards must be entered directly on the reporting screen.

#### Behavioural Indicator Entry

As with the other deadlines discussed in [Reporting Period Actions](#reporting-period-actions), this provides times when behavioural indicators can be edited. In some schools, it is required that these are done before report comments start, for example.

#### Report Comment Editing

This window re-opens report comments after **Report Comment Entry** has closed, but only for staff who hold the **Edit report comments** permission. It allows report checkers and editors to continue with their editing work while report entry is closed off for most other teachers. While the window is open, they can edit the report comments of any class, including comments changed through **Modify multiple report comments**.

Learning outcome comments are not covered by this window. They follow [Report Level Editing](#report-level-editing).

#### Report Mark Editing

If report mark entry is enabled, this window allows staff who hold the **Edit report marks** permission to edit report marks for any class after **Report Mark Entry** has closed. It covers the term and year-to-date marks and symbols, and resetting their automatic calculation. When schools use the mark book, this is often the best permission to give to an Academic Head who would have the ability to decide on condonations. It is worth noting that this should only start once the mark book entry has closed since if any marks in the mark book are adjusted after the editing has taken place, those edits could be overwritten.

#### Report Level Editing

Where schools use Learning Outcome symbols, this window allows staff who hold the **Edit report levels** permission to edit them for any class after **Report Level Entry** has closed. It covers learning outcome levels and marks, learning outcome comments and assessment standards.

#### Behavioural Indicator Editing

Similarly, this window allows staff who hold the **Edit behavioural indicators** permission to edit behavioural indicators for any class after **Behavioural Indicator Entry** has closed.

#### Capture Goals (for pupils)

If set, this setting determines when pupils are able to set and make changes to their goals. See elsewhere in the manual for more information on [Goal Setting](goal-setting.md#goal-setting).

#### Pupil Reflections (for pupils)

This window determines when pupils can write and change their reflections. It applies to every reflection type in the reporting period. See [Pupil Reflections](pupil-reflections.md#opening-the-time-frames).

#### Reflection Editing

This window allows the staff who read a reflection to correct or clear it. It needs no editing permission: the staff who may use it are the [readers of each reflection](pupil-reflections.md#who-reads-a-reflection). It applies to every reflection type in the reporting period.

### Entering Reports Outside the Time Frames

Two permissions allow a staff member to enter reports when no time frame is open. Both are on the **Reporting Admin** tab, under the **Reports** heading, when [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group):

-   **Ignore reporting timeframes** — allows the staff member to enter report comments, marks, levels and behavioural indicators in the current reporting period, even when none of its time frames is open. The current reporting period is the one whose start and end dates include today.
-   **Edit any comments from any period** — does the same for every reporting period, open or closed, including past ones. Its description in ADAM says that it is typically reserved for administrators.

Neither permission changes which classes the staff member may work on. They still need to teach the class or be its teaching assistant and hold **Enter Own Report Comments**, hold **Enter Others’ Report Comments**, or head the subject and hold **Enter report comments for headed subjects**. These two permissions only lift the time restriction.
