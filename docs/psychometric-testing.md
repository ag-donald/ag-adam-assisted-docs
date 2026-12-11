---
description: How to set up psychometric test categories and assessments in ADAM, capture and edit results by pupil or class, and attach psychologists' reports.
---

# Psychometric Testing

The results from Psychometric Testing are not academic results and so are poorly designed to fit in the mark book. The mark book provides some use for assessments within a term, but does not do well at providing a good long term analysis of the results because of the fact that the results are limited to a single term.

Psychometric Testing in ADAM allows for these results to be recorded against a pupil’s profile and analysed over time to monitor progression.

ADAM can store two forms of results: those that are based on a numerical score (often normalised scores, such as IQ scores) or based on related age (for example, a “reading age” is used to assess a child’s reading ability based on the normal reading ability of children at specific ages).

## Managing Psychometric Test Categories

The categories are useful to provide some virtual containers in which to store your assessments. You can manage these categories by navigating to **Administration → Psychometric Testing → Manage Assessment Categories**.

ADAM contains several default categories which you can either add to or even modify if you wish:

![The Manage Psychometric Assessment Categories page, with links to Manage Psychometric Assessments and Add new Psychometric Assessment Category, and a list of categories with edit, up and down actions](assets/screenshots/psychometric-testing/psychometric-testing-01.png)

