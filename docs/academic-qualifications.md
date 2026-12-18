---
description: How to set up Academic Qualifications in ADAM, link them to levels and grades, and assign custom qualifications to pupils, subjects or learning outcomes.
---

# Academic Qualifications

ADAM uses the idea of an Academic Qualification to determine the [levels and symbol set](level-descriptors.md#level-descriptors) that should be used and how the promotion results are calculated.

Schools typically assign qualifications to different grade years. For example, Grade 8 and 9 would belong to the GETC qualification whereas Grades 10 through 12 would belong to the National Senior Certificate qualification. The symbol sets for these two qualifications are the same, but their promotion criteria are different.

Schools that run parallel qualification streams (such as NSC and IB, or Cambridge), will need qualifications set up for each but in this instance will need to assign the qualifications to pupils specifically since the same grade offers multiple qualifications.

https://www.youtube.com/watch?v=V-cRlKX_WXA

## Adding and Editing Academic Qualifications

To add or edit a new academic qualification, please navigate to **Administration → Academic Administration → Edit the qualifications**.

ADAM will show a list of qualifications and next to each the option to **edit** the qualification, to **disable** it or to adjust its **levels**. Please see the separate section on editing a qualification’s [Level Descriptors](level-descriptors.md#level-descriptors).

A new qualification can be added by clicking on the option at the top of the screen. Any of the qualifications can be edited or disabled. Disabled qualifications are listed in the second table at the bottom of the screen. They will show the option to “enable” them.

![The Manage Qualifications page, showing the Add new Qualification link, a table of qualifications with edit, disable and levels actions, and an empty Disabled Qualifications table](assets/screenshots/academic-qualifications/academic-qualifications-01.png)

Clicking on **edit** next to one of the qualifications will show two very simple options:

![The Edit Qualification form on the Manage Qualifications page, showing the Qualification Name and Result Description fields and the Save this Qualification button](assets/screenshots/academic-qualifications/academic-qualifications-02.png)

The **Qualification Name** is a descriptor for internal reference and is very seldom used for publication. The **Result Description** is used to describe the summary pupil result. In most cases the word “Average” is required, but in some instances, one might prefer a word such as “Aggregate”. This word has very little meaning to ADAM and is intended to provide context to your users.

Once these details are confirmed, click on **Save this Qualification**.

## Changing the Levels associated with a Qualification

When managing the Academic Qualifications (**Administration → Academic Administration → Edit the qualifications**), an option appears to edit the associated level indicators. Click on **levels** next to the appropriate qualification to edit the levels.

For more information on editing the levels, please refer to the section on editing [Level Descriptors](level-descriptors.md#editing-level-descriptors). Note that this section describes an alternative way of getting to the Level Descriptors, but ultimately result in the same process.

## Setting the Qualification for Use

The qualifications are typically set as part of the Reporting Period Settings. Each grade has the option to have a single qualification set for it. More information can be found in the section on [Grade Specific Settings](reporting-period-administration.md#editing-a-reporting-period) within Reporting Period Administration.

### Working with Multiple Qualifications in a Single Grade

ADAM uses a hierarchical structure when determining which qualification should be used. If a pupil has had a specific qualification assigned to them in their pupil information, then this qualification takes priority and will override any other qualification that has been assigned to them.

If a pupil has not - which is typically the case and which should be considered the ideal case in schools where a dual qualification is not offered - then ADAM will use the qualification that has been set as part of the  [Grade Specific Settings](reporting-period-administration.md#editing-a-reporting-period) within Reporting Period Administration.

A pupil who has been assigned a qualification other than the one set for their grade is checked only against [promotion requirements](promotion-requirements.md#adding-or-editing-a-promotion-decision) that name that qualification. Promotion requirements with no qualifications selected apply only to pupils on the qualification set for their grade.

### Changing an Individual Pupil’s Qualification

When [editing a pupil’s information](pupil-information.md#editing-a-pupil), one of the options in that page will be “Registered Qualification”. Here, ADAM will allow you to choose either “Default” or one of the enabled qualifications.

## Using Customised Symbol Sets for a Specific Subject or Learning Outcome

In some instances, particularly at a Foundation Phase level, it is desirable to assess different subjects or different learning outcomes in different ways. These different assessment methods often mean different Level Descriptors are required.

To begin, set up a [new Academic Qualification](#adding-and-editing-academic-qualifications) with a descriptive name to explain what the qualification is to be used for. The precise name of the qualification is unimportant, but make sure to be clear what its purpose is.

Once done, add the appropriate [level descriptors](level-descriptors.md#level-descriptors) for the qualification.

Finally, navigate to **Administration → Academic Administration** and choose the option that matches what the qualification is for:

-   **Assign specific qualifications to subjects**
-   **Assign specific qualifications to learning outcomes**

The same options are on the **Subjects** tab, under **Subject Administration** and **LO and AS Administration**.

On the page that opens, click **Add new Subject Qualification** or **Add new Learning Outcome Qualification** at the top. This is the subject page:

![The Manage Subject Qualifications page, showing the Add new Subject Qualification button and a table of subjects with their grade, qualification and edit and delete actions](assets/screenshots/academic-qualifications/academic-qualifications-03.png)

When adding a subject, choose the appropriate subject, grade and qualification and then click on **Save this Subject Qualification**:

![The Add Subject Qualification form, showing the Subject, Grade and Qualification fields and the Save this Subject Qualification button](assets/screenshots/academic-qualifications/academic-qualifications-04.png)

When adding a qualification to a Learning Outcome, choose the appropriate Learning Outcome from the list. Each learning outcome is listed under a subject / grade heading, since each one is specific to a grade. To find an outcome quickly, click the list and type the start of a word from its name, its subject or its grade. The list then shows only the outcomes that match. Choose the **Qualification**, then click on **Save this Learning Outcome Qualification** to save.

![The Add Learning Outcome Qualification form, with the Learning Outcome list open, the word scissors typed in its search box and matching outcomes grouped under subject and grade headings](assets/screenshots/academic-qualifications/academic-qualifications-05.png)
