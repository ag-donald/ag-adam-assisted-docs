---
description: How ADAM calculates term and year-to-date aggregates, the built-in calculation methods, and how to build a custom aggregate calculation from blocks.
---

# Aggregate Calculations

Aggregates are the overall average across subjects for either a single reporting period or multiple reporting periods in the case of a year-to-date aggregate.

## Calculating Year-to-Date Aggregates

ADAM uses the year-to-date results for each subject and then uses your chosen aggregate calculation to calculate a year-to-date aggregate.

This means that ADAM does *not* calculate the year-to-date aggregate in the same way that ADAM calculates the year-to-date results for each subject. The year-to-date calculation looks “across” the year, whereas an aggregate calculation looks “down” the subjects. The promotion aggregate makes use of an aggregate calculation that looks “down” the subjects’ year-to-date results.

### Example Calculation

![A table of one pupil's eight subject results for Terms 1 to 4, weighted 10, 30, 10 and 50, and the Year Mark, with the lowest result in each column unshaded and aggregates of 72.29, 76.14, 76.57, 78.00 and 76.23](assets/screenshots/aggregate-calculations/aggregate-calculations-01.png)

In the example above, the pupil takes 8 subjects, and only the top 3 electives are considered. In each column, you can see that the lowest result in each term is omitted - these omitted results have not been shaded.

In Term 1 and Term 2, Physical Science is omitted. In Term 3 Life Sciences is omitted and in Term 4, Geography is omitted from the aggregate results.

The final year aggregate is based on the year marks of each subject. Thus, the result of **76.23** is calculated by **omitting Physical Sciences** which is the lowest year mark.

### Possible discrepancies in calculation methods

Normally, the final year aggregate will match the result if you were to weight the aggregates for each term (in the [Example Calculation](#example-calculation) 72.29, 76.14, 76.57 and 78.00). However, because the final year aggregate does not include Physical Science when Term 3 and Term 4 results do, and the final year aggregate includes Life Sciences when Term 3’s aggregate does not, and the final year aggregate includes Geography when Term 4’s aggregate does not, the weighted averages are not equivalent.

The weighted average of the Terms in the [Example Calculation](#example-calculation) (10% of 72.29 + 30% of 76.14 + 10% of 76.57 + 50% of 78.00) yield a result of 76.73, which is different to the calculated final year aggregate.

### Why this method?

This method is important to keep consistency and fairness, particularly in instances where a pupil has dropped a subject. Using the YTD results ensures that only the final subject choice is considered. If ADAM were to use the aggregates from each term, the final aggregate would be negatively impacted by a subject that is no longer offered by the pupil.

## Calculation Methods

### Weighted Average

In each [subject’s settings](subjects.md#editing-a-subject), a weighting is specified. This weighting determines the importance of that subject in the aggregate total. Some schools may choose to weight Life Orientation as 0.5 of a subject. If ADAM uses the “weighted average” method within the reporting period settings, these weightings are used.

ADAM calculates the weighted average using the subject’s weighting as a proportion of the total weights across all subjects offered by a pupil.

### Top 7 Subjects

ADAM will only consider the top 7 subjects in an aggregate calculation and, using those top 7 results, will calculate a weighted average as discussed in [Weighted Average](#weighted-average).

### Top 7 Subjects (including compulsory)

If a pupil offers any subjects that are marked as “compulsory” subjects, within the [subject settings](subjects.md#editing-a-subject), that subject will be used as part of the calculation. Once ADAM has considered all the compulsory subjects offered by a pupil, the remaining subjects are ranked and used to fill the remaining spots to reach 7 subjects in total. A weighted average, as discussed in [Weighted Average](#weighted-average), is then calculated.

### Top 7 Subjects (including compulsory, Maths/Lit combo

This operates similarly to the [Top 7 Subjects (including compulsory)](#top-7-subjects-including-compulsory) calculation, except it takes into account the directive from the IEB on how Maths is accounted for when a pupil offers both Mathematics and Mathematical Literacy.

If Mathematics is above 50%, its result is used in the calculation. If it is below 50% and the pupil does Mathematical Literacy, then the Mathematical Literacy result is used instead. If the pupil does not offer Mathematical Literacy, then the Mathematics result, no matter how low, is used.

### Custom Aggregate Calculation

ADAM can use a custom aggregate calculation where schools have more complex requirements. You build it from blocks, as described in [Custom Aggregate Calculations](#custom-aggregate-calculations).

## Custom Aggregate Calculations

When [editing a reporting period’s settings](reporting-period-administration.md#editing-a-reporting-period), you can choose one of the pre-defined aggregate calculations designed for the South African context. Some schools need a calculation that takes their own circumstances into account. For these, choose **Other** in the grade’s **Aggregate Calculation** field, under **Calculation Information**. An editor appears below the field, and you build the grade’s calculation in it from blocks.

A calculation is one block at the top, usually a **Weighted average of** the subjects and groups that make up the aggregate. Groups can hold other groups. For example, “the average of Mathematics, English and the best two of the sciences” is a **Weighted average of** two **Subject** blocks and a **Best 2 of** group that holds the sciences.

![The custom aggregate editor with Aggregate Calculation set to Other: a Weighted average of subject blocks, a Preferred subject block for Mathematics or Mathematical Literacy and a Best 3 of Electives group, each with its mark, an Aggregate of 78.96 and a warning that a subject is not in the grade's aggregate subjects](assets/screenshots/aggregate-calculations/aggregate-calculations-02.png)

Each grade on the page has its own calculation. The editor is part of the reporting period’s settings, so only staff with the **Manage Reporting Periods** permission see it. Parents and pupils see only the aggregates it gives.

### The Blocks

There are three kinds of group and two kinds of subject block.

-   **Weighted average of** averages the blocks inside it. Each block counts in proportion to its **Weight**.
-   **Best _n_ of** takes the _n_ blocks inside it with the highest marks, and averages them by weight.
-   **First _n_ of** takes the first _n_ blocks inside it that give the pupil a mark, in the order shown.
-   **Subject** gives one subject’s mark.
-   **Preferred subject** gives a subject’s mark if the mark is at least the minimum mark you set (**if its mark is at least**). Otherwise it gives the mark of the subject in **otherwise**, if the pupil takes that subject. If the pupil does not, it gives the preferred subject’s mark, however low. ADAM rounds both marks to whole percentages before it compares them.

> [!TIP]
> A **Preferred subject** block suits the Mathematics and Mathematical Literacy combination: count Mathematics if it is 50% or more, otherwise count Mathematical Literacy.

Every block except the top one has a **Weight**. The weight sets how much the block counts against the other blocks in the same group. A weight of 0 adds nothing to the aggregate, but the block still takes one of the places in a **Best _n_ of** or **First _n_ of** group when it has a mark.

Every group also has an optional **Name**. The name labels the group in the pupil’s [aggregate audit](result-and-aggregate-audit.md#aggregate-audit). A group without a name is shown there as “Group” and a number.

A block gives no mark when the pupil takes none of its subjects. A group gives no mark when none of its blocks has a mark, or when every block it counts has a weight of 0. A group with no mark is left out of the group around it, in the same way as a subject the pupil does not take.

If the pupil has fewer marks than a **Best _n_ of** or **First _n_ of** group asks for, the group averages the marks there are, and still counts at its full weight.

A custom calculation does not use the subjects’ **Aggregate Weighting** or **Considered Compulsory for Aggregate Calculation** settings. The blocks and their weights decide which marks count and how much. A subject’s **Subject Included in Aggregate Calculation** setting decides only whether the editor offers the subject in its list.

### Building a Calculation

The buttons above the calculation add blocks: **+ Weighted average**, **+ Best of**, **+ First of**, **+ Subject** and **+ Preferred subject**. A calculation with no blocks shows “Add a block to start”, and the first block you add becomes the top block.

![The custom aggregate editor with the Best 2 of Electives group selected, the line New blocks go into Best 2 of Electives under the block buttons, and a new Subject block showing the error Choose a subject](assets/screenshots/aggregate-calculations/aggregate-calculations-03.png)

New blocks go into the top group. To add blocks to another group, click the group’s title bar to select it. The line below the buttons says where new blocks go, for example “New blocks go into Best 2 of "Electives".” Click the title bar again to go back to the top group. If the top block is a subject and you add another block, ADAM puts both inside a new **Weighted average of** group.

Each block has these buttons on the right:

-   **Move up** (↑) and **Move down** (↓) move the block within its group.
-   **Remove** (✕) removes the block. Removing a group removes the blocks inside it too.

With a mouse, you can also drag a block by its grip (⠿), on its left, into another place or another group. Every change can be made from the keyboard with the buttons.

**Undo** and **Redo** undo and redo your changes since you opened the page.

Fill in each block’s fields:

-   In a **Subject** or **Preferred subject** block, choose the subject. The list holds the grade’s aggregate subjects for this reporting period: academic subjects with **Subject Included in Aggregate Calculation** set to “Yes” that pupils in the grade take on the period’s end date. A subject outside this list stays chosen if the calculation already uses it, and is shown with “(not in this grade’s aggregate subjects)” after its name.
-   In a **Best _n_ of** or **First _n_ of** group, type the number of blocks it takes.
-   Type the **Weight**, and a group’s **Name** if you want one.

If the list of subjects is empty, the editor shows “No subjects found for this grade. Is this reporting period for the current academic year?” above the blocks. This happens for a reporting period set up for next year before the classes have rolled over, because no pupils are in the grade’s classes on the period’s end date yet.

### Trying a Calculation

Click **Try it**, below the calculation, to see what the calculation gives before you save it. Nothing is saved.

![The Try it panel of the custom aggregate editor, with marks typed in beside the subjects, each block showing its mark, a struck-through lowest mark in the Best 2 of Electives group, a subject marked not taken and Aggregate: 72](assets/screenshots/aggregate-calculations/aggregate-calculations-04.png)

-   To use a pupil’s marks, type the pupil’s name in **Pupil** and choose the pupil. In **Marks from**, choose **Term** for the pupil’s marks for this reporting period, or **Year to date** for the year-to-date marks. You can choose only a pupil in the grade who has a report for this reporting period and whose academic records you may see.
-   To use marks of your own, leave **Pupil** empty and type marks from 0 to 100 beside the subjects under “Or type marks, when no pupil is chosen”.

ADAM shows the aggregate below the calculation, for example “Aggregate: 67.25”, and shows each block’s mark on the right of the block. A subject the pupil does not take shows “not taken”, and a group that gives no mark shows “no mark”. A mark that its group did not count, such as the lowest mark in a **Best _n_ of** group, is struck through. Hover over it to see “Not counted”. The marks update as you change the calculation.

### Errors and Warnings

ADAM checks the calculation as you build it. A problem is shown on the block that has it, and listed below the calculation with the block’s name.

![The custom aggregate editor with errors and warnings on the blocks, listed under This calculation cannot be saved until these are put right and Check that these are what you meant](assets/screenshots/aggregate-calculations/aggregate-calculations-05.png)

Errors are listed under “This calculation cannot be saved until these are put right:”. They are:

-   “This group is empty. Add a block to it or remove it.”
-   “Choose how many blocks this group counts: 1 or more.”, for a **Best 0 of** or **First 0 of** group.
-   “Choose a subject.” and “Choose the subject to use otherwise.”, for a subject block without a subject.
-   “Groups can be nested at most 8 deep.”

Warnings are listed under “Check that these are what you meant:”. They do not stop you saving:

-   A subject is not in the grade’s list of aggregate subjects for this period.
-   A subject is in more than one block, so it can count more than once.
-   A group counts as many blocks as it holds, or more, so it uses all of them.
-   A block has a weight of 0.

You cannot save the page while a grade that uses **Other** has an error in its calculation. When you click **Save reporting period**, ADAM does not save. It opens that grade’s settings and moves to the block with the error. If you click before ADAM has finished checking a change, ADAM refuses the save instead: nothing on the page is saved, and ADAM shows “Nothing was saved: the aggregate calculation for Grade 10 needs correcting.” with the grade’s name. A grade that does not use **Other** can be saved with an error in its custom calculation.

### Copying a Calculation from Another Grade

To start from another grade’s calculation, choose the grade in the list that reads **Copy from another grade…**, beside **Undo** and **Redo**, then click **Copy**. ADAM replaces this grade’s calculation with a copy of the other grade’s calculation as it stands on the page, saved or not. Choosing a grade in the list does nothing until you click **Copy**. Use **Undo** to bring back the calculation you replaced.

![The custom aggregate editor for a grade with no blocks yet, showing Add a block to start, with Grade 10 chosen in the copy list and the Copy button beside Undo and Redo](assets/screenshots/aggregate-calculations/aggregate-calculations-06.png)

The list holds every other grade on the page whose calculation has blocks, whatever that grade’s **Aggregate Calculation** choice. A copied subject that is not in this grade’s aggregate subjects is shown with a warning.

### Saving a Calculation

Click **Save reporting period** to save the calculation with the rest of the reporting period’s settings. When you change the calculation of a grade that uses **Other**, or change a grade’s **Aggregate Calculation** choice, ADAM recalculates that grade’s aggregates for the reporting period. It then shows “The aggregates have been recalculated for” the grade and the reporting period.

### A Note at the Top of the Editor

Some calculations show a note at the top of the editor that begins “ADAM changed this calculation when it moved to blocks:”. The note lists what ADAM changed in the calculation, such as a part that was never used and has been removed, or a subject block that shows “Choose a subject”. It ends with “The aggregates it gives are unchanged.” or with “It used to stop with an error, so it gave no aggregate.” If the note says that parts of the calculation must be corrected, the parts are marked as errors, and you must put them right before you can save the page with **Other** chosen.

The note goes away when you next save the reporting period’s settings.

### Example

The calculation below averages two subjects, a Mathematics and Mathematical Literacy choice, a Life Orientation mark that counts as half a subject, and the best three electives, which count as three subjects:

-   **Weighted average of**
    -   **Subject** English, **Weight** 1
    -   **Subject** Afrikaans, **Weight** 1
    -   **Preferred subject** Mathematics, **if its mark is at least** 50, **otherwise** Mathematical Literacy, **Weight** 1
    -   **Weighted average of**, **Name** “Life Orientation”, **Weight** 0.5
        -   **Subject** Physical Education, **Weight** 0.25
        -   **Subject** LO Theory, **Weight** 0.75
    -   **Best 3 of**, **Name** “Electives”, **Weight** 3
        -   **Subject** History, **Weight** 1
        -   **Subject** Geography, **Weight** 1
        -   **Subject** Life Sciences, **Weight** 1
        -   **Subject** Physical Sciences, **Weight** 1

The subjects are an illustration, not a recommended approach.