The option at the top of the page allows a short-cut to [manage the psychometric assessments](#managing-psychometric-tests).

Click on the option **Add new Psychometric Assessment Category** to add a new one, or simply click on the **edit** option next to an existing one.

![The Add Psychometric Assessment Category form, showing the Category Name field, the List Order setting under Sorting and the Save this Psychometric Assessment Category button](assets/screenshots/psychometric-testing/psychometric-testing-02.png)

Very limited options are provided here: Enter a name and choose in which order this category should be displayed.

## Managing Psychometric Tests

You can manage the assessments that are configured on the system by navigating to **Administration → Psychometric Testing → Manage Assessments**.

![The Manage Psychometric Assessments page, with an Add new Psychometric Assessment link, assessments grouped by category with edit and disable actions, and an empty Disabled Psychometric Assessments table](assets/screenshots/psychometric-testing/psychometric-testing-03.png)

If an assessment results in an array of results it may be useful to set up an assessment for each metric since ADAM can only store one value per metric.

### Adding a new Psychometric Assessment

Click on the option to **Add a new Assessment**.

![The Edit Psychometric Assessment form, showing Assessment Name, Description, Category, a Type choice between Numeric or Normalised Score and Age-based Score, List Order and the Save this Psychometric Assessment button](assets/screenshots/psychometric-testing/psychometric-testing-04.png)

Type in an appropriate **name for the assessment**.

You may type in a **description** for the assessment if you wish. This is not used for any important purposes and can be used to keep your own notes regarding the assessment and its implementation.

You will then choose a **category** for this assessment to fit into. The [management of the categories](#managing-psychometric-test-categories) is covered elsewhere in this document.

The most important aspect of this page is determining whether the test will require a numeric score or an age-based score to be recorded. Numeric scores can be used to store integer values whereas age-based scores will record an age in years and months.

## Capturing Psychometric Test Results

The process for capturing assessment results can be done per individual or per class group.

### For an individual

Navigate to **Pupils → Psychometric Testing→ Record Assessment Results (by pupil)**. Enter the name of a pupil and click on the **Next** button.

![The Record Psychometric Testing Results page for a chosen pupil, with the Psychometric Assessment Category and Assessment lists and the Next button](assets/screenshots/psychometric-testing/psychometric-testing-05.png)

Choose the **Assessment Category** and then the correct **Assessment** from the list. Click on the **Next** button.

![The results form for an age-based assessment for one pupil, showing Date of Assessment, Psychometrist, Session Notes with the pupil's name, and a Result in years and months](assets/screenshots/psychometric-testing/psychometric-testing-06.png)

Enter the **date** on which the assessment was conducted as well as the name of the **Psychometrist**, if known.

The **Session Notes** will contain the name of the pupil. These notes will allow you to identify this session from a list later if you need to edit the results and so you are advised against changing them if you don’t need to.

Finally, enter the **result** at the bottom of the screen. In the screenshot above, we are capturing a result for an age-based score and hence are asked to give a result in years and months.

Click on **Save** when you’re done.

### For a class

Navigate to **Pupils → Psychometric Testing → Record Assessment Results (by class)**.

![The Record Psychometric Testing Results page for a class, with the Subject Category and Subject lists and the Next button](assets/screenshots/psychometric-testing/psychometric-testing-07.png)

Choose a subject from the list. The actual subject and class that is chosen is irrelevant. All ADAM wants is a group of pupils against which to record results. The name of the class will be used in the assessment notes. It is probably most useful to use a registration class here.

![The Record Psychometric Testing Results page, asking for a class to be chosen from the Class list, with the Next button](assets/screenshots/psychometric-testing/psychometric-testing-08.png)

On the next screen, confirm the date of the assessment and the name of the psychometrist.

![The session details screen for a class, showing Psychometric Assessment Category, Assessment, Date of Assessment, Psychometrist and Session Notes with the class name, and the Next button](assets/screenshots/psychometric-testing/psychometric-testing-09.png)

You will notice that there is no place to record results on this screen. Click on **Next** to begin recording the results.

![The class results screen for an age-based assessment, with years and months lists and a Mark as absent tick box beside each pupil](assets/screenshots/psychometric-testing/psychometric-testing-10.png)

ADAM will automatically show the pupils’ current ages in the dropdown lists. Simply adjust these to the **assessed age**.

If a pupil was **absent** for the assessment, simply check the box to record their absence. This can either be edited later, or added as a separate assessment.

### Attaching the psychologist’s report

As well as recording the result, you can attach the psychologist’s report for the session — for example the educational psychologist’s individual report for the child. A **Report** field (a **Report** column when capturing by class) appears beside each pupil on the capture screens. Click it, choose the file, and ADAM uploads it immediately — there is no separate upload button. Carry on and click **Save** to store the results as usual. Attaching a report is always optional.

When capturing for an individual pupil, the **Report** field appears beneath the result:

![The Record Assessment Result form for one pupil, showing Date of Assessment, Psychometrist, Session Notes, Result and Comment, with the Report file field outlined in red](assets/screenshots/psychometric-testing/psychometric-testing-12.png)

When capturing for a class, each pupil has a **Report** column:

![The Record Assessment Result screen for a class, with a column for the assessment result, a Mark as absent tick box and a Report column with a file field for each pupil](assets/screenshots/psychometric-testing/psychometric-testing-13.png)

Reports are filed privately in the [document repository](document-repository.md#document-repository) under an internal **Psychometric Reports** category. This category is not shown on the Family or Pupil Portal, so these reports are never visible to parents or pupils. The **Report** field is only shown to staff who have permission to add documents to that category — if you do not see it, ask your administrator to grant you access to the **Psychometric Reports** category.

If your school keeps these reports in a different document repository category, an administrator can change where they are filed: on the “**Administration**” tab, under the “**Site Administration**” heading, click “**Edit site settings**” (see [Changing Site Settings](changing-site-settings.md#changing-site-settings)) and open the **Document Repository → Psychometric Reports** section, where the **Target Category** option selects the category. Most schools will not need to change this.

### Editing Psychometric Assessment Results

Navigate to **Pupils → Psychometric Testing → Edit Assessment Results**.

![The Edit Evaluation Results page, with an Evaluation list of past sessions by date, psychometrist and class, and the Edit Results button](assets/screenshots/psychometric-testing/psychometric-testing-11.png)

Select the assessment from the list. Please note that only assessments from the last 60 days can be edited. Click on the **Edit Results** button.

Change the results as you would if you were entering the results.

The **Report** field on this screen also lets you manage an attached report. If a report is already attached, its name is shown as a link that opens the document in a new tab; you can choose a new file to replace it, or click **Remove** to detach and delete it (you will be asked to confirm). If no report is attached yet, you can add one here in the same way as on the capture screens.

![The Results section of the edit screen, with a result, Mark as absent and Comment for each pupil, and a Report field outlined in red showing an attached report link, a file field and a Remove button](assets/screenshots/psychometric-testing/psychometric-testing-14.png)

## Viewing Psychometric Test Results

### For an individual {#viewing-psychometric-test-results-for-an-individual}

In a **pupil’s Information page**, you will be able to view, under the heading **Psychometric Tests**, their results for the assessments that they have undergone.
