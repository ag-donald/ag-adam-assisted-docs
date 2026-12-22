---
description: How to set up Academic Points rule sets in ADAM, report on the points pupils earn and save them to Records and Points.
---

# Academic Points

Academic Points are an extension of the [Record and Points](records-and-points-administration.md#records-and-points-administration) Module which inspects results from a reporting period in order to add records to a pupil’s Records and Points records.

## An Overview of Academic Points

Academic Points are awarded for one of six things:

1.  Subject Results (marks-based)
2.  Aggregate Results (marks-based)
3.  Subject Symbols (symbol-based)
4.  Aggregate Symbols (symbol-based)
5.  Assessment Category Results (marks-based)
6.  Assessment Category Symbols (symbol-based)

In each case, ADAM will be told to use either the Reporting Period’s Term mark or Year-to-date (YTD) mark.

ADAM will use rule sets to determine how many points should be awarded to a pupil for either their mark or their symbol.

Academic Points can be displayed on a report, or they can be saved to the Records and Points module where they might be part of a larger system involving consequences that lead to other Academic Awards, for example.

## Maintaining the Rule Sets

Navigate to **Reporting → Academic Points → Maintain Academic Points rule sets**.

Here you will be shown a list of existing rule sets, if there are any.

### Adding a New Rule Set

Click the **Add new rule set** link at the top of the page.

![The Add a New Academic Points Rule Set form, showing the Rule Set Name, Grade, Type, Calculation, Records and Points Category, Subjects and Assessment Categories fields with a Save button](assets/screenshots/academic-points/academic-points-01.png)

The **Rule Set Name** allows you to refer back to what this particular rule does. Since a rule-set can only belong to a single **Grade**, it would make sense to include the Grade name here too. Examples might be:

-   “Grade 10 Academic Points - Subjects”
-   “Grade 11 Performance Points”

The **Type** of rule is next and depends on how your points are calculated.

-   If you award points for the marks obtained in individual subjects, then you can choose “Subject Results”.
-   If you award points for the symbols obtained in individual subjects, then you can choose “Subject Symbols”. This option can be useful if your teachers don’t make use of the markbook.
-   If you award points for their overall aggregate at the end of the reporting cycle, then you can choose “Aggregate Results”.
-   If you award points for their overall aggregate symbol at the end of the reporting cycle, then you can choose “Aggregate Symbols”.
-   If you award points for the marks or symbols obtained in particular assessment categories within a subject, such as examinations, then you can choose “Assessment Category Results” or “Assessment Category Symbols”.

The **Calculation** setting tells ADAM whether it should consult their Term Mark or their Year-to-Date Mark. If you’ve chosen “Symbol” options above, ADAM will look at the symbols in the Term or YTD results accordingly.

You will need to choose a **[Records and Points category](records-and-points-administration.md#adding-a-new-records-and-points-category)** where these points will be saved if you choose to save these points to the Records and Points module. If you haven’t yet set up a Records and Points category, now might be a good time to do so.

If you have chosen one of the **Subject** or **Assessment Category** types above, then you must specify which **Subjects** ADAM must look at in order to determine the final results. If you have chosen an “Aggregate” type, then this setting is ignored.

If you have chosen one of the **Assessment Category** types, then you must also choose the **Assessment Categories**. ADAM awards points for each chosen category in each chosen subject. The other types ignore this setting.

> [!WARNING]
> Please remember, if you add new subjects in future, they will not automatically be included in this calculation.

Click on the **Save** button to save the rule set.

Here is an example of a completed rule set:

![The Add a New Academic Points Rule Set form completed for Grade 8, with Type set to Subject Results, Calculation set to Term Mark, a Records and Points category and four selected subjects](assets/screenshots/academic-points/academic-points-02.png)

### Maintaining Rules

Navigate to **Reporting → Academic Points → Maintain Academic Points rule sets**.

Here you will be shown a list of existing rule sets, if there are any.

![The Manage Academic Points Rule Sets list, showing one Grade 8 rule set with 0 in the Criteria column and edit and criteria buttons under Actions](assets/screenshots/academic-points/academic-points-03.png)

Click on the **Criteria** option next to the rule set you’d like to update. In the example above, we can see that there are no criteria yet (there is a “0” in the criteria column).

![The Manage Rule Set Criteria page for the Grade 8 rule set, with Back to the Rule Sets and Add a new criterion buttons and an empty Value, Points and Actions table](assets/screenshots/academic-points/academic-points-04.png)

We can now add new criteria to the list. Click on **Add a new criterion**.

![The Add New Criterion form, with Value set to 90 and Points set to 2, and help text explaining each field](assets/screenshots/academic-points/academic-points-05.png)

In this example, we are asking ADAM to award any result of **90% or over** with 2 points. If a person got 89%, they would not get these 2 points. Note that ADAM will always round the results to the nearest percentage (using normal mathematical rounding practices) and so a person who scored 89.6% would also get 2 points with this criterion in place.

Symbol rules are slightly different in that ADAM must check to see that the symbol matches exactly. If there is no exact matching symbol, then no points are awarded.

Points awarded can only be whole numbers. If your system depends on decimal points, then you will have to modify it - so that ADAM can work with whole numbers.

Click on **Save** to add this criterion to the list.

![The Manage Rule Set Criteria list with two criteria, 90 for 2 points and 80 for 1 point, each with edit and delete buttons](assets/screenshots/academic-points/academic-points-06.png)

With multiple criteria in the list, note that ADAM will always sort it by the number of points in descending order.

*It is not possible to use this in “reverse” where low marks get higher points (perhaps this might be part of a flagging system where the poorer your mark the more “flagging points” you get?).* 

You can **edit** and **delete** criteria using the appropriate buttons next to each option.

## Academic Points Report

Once you have at least one [rule set](#maintaining-the-rule-sets) in place, you can produce a report of the Academic Points. Note that ADAM displays these points only and does not record them in the Records and Points module. It is always advisable to ensure that your points generate correctly before committing them to the Records and Points module. More information on the problems that it can cause if you need to submit corrections are [discussed later on](#saving-academic-points-to-records-and-points).

To generate an Academic Points Report, navigate to **Reporting → Academic Points → Academic Points report**.

![The Academic Points Reports page, with a Reporting Period drop-down, a Rule Sets selector with the note to select only rule sets for the same grade, and a View Report button](assets/screenshots/academic-points/academic-points-07.png)

Choose the **reporting period** that you wish to see points from and choose one or more rule sets to determine the points to generate.

> [!NOTE]
> Note that one limitation with this report is that it can only display one grade of pupils at a time and so you must choose rule sets that apply to the same grade. If you choose rule sets from different grades, ADAM will show a warning and ask you to adjust your choices.

The report will then be displayed, indicating the number of points per subject.

## Saving Academic Points to Records and Points

Once you are happy that your marks are finalised and that your Academic Points are accurate, you can have them recorded in the Records and Points modules for each pupil.

### Setting up Records and Points

It is useful to consider a common use-case with the Records and Points when setting up your categories. Specific instructions for [setting up Records and Points](records-and-points-administration.md#adding-a-new-records-and-points-category) are discussed elsewhere in this documentation.

![The Add Records and Points Category form for an Academic Points category, with Attendance Register set to No, Points Type set to Each entry can be one or more points and Expiry settings set to No expiry](assets/screenshots/academic-points/academic-points-08.png)

Two aspects to consider here: firstly, that the **Points Type** should be “one or more points”. If you leave this set to the default option, which is “count individual entries”, then the Academic Points will not be of much use - only the number of times a pupil has been awarded points will essentially be recorded - and that defeats the purpose of this module.

The second aspect, less important, is that your **Expiry Settings** should be carefully considered. Most schools will probably use a “No expiry” scenario, but some may wish to reset their points at the start of the year, in which case choosing an option like “Expire after a number of calendar years” and setting that number of years to “1”.

The next common use-case is that these points should lead to consequences. In the example below, these are called “Academic Awards”, but this can be changed to better suit your needs.

![The Add Records and Points Category form for an Academic Awards category, with Attendance Register set to Yes, Points Type set to Count individual entries and Expiry settings set to No expiry](assets/screenshots/academic-points/academic-points-09.png)

The most important aspects with this second category are that there is an **Attendance Register** set - this is so that ADAM can help you determine which awards are new and which are old, and the **Points Type** here can be set to “count individual entries” because this category will store only the awards that result from the points and not the points themselves. The expiry settings should be customised to your needs.

Finally, in the setup, we will deal with the consequences of the “Academic Points”.

![The Edit Records and Points Consequences page for Academic Points, where totals of 25 to 150 points each generate an Academic Awards record with a note such as Bronze Merit Certificate or Academic Colours](assets/screenshots/academic-points/academic-points-10.png)

In this example, there are six levels of academic award - each received after a certain point threshold is reached (this example does not consider whether these levels are realistic or not!). Note how each level creates an “Academic Award” and that each award contains a note explaining the award that has been given.

### Saving the Academic Points into Records and Points

Navigate to **Reporting → Academic Points → Save Academic Points to Records and Points**.

![The Save Academic Points page, with a Reporting Period drop-down, the Grade 8 rule set ticked under Rule Sets and a Save button](assets/screenshots/academic-points/academic-points-11.png)

ADAM now asks you which reporting period you’d like to consider and which rule-sets you’d like ADAM to check.

> [!NOTE]
> Note that, unlike the [Academic Points Report](#academic-points-report), you can mix-and-match Grades here - ADAM will work through each rule-set and apply those points to the applicable grade.

![The Save Academic Points page with a green message reading The Records and Points have been added](assets/screenshots/academic-points/academic-points-12.png)

ADAM will confirm, with a green success message if the records and points were added.

If you attempt to add a set of Academic Points twice, ADAM will warn you first:

![The Save Academic Points warning that some Academic Points have already been recorded and that past consequences will not be removed, with an I am aware of what I'm doing button](assets/screenshots/academic-points/academic-points-13.png)

If you proceed past this warning, two things will happen:

1.  The previously added Records and Points will be deleted and replaced with new ones.
2.  The consequences that were previously generated will NOT be removed and ***duplicate consequences will be added***.

Please ensure that you are aware of the consequences of continuing before doing so.

## Next Steps

Now that you’ve added your records and points to the academic consequences, you can use the normal Records and Points module features for your next step.

Typical steps would be to check the Records and Points Registers to see if there are any new academic awards that have been generated:

![The Academic Awards register for one date, listing pupils with their class, a Bronze Merit Certificate note, the date, the teacher and an Attended tick box for each](assets/screenshots/academic-points/academic-points-14.png)

With this list, you can tick them off to mark them as having received their award or certificate and this will remove them from the list for next time so that each time you look at this list, it has only the new awards. Regardless, the date that the award was made is shown.

You can the prepare your awards ceremony.

### Pupil Records

These now behave in exactly the same way as other Records and Points that a pupil might accumulate. If, for example, you need to correct an error in a pupil’s records, it is as simple as visiting their records and points page and making the change:

![The Academic Points tab of a pupil's Records and Points page, showing a running total of 25 and one entry per term, each with delete and edit buttons](assets/screenshots/academic-points/academic-points-15.png)

![The edit form for a single Academic Points entry on a pupil's record, showing the Recording, Quantity, Effective Date, Staff Member and Notes fields and an Update Records and Points button](assets/screenshots/academic-points/academic-points-16.png)
