---
description: How ADAM's promotion requirements decide each pupil's promotion result, which requirements a new school starts with, and how to write, test, order, override and track promotion decisions.
---

# Promotion Requirements

The promotion decisions are based on ADAM’s Promotion Requirements. The set of criteria for a pupil are based on that pupil’s grade and their qualification. If they are not specifically registered for a qualification, then the default qualification as set in the [Reporting Period Settings](reporting-period-administration.md#reporting-period-administration) is used.

## Interpreting ADAM’s promotion decisions

In the pupil’s **aggregate and promotion history** page (Navigate to their **Pupil Info** page → **academic records** → **aggregate and promotion history**), ADAM will show the promotion criteria for a term as well as its reasoning for the decision.

To see how the pupil’s aggregate itself was worked out, open the [Result and Aggregate Audit](result-and-aggregate-audit.md#aggregate-audit) from the same menu. The aggregate and promotion history page no longer shows that calculation.

![A pupil's Pupil Information page, with an arrow from the academic records tab to the aggregate and promotion history link under Academic Progress](assets/screenshots/promotion-requirements/promotion-requirements-01.png)

The reasons appear in a list below the result:

![The aggregate and promotion results table, showing the Term Result and Year-to-Date Result with the Aggregate, a Promotion Decision of Fail, and a Reason list naming each rule the pupil did not meet](assets/screenshots/promotion-requirements/promotion-requirements-02.png)

Each reason names the promotion decision ADAM checked, the rule the pupil did not meet, and what ADAM found. Take this reason:

> Promoted (Grades 10 - 12) BD: Four 20cr Subjects Above 50%: 2 of 4 at 50% (Eng 72, Hist 59).

ADAM could not award “Promoted (Grades 10 - 12) BD” because the rule “Four 20cr Subjects Above 50%” needs four subjects at 50% or more, and the pupil has two. The subjects in brackets are the ones ADAM counted, by their [short names](subjects.md#editing-a-subject), with their marks.

- A reason such as “0 of 1 taken” comes from a rule with a minimum of 0%. That rule only checks that the pupil has a mark in one of its subjects, and the pupil has none.
- A rule with [more than one tier](#how-tiers-count-subjects) gives one part for each tier, separated by semicolons.

ADAM checks the promotion decisions in turn and lists every rule the pupil does not meet for each one. It awards the pupil the first promotion decision whose rules they meet. That decision is not in the list of reasons.

Where a pupil has been listed as failed, note carefully the checks that ADAM lists. This may give you a clue as to why the pupil did not pass. Specifically, make sure that the pupil belongs to the qualification you imagine they should (or “default”) in the [pupil details](pupil-information.md#editing-a-pupil) and that there are appropriate promotion requirements for that grade and qualification.

ADAM will only check against promotion criteria that match the pupil’s grade and qualification. A pupil on the qualification set for their grade in the Reporting Period Settings is checked against criteria that name that qualification and against criteria with no qualifications selected. A pupil who has been assigned a different qualification is checked only against criteria that name it: criteria with no qualifications selected do not apply to them.

## Recalculating promotion decisions

ADAM will, under normal circumstances, automatically recalculate the promotion decisions for pupils. This happens whenever a mark is added or changed for a pupil. It can take up to 5 minutes for the recalculation to take place, but is normally quicker than that.

There are times, however, when the promotion decisions are not automatically updated and you may therefore wish to force a manual recalculation of these for a grade.

Head to **Reporting → Promotion Results → Recalculate Aggregate and Promotions**.

ADAM will ask you to specify which grade and which reporting period you’d like to have the decisions updated for. You can, once you’ve chosen those details, also specify which pupils you’d like to be recalculated, or you can select the whole grade.

ADAM will then recalculate the promotion decisions according to the current promotion requirements for that grade and qualification.

A recalculation does not change a promotion decision that has been [overridden by hand](#overriding-a-promotion-decision-by-hand).

## Viewing a grade’s promotion decisions

Head to **Reporting → Promotion Results → Display Promotion Results**. Choose the **Reporting Period** and the **Grade**, and click on **Next**.

ADAM shows the **Promotion Decisions Report**: one row for each pupil in the grade, with their **Term Aggregate**, **Term Promotion**, **YtD Aggregate** and **YtD Promotion**. A decision that was set by hand has *(manual)* after it.

![The Promotion Decisions Report for a grade and term, listing pupils with Term Aggregate, Term Promotion, YtD Aggregate and YtD Promotion, one decision marked (manual), and academic record and override buttons](assets/screenshots/promotion-requirements/promotion-requirements-08.png)

The **academic record** link next to each pupil opens their aggregate and promotion history page, where ADAM lists the [reasons for its decision](#interpreting-adams-promotion-decisions).

You need the **View promotion results** and **View mark review sheet** permissions to open this report. The same report opens from the **View promotion decisions** link shown after a recalculation.

## Overriding a promotion decision by hand

ADAM’s promotion decision is worked out from the promotion requirements. If the decision for a pupil is wrong, or the school has decided on a different outcome, you can set the decision by hand.

1. Open the [Promotion Decisions Report](#viewing-a-grades-promotion-decisions) for the pupil’s grade and reporting period.
2. Click on **override** next to the pupil. This link is shown only to staff who have the **Edit promotion results** permission.
3. ADAM shows the pupil’s current reporting period decision and year-to-date decision, and whether each one was *(Automatically calculated)* or *(Manually overridden)*.
4. To override the reporting period decision, set **Automatic Calculation for Period Result** to **No** and choose the decision in **Reporting Period Promotion**.
5. To override the year-to-date decision, set **Automatic Calculation for Year-to-Date Result** to **No** and choose the decision in **Year-to-date Promotion**.
6. Click on **Save decision**.

![The Override a Promotion Decision page, showing the current decisions and the Automatic Calculation for Period Result set to No, Reporting Period Promotion, Automatic Calculation for Year-to-Date Result set to Yes, Year-to-date Promotion and the Save decision button](assets/screenshots/promotion-requirements/promotion-requirements-09.png)

The two decisions are separate. You can override one and leave ADAM to calculate the other.

The list of decisions holds the **Result** of every promotion criterion that is not disabled, whatever grades it applies to, and the result of the [final promotion decision](#the-final-promotion-decision), which is **Fail** unless your school has changed it. To offer a decision that ADAM should never award by itself, [create a promotion decision](#adding-or-editing-a-promotion-decision) with no grades selected: it appears in this list but is never checked automatically.

An overridden decision appears on the pupil’s reports and in the mark review sheets in place of ADAM’s decision. ADAM keeps it when marks change and when the grade is recalculated. On the pupil’s aggregate and promotion history page, the **Reason** shows “manual” instead of ADAM’s list of checks.

To hand the decision back to ADAM, open the override page again, set the automatic calculation back to **Yes**, and click on **Save decision**. ADAM calculates the decision again straight away.

Overriding a promotion decision does not decide whether the pupil moves up a grade at the end of the year. That is chosen separately when you [finalise promotion results](year-end-functions.md#step-2-finalising-promotion-decisions).

## Managing Promotion Decisions

The promotion requirements can be found on **Administration → Academic Administration → Edit promotion requirements**.

![The Promotions page, with the Add new promotion decision and History of changes links and the Current Promotion Criteria table, where notes appear under some descriptions and each decision has edit, history, disable, up and down buttons](assets/screenshots/promotion-requirements/promotion-requirements-03.png)

You can add a new promotion decision with **Add new promotion decision** at the top. **History of changes**, beside it, lists every change made to the promotion requirements: see [Viewing the history of the promotion requirements](#viewing-the-history-of-the-promotion-requirements).

Editing or disabling a decision can be done with the buttons next to each decision.

To change the order of the promotion decisions, use the **up** and **down** options next to each decision. ADAM checks these decisions in order and will award the pupil with the first matching decision. It is therefore important that these are listed from “most difficult to achieve” at the top of the list, to “easiest to achieve” at the bottom.

Some decisions show notes under their description. A note explains something ADAM found in the decision’s rules, such as a line it has never checked, or a reason the decision’s results may change. Read each note and check the decision’s rules.

A decision that has no rules shows “This decision has no rules saved, so ADAM never applies it automatically.”, unless **Ignore all rules and apply to every pupil** is ticked. A school set up before ADAM had [default promotion requirements](#adams-default-promotion-requirements) started with eight decisions like this, such as “Promoted (Grade 8)” and “Promoted (Grades 10 - 12) BD”. If your school still has them, [add rules](#writing-promotion-rules) to each one or disable it.

Saving the decision removes its notes. A decision that still holds an [unreadable line](#unreadable-lines) then shows “This decision has a line ADAM cannot read.” until you replace or remove the line.

### The final promotion decision

The last decision in the list applies to every pupil that no decision above it matched. It is called “Failure” and gives the result “Fail”, unless your school changes them. Its **Qualifications** column shows **All**.

![The bottom of the promotion criteria list, where the last decision, Failure, has the result Fail, All in the Qualifications column and only an edit button](assets/screenshots/promotion-requirements/promotion-requirements-20.png)

This decision always stays at the bottom of the list. It has no rules, and it cannot be moved or disabled, so it has only an **edit** link.

To change its name or its result:

1. Click on **edit** next to the last decision. ADAM opens **Edit the Final Promotion Decision**.
2. Change the **Description**. This is the name shown in the list of promotion decisions.
3. Change the **Result**. This is the text printed on reports and promotion schedules, for example “Not promoted” or “Repeat”.
4. Click on **Save the final promotion decision**.

![The Edit the Final Promotion Decision page, showing the Description set to Failure, the Result set to Fail and the Save the final promotion decision button](assets/screenshots/promotion-requirements/promotion-requirements-21.png)

Both fields must be filled in. If either is empty, ADAM shows “The final promotion decision was not saved: the description and the result must both be filled in.”

The new result is also the one offered when you [override a pupil’s promotion decision by hand](#overriding-a-promotion-decision-by-hand).

Changing the result does not change the decisions pupils already have. Pupils keep the old result until you [recalculate the promotion decisions](#recalculating-promotion-decisions) for their grades. A decision that was overridden by hand keeps the result chosen for it.

The same two values are listed in [Site Settings](changing-site-settings.md), in the **Promotion** part of the **Academics** section, as **Description of the final promotion decision** and **Result of the final promotion decision**.

## ADAM’s default promotion requirements

A school that is newly set up on ADAM starts with ADAM’s default promotion requirements for the grades it teaches. They are based on the Department of Basic Education’s national policy on promotion requirements. A school set up before ADAM had these defaults keeps the decisions it already has. ADAM does not add the defaults to a school that is in use, and an update to ADAM does not replace a school’s decisions with them.

A new school’s list starts with these decisions, in this order:

| Description | Result | Grades | Qualifications | At the start |
|---|---|---|---|---|
| Promoted (Bachelor - DBE Codes) | Promoted (BD) | Grades 10 to 12 | National Senior Certificate | Enabled |
| Promoted (Diploma - DBE Codes) | Promoted (D) | Grades 10 to 12 | National Senior Certificate | Enabled |
| Promoted (Higher Certificate - DBE Codes) | Promoted (HC) | Grades 10 to 12 | National Senior Certificate | Enabled |
| Promoted (NSC - DBE Codes) | Promoted | Grades 10 to 12 | National Senior Certificate | Enabled |
| Promoted - Language Exemption (Bachelor) | Promoted (BD) | Grades 10 to 12 | (Period settings) | Disabled |
| Promoted - Language Exemption (Diploma) | Promoted (D) | Grades 10 to 12 | (Period settings) | Disabled |
| Promoted - Language Exemption (Higher Certificate) | Promoted (HC) | Grades 10 to 12 | (Period settings) | Disabled |
| Promoted - Language Exemption (NSC) | Promoted | Grades 10 to 12 | (Period settings) | Disabled |
| Promoted (Senior Phase) | Promoted | Grades 7 to 9 | (Period settings) | Enabled |
| Promoted (Intermediate Phase) | Promoted | Grades 4 to 6 | (Period settings) | Enabled |
| Promoted (Foundation Phase) | Promoted | Grades 1 to 3 | (Period settings) | Enabled |
| Promoted (Grade R) | Promoted | Grade R | (Period settings) | Enabled |

The [final promotion decision](#the-final-promotion-decision), “Failure”, comes after them at the bottom of the list.

A school gets only the decisions for the grades it teaches, with only those grades selected. For example:

- A high school that starts at Grade 8 gets “Promoted (Senior Phase)” for Grades 8 and 9 only, and the decisions for Grades 10 to 12.
- A primary school that ends at Grade 7 gets “Promoted (Senior Phase)” for Grade 7 only, and none of the decisions for Grades 10 to 12.
- Grades before Grade R get no decision.

The rules of the decisions for Grade R to Grade 9 are set out in [The requirements for Grade R to Grade 9](#the-requirements-for-grade-r-to-grade-9). The decisions for Grades 10 to 12 are described below.

Every default decision uses DBE subject codes. A rule counts one of your school’s subjects only once that subject is linked to its DBE subject in the [subject settings](subjects.md#editing-a-subject). Link every academic subject to its DBE subject before you rely on the promotion decisions ADAM calculates. See [Internal and DBE subject codes](#internal-and-dbe-subject-codes).

The defaults are a starting point. Edit, disable or reorder any of them to suit your school, as you would a decision you added yourself.

### National Senior Certificate Promotion Criteria

The four National Senior Certificate decisions apply to pupils in Grades 10 to 12 on the **National Senior Certificate** qualification. Each one checks that the pupil offers the subjects the National Senior Certificate needs, and then the requirements of one pass: the Bachelor’s pass, the Diploma pass, the Higher Certificate pass and the NSC pass. Open one of them to see how its rules are built: they are complete examples of [promotion rules](#writing-promotion-rules).

A new school has these decisions enabled. A school set up before ADAM had default requirements has them, but disabled. To use them there, click on **enable** next to each one, move them to the right place in the order, and check that their grades and qualifications suit your school.

## Promotions for Pupils with Immigrant Status

ADAM allows for multiple different promotion criteria to be used, even within a single grade. This includes pupils who have immigrant status and are permitted to offer an additional subject in the place of a First Additional Language.

These pupils need a qualification of their own, so that ADAM checks them against their own promotion decisions and checks every other pupil against the usual ones.

### Creating a Qualification

The first step is to create a specific qualification that will be used to “house” the promotion criteria that will need to be applied to pupils with immigrant status. The details of adding and otherwise [managing qualifications is dealt with elsewhere in this documentation](academic-qualifications.md#adding-and-editing-academic-qualifications). Make sure to replicate the same symbol sets so that ADAM knows the marks that are referred to by each symbol.

### Overriding the Qualification for Individual Pupils

To save time, the qualification is normally set as part of the Reporting Period Settings. This allows you to broadly specify the promotion criteria that should be applied to the members of each grade.

However, it is possible to tell ADAM that for specific pupils, a different qualification will apply. Again, assigning a specific qualification [to an individual pupil is dealt with elsewhere](academic-qualifications.md#changing-an-individual-pupils-qualification).

### Creating the Promotion Criteria

A school that started with [ADAM’s default promotion requirements](#adams-default-promotion-requirements) already has four decisions for these pupils: “Promoted - Language Exemption (Bachelor)”, “Promoted - Language Exemption (Diploma)”, “Promoted - Language Exemption (Higher Certificate)” and “Promoted - Language Exemption (NSC)”. Each one matches the National Senior Certificate decision with the same result, but asks for four elective subjects in place of a second official language. They start disabled and with no qualification selected. To use them:

1. Click on **edit** next to each of the four decisions.
2. In **Qualifications**, select the qualification you created for these pupils, and click on **Save this promotion result**.
3. Click on **enable** next to each of the four decisions.

Select the qualification before you enable them. A decision with no qualification selected applies to every pupil on the qualification set for their grade. Enabled without the new qualification, these decisions could award a pass to a pupil who has not offered a second official language.

A school that did not start with ADAM’s default requirements adds these decisions itself. For each result these pupils can achieve, [add a promotion decision](#adding-or-editing-a-promotion-decision) that names the new qualification in **Qualifications**. Build its rules to match the decision you already have for that result, and change the language rules to take the additional subject into account.

To apply the decisions to pupils’ results, [recalculate the promotion decisions](#recalculating-promotion-decisions) for Grades 10 to 12.

## Adding or editing a promotion decision

Navigate to **Administration → Academic Administration → Edit promotion requirements**.

To add a decision, click on **Add new promotion decision** at the top of the screen. To change a decision, click on **edit** next to it.

![The Edit Promotion Requirement page, showing the Description, Result, Priority, Grades, Qualifications, Subject Codes and Rules fields, the Subjects counted as one panel, a heading card and a rule card listing Home Language subjects](assets/screenshots/promotion-requirements/promotion-requirements-05.png)

For each decision, enter the following information:

-   **Description:** this is a description of the promotion decision for your records. ADAM uses it in the reasons it gives on a pupil’s aggregate and promotion history page. It does not get used when publishing or displaying reports.
-   **Result:** this is the text that is printed on the report and in mark schedules. It will typically say something like “Promoted” or “Promoted with Bachelor Degree Pass”.
-   **Priority:** the priority of the promotion decisions is crucial. ADAM tests these promotion decisions in order and will award the first one that works for a pupil. As such, the *hardest* promotion criteria should be set first and the *easiest* ones later. Choose **Evaluate first**, or **Evaluate after** the decision this one should follow.
-   **Grades:** select one or more grades that should consider this promotion decision. The grades also decide which subjects you can choose in the rules, and which pupils you can [test the rules against](#testing-rules-against-a-pupil). A promotion decision with no grades is never checked automatically. It is offered only when staff [override a pupil’s promotion decision by hand](#overriding-a-promotion-decision-by-hand).
-   **Qualifications:** select the qualifications that this promotion decision applies to. Leave this blank to apply it to pupils on the qualification set for their grade in the [Reporting Period Settings](reporting-period-administration.md#editing-a-reporting-period). A pupil who has been [assigned a different qualification](academic-qualifications.md#changing-an-individual-pupils-qualification) in their pupil details is checked only against promotion decisions that name that qualification. The list of promotion requirements shows **(Period settings)** in the **Qualifications** column for a decision with no qualifications selected.
-   **Subject Codes:** choose whether the rules name **Department of Basic Education** subjects or ADAM’s **Internal Subjects**. See [Internal and DBE subject codes](#internal-and-dbe-subject-codes).
-   **Rules:** the requirements a pupil must meet, built in the rule editor below this row. See [Writing promotion rules](#writing-promotion-rules). Tick **Ignore all rules and apply to every pupil** instead for a decision that every pupil should get: see [Applying a decision to every pupil](#applying-a-decision-to-every-pupil).
-   **Test against a pupil:** checks one pupil’s marks against the rules on the page. See [Testing rules against a pupil](#testing-rules-against-a-pupil).

Click on **Save this promotion result**.

If you change **Subject Codes** after the rules name subjects, ADAM asks: “Subject codes mean different subjects in the other list. Clear the subjects chosen in every rule?” Click on **Yes, clear them** to remove the chosen subjects from every rule, then choose them again from the other list. **All subjects** and combined subjects stay. **No, keep them** keeps the codes, which now name different subjects.

Saving a promotion decision does not change the decisions pupils already have. To apply the new rules, [recalculate the promotion decisions](#recalculating-promotion-decisions) for the grades the decision applies to.

## Writing promotion rules

The rule editor sits below the **Rules** row. It shows the decision’s requirements as cards:

- **Headings** group the rules, for the reader’s benefit only. ADAM does not check them. Click on **+ Heading** to add one.
- **Rules** are the requirements a pupil must meet. Click on **+ Rule** to add one.

Drag a card by the handle (⋮⋮) at its top left to move it. Click on the **×** at its top right to remove it.

A pupil meets a promotion decision only when they meet every rule in it. A decision with no rules is never awarded automatically, unless **Ignore all rules and apply to every pupil** is ticked.

![A rule card for four subjects at 50% and two more at 30%, with two tiers, From set to All subjects, Life Orientation in the Except row, and a plain English summary of what the rule checks](assets/screenshots/promotion-requirements/promotion-requirements-06.png)

To build a rule:

1. Describe the rule in the box at the top of the card, for example “Home Language at 40%”. ADAM uses this description in its reasons on the pupil’s aggregate and promotion history page, and in the test results.
2. Set the first tier: “At least *1* subject at *40* % or more”. Enter the number of subjects and the minimum mark, both as whole numbers. A minimum of 0 reads “taken, any mark”: the pupil only has to have a mark in the subject.
3. To ask for further subjects at a lower mark, click on **+ Add a tier**. See [How tiers count subjects](#how-tiers-count-subjects). Click on the **×** beside a tier to remove it.
4. Next to **From**, click on **+ Choose subjects** and choose the subjects the rule counts. See [Choosing subjects](#choosing-subjects).
5. If you chose **All subjects**, an **Except** row appears. Click on **+ Leave out subjects** to choose the subjects the rule must not count.

Below the subjects, the card says in plain English what the rule checks, for example “Looks at 6 different subjects. Passes when at least 4 reach 50% and at least 6 reach 30%.” A rule with more than one tier also shows the number of tiers and subjects beside its description.

ADAM counts only the subjects in which the pupil has a mark for the reporting period. It rounds each mark to a whole percentage before it compares it with the minimum, so 49.5% counts as 50%.

### How tiers count subjects

A rule can have more than one tier. Each tier counts further subjects, so “at least 4 subjects at 50% or more, and a further 2 subjects at 30% or more” passes only when six different subjects reach 30% and four of them reach 50%.

ADAM checks the tier with the highest minimum first, whatever order you enter the tiers in.

Separate rules are checked independently. A subject that counts toward one rule can also count toward another rule in the same decision.

### Choosing subjects

Clicking on **+ Choose subjects** or **+ Leave out subjects** opens a list of subjects to choose from:

- **Shortcuts** holds **All subjects**: every subject in which the pupil has a mark. It is offered only in **From**.
- **Combined** holds the decision’s [subjects counted as one](#subjects-counted-as-one).
- **Subjects** lists each subject with its code beside its name.

![The subject list opened from + Choose subjects, filtered by a search for home, with a tick box for each matching subject and its code, and the Add all and Done buttons](assets/screenshots/promotion-requirements/promotion-requirements-10.png)

Type in the search box to find subjects by name or code. Tick a subject to add it to the rule, and untick it to take it out. While you search, the **Add all** button adds every subject that matches. Click on **Done** to close the list. To remove a subject from a rule later, click on the **×** beside its name.

Which subjects are listed depends on **Subject Codes**:

- **Internal Subjects** lists the academic subjects that pupils in the decision’s grades are taking. Choose the grades first: until then the list is empty. The list follows the grades on the page, whether they are saved or not.
- **Department of Basic Education** lists the DBE subjects.

If a subject you choose belongs to one of the decision’s subjects counted as one, the card says so, for example “Physics is counted inside Physical Sciences in this decision.” ADAM counts the combined subject in its place.

### Unreadable lines

An **Unreadable line** card, shown in red, holds text that ADAM cannot read as a rule. ADAM has never checked it, so it has no effect on the decision. The list of promotion decisions shows “This decision has a line ADAM cannot read.” under the decision’s description.

Click on **Turn into a rule** to replace the line with a rule. ADAM takes the description from the text before the line’s first colon, and shows the old text on the card until you save, so that you can copy from it. Complete the rule’s tiers and subjects. If the line was only a comment, remove it, or replace it with a heading.

### When ADAM refuses to save

ADAM does not save a decision while one of its rules is incomplete. It marks each problem on the card at fault, for example:

- a rule with no description;
- a rule with no tiers;
- a tier that asks for fewer than 1 subject;
- a minimum below 0 or above 100;
- a rule with nothing in **From**;
- a rule that names a combined subject that no longer exists.

Fix each problem and click on **Save this promotion result** again.

## Subjects counted as one

Use **Subjects counted as one** when a subject is taught as modules that are reported separately. ADAM averages the modules the pupil has marks for and counts the result as one subject wherever the decision’s rules name any of them.

The panel sits at the top of the rule editor.

![The Subjects counted as one panel, with a combined Physical Sciences subject made from two subjects, each with a weight of 1, and the + Add subject and + Combine subjects links](assets/screenshots/promotion-requirements/promotion-requirements-11.png)

1. Click on **+ Combine subjects**.
2. Type a name for the combined subject, for example “Natural Sciences”. ADAM uses this name in rules, reasons and test results.
3. Click on **+ Add subject** and tick the subjects to combine. The list holds ADAM’s internal subjects for the decision’s grades, whichever **Subject Codes** the decision uses.
4. Each subject has a weight beside it, which starts at 1. Change a weight to make one subject count more than another in the average.
5. In a rule, choose the combined subject from the **Combined** group of the subject list. A rule that names any of its subjects counts the combined subject as well.

Each combined subject is the weighted average of its subjects, rounded to a whole percentage. A subject with no mark is left out of the average. A pupil with no mark in any of its subjects has no mark for the combined subject.

A subject in a combined subject never counts on its own in that decision, even through **All subjects**.

Combined subjects belong to the decision they are made in, so different decisions can combine subjects differently. A combined subject needs at least two subjects, and every weight must be more than 0. A subject can belong to only one combined subject in a decision. ADAM does not save the decision until these are met.

In a decision that uses DBE codes, two subjects linked to the same DBE subject count only once. ADAM uses the average of the pupil’s marks in them, weighted by the **Aggregate Weighting** in each subject’s [settings](subjects.md#editing-a-subject) and rounded to a whole percentage. If all of those weightings are 0, it uses the plain average. To give a modular subject’s modules other weights in this decision, combine them here.

## Applying a decision to every pupil

Tick **Ignore all rules and apply to every pupil** in the **Rules** row for a decision that every pupil in its grades and qualifications should get, whatever their marks. Use it for a grade in which every pupil progresses, or for a last decision for pupils who met no other. To change only the name or the result that pupils who meet no decision receive, edit the [final promotion decision](#the-final-promotion-decision) instead.

ADAM checks decisions in priority order and awards the first that applies, so place a decision with **Ignore all rules and apply to every pupil** ticked after the decisions that have rules.

When the box is ticked, the rule editor hides the decision’s rules. If the decision has rules, ADAM warns that they will be lost when you save it. **Subjects counted as one** stays on the page.

## Testing rules against a pupil

The **Test against a pupil** panel checks one pupil’s marks against the rules as they stand on the page, saved or not. It saves nothing.

![The Test against a pupil panel, showing the Pupil and Reporting period choices, the Test button and a result of Not met with 3 rules failing, each rule marked with a tick or a cross and the subjects counted](assets/screenshots/promotion-requirements/promotion-requirements-12.png)

1. Choose the **Pupil**. The list holds the pupils in the decision’s saved grades, grouped by grade.
2. Choose the **Reporting period** to take the marks from.
3. Click on **Test**.

ADAM shows the decision’s description with **Met** or **Not met**, and the number of rules the pupil fails. Below it, each rule shows a tick or a cross, and the subjects ADAM counted for each tier, by their short names, with their marks, for example “At 40%+: Afr 56. 1 of 1.” A combined subject shows the marks of its subjects in brackets.

The test uses the rules, **Subject Codes**, **Description** and **Result** on the page. It checks only this decision’s rules. It does not check the decision’s qualifications, or the decisions above it in priority. To see the decision ADAM awards, look at the pupil’s [aggregate and promotion history](#interpreting-adams-promotion-decisions).

The panel shows a message in place of the choices when:

- you are adding a decision: save it with its grades first, then edit it to test it;
- the decision has no grades, or there are no pupils in its grades;
- you do not have the **View promotion results** permission, which the test needs because it shows a pupil’s marks.

The pupil list follows the saved grades. If you change **Grades**, save the decision before you test pupils from the new grades.

A test can also fail with a message:

- “Choose a pupil in this decision’s grades.” The pupil was not in one of the decision’s grades in the chosen reporting period.
- “This pupil has no report for that reporting period, so there are no marks to test.”
- “These rules cannot be tested yet”, followed by the problems that would also [stop the decision being saved](#when-adam-refuses-to-save).

## Viewing the history of the promotion requirements

ADAM records every change to the promotion requirements: a decision added, edited, enabled, disabled, moved up or down, deleted or restored. The record starts on the day your school received this feature. On that day ADAM recorded the requirements as they stood, as the starting point. It cannot show anything older. For a school set up after that day, the record starts when the school was set up, with [ADAM’s default promotion requirements](#adams-default-promotion-requirements) as the starting point.

This is a history of the requirements themselves. It does not show pupils’ promotion results.

The history needs the **Modify and edit promotions requirements** permission, the same permission as the **Edit promotion requirements** page.

Navigate to **Administration → Academic Administration → Edit promotion requirements**, then:

- click on **History of changes**, beside **Add new promotion decision**, to see every change, newest first; or
- click on **history** next to a decision, or on **History of this decision** at the top of its edit page, to see the changes to that decision alone. **Show all changes** returns to the full list.

**Back to the promotion requirements** returns to the list of decisions.

![The history of one promotion decision, with Back to the promotion requirements, Show all changes, a reporting period list and Show requirements in force at the top, and a list of changes including an expanded before and after order, and Restore this version buttons](assets/screenshots/promotion-requirements/promotion-requirements-14.png)

Each change shows when it was made, who made it, the decision’s description, and what changed:

- A changed **Description**, **Result**, **Grades** or **Subject Codes** shows the old value and the new one, for example “Result: "Promoted" → "Promoted to Grade 10"”.
- “Enabled → Disabled” or “Disabled → Enabled” shows that the decision was disabled or enabled.
- “Qualifications changed” shows that the qualifications changed.
- “Rules changed” shows that the rules changed. Click on **Rules changed** below the change to see the rules before and after it, side by side.
- “Order changed” shows that a decision moved, for example “Order changed: "Promoted (Grade 9)" moved from 10th to 9th”. Click on **Order changed** below the change to see the order of the enabled decisions before and after it.

The first entry for each decision says “History starts here.” and names **ADAM upgrade**: it is the starting point. A change made outside a staff member’s session names **Unknown (not attributed)**.

The history of one decision also shows when another decision moved it, for example “Moved from 9th to 10th, because "Promoted (Grade 8)" was moved up”.

### Restoring an earlier version of a decision

**Restore this version** appears on each earlier version of a decision: its starting point, the day it was added, and each change made to it since. It does not appear on the decision’s current version, or on a decision that has been deleted.

1. Click on **Restore this version** on the version you want back. ADAM shows the decision as it is **Now** beside the version you chose.
2. Check the two, then click on **Restore this version** to confirm it. **Cancel** returns to the history without changing anything.

![The Restore this version confirmation page, showing the decision as it is Now beside the chosen earlier version, with the Restore this version and Cancel buttons](assets/screenshots/promotion-requirements/promotion-requirements-15.png)

Restoring copies the version’s description, result, grades, qualifications, subject codes and rules. The decision keeps its place in the order, and stays enabled or disabled as it is now.

If the version’s rules name subjects that your school no longer has, the confirmation page names them. ADAM restores them with the rest of the rules, but they match no pupil.

ADAM records the restore as a new change in the history, so a restore can be undone in the same way.

Restoring a version does not change pupils’ results. To apply the restored rules, [recalculate the promotion decisions](#recalculating-promotion-decisions).

### Restoring a deleted decision

When a decision has been deleted, the promotion requirements page lists it under **Deleted Promotion Requirements**, with the date it was deleted and who deleted it. Click on **Restore** next to it to bring it back.

A restored decision comes back disabled, so that no pupil’s result changes. Click on **enable** next to it when it is needed.

### The requirements in force at the end of a reporting period

To see how the promotion requirements stood at the end of a reporting period:

1. Open the history, as described in [Viewing the history of the promotion requirements](#viewing-the-history-of-the-promotion-requirements).
2. Choose the reporting period from the list at the top.
3. Click on **Show requirements in force**.

![The history page with Term 4 chosen and the Show requirements in force button, above In force at the end of Term 4, an explanation, and the first decision with its result, grades and rules](assets/screenshots/promotion-requirements/promotion-requirements-16.png)

ADAM lists the decisions that were enabled at the end of the period’s last day, in the order ADAM checked them, each with its result, grades and rules.

ADAM recalculates a pupil’s results whenever their marks change. A pupil’s result may therefore have been calculated against an earlier or a later version of the requirements than the one shown.

For a reporting period that ended before the history started, ADAM shows “History starts on” and the date, and “ADAM cannot show the promotion requirements in force before then.”

## Internal and DBE subject codes

Internal Subject Codes are those used internally by ADAM to refer to each subject. Some schools prefer to have different versions of English, for example, for the different phases within the school. Each of these subjects would have a different Internal Subject code.

Because the Department of Basic Education need to know that the multiple versions of the different “English” subjects all refer to the same core subject (perhaps “English Home Language”?), each subject can optionally be assigned to a DBE subject in its [subject settings](subjects.md#editing-a-subject). This means that in a promotion decision that uses DBE codes, a rule that names a DBE subject counts any subject that has been linked to it. **All subjects** counts only the subjects linked to a DBE subject.

Schools that offer customised and foreign curriculums are not always able to assign these links to DBE codes because there are no equivalent subjects in the DBE. For example, IB offers English Literature as a subject but this is not specifically equivalent to “English Home Language”. These schools should use **Internal Subjects**.

## Examples of promotion rules

The following examples are based on [official guidelines](https://www.education.gov.za/Portals/0/Documents/Policies/PolicyProgPromReqNCS.pdf?ver=2015-02-03-154857-397). For Grades 10 to 12, use ADAM’s default [National Senior Certificate decisions](#national-senior-certificate-promotion-criteria).

### The requirements for Grade R to Grade 9

These are ADAM’s default decisions for Grade R to Grade 9. A school newly set up on ADAM already has them for the grades it teaches: see [ADAM’s default promotion requirements](#adams-default-promotion-requirements). A school set up earlier can add them. For each one, [add a promotion decision](#adding-or-editing-a-promotion-decision) with the description, result and grades given, set **Subject Codes** to **Department of Basic Education**, and build the rules in its table.

In these decisions:

- **The Home Language subjects** are the eleven official languages at Home Language level.
- **Two official languages** asks for one official language at 50% and a further one at 40%. The second language can be a First Additional Language or another Home Language.
- **Other subjects** uses **All subjects** in **From**, and leaves out the official languages at Home Language and First Additional Language level, Mathematics, and the Technical Occupational subjects. A Second Additional Language counts as one of the other subjects. A Technical Occupational subject never does.

> [!NOTE]
> If your school loaded the default Senior or Intermediate Phase requirements some time ago, open the **Other subjects** rule and check its **Except** row. If **TO: Plumbing** and **TO: Maintenance** are not there, click on **+ Leave out subjects**, add both, and save. ADAM does not change this for you, because the requirements decide whether a pupil passes.

#### Promoted (Senior Phase)

Result “Promoted”, for Grades 7, 8 and 9: a Home Language at 50%, a second official language at 40%, Mathematics at 40%, and five other subjects: three at 40% and two at 30%.

| Rule | Tiers | From |
|---|---|---|
| A Home Language at 50% | At least 1 subject at 50% or more | The Home Language subjects |
| Two official languages | At least 1 subject at 50% or more, and a further 1 subject at 40% or more | The Home Language and First Additional Language subjects |
| Mathematics at 40% | At least 1 subject at 40% or more | Mathematics |
| Other subjects | At least 3 subjects at 40% or more, and a further 2 subjects at 30% or more | All subjects, except the Home Language and First Additional Language subjects, Mathematics and the Technical Occupational subjects |

#### Promoted (Intermediate Phase)

Result “Promoted”, for Grades 4, 5 and 6: a Home Language at 50%, a second official language at 40%, Mathematics at 40%, and two other subjects at 40%.

| Rule | Tiers | From |
|---|---|---|
| A Home Language at 50% | At least 1 subject at 50% or more | The Home Language subjects |
| Two official languages | At least 1 subject at 50% or more, and a further 1 subject at 40% or more | The Home Language and First Additional Language subjects |
| Mathematics at 40% | At least 1 subject at 40% or more | Mathematics |
| Other subjects | At least 2 subjects at 40% or more | All subjects, except the Home Language and First Additional Language subjects, Mathematics and the Technical Occupational subjects |

#### Promoted (Foundation Phase)

Result “Promoted”, for Grades 1, 2 and 3: a Home Language at 50%, a second official language at 40% and Mathematics at 40%.

| Rule | Tiers | From |
|---|---|---|
| A Home Language at 50% | At least 1 subject at 50% or more | The Home Language subjects |
| Two official languages | At least 1 subject at 50% or more, and a further 1 subject at 40% or more | The Home Language and First Additional Language subjects |
| Mathematics at 40% | At least 1 subject at 40% or more | Mathematics |

#### Promoted (Grade R)

Result “Promoted”, for Grade R: a Home Language at 50% and Mathematics at 40%.

| Rule | Tiers | From |
|---|---|---|
| A Home Language at 50% | At least 1 subject at 50% or more | The Home Language subjects |
| Mathematics at 40% | At least 1 subject at 40% or more | Mathematics |

### Promoting every pupil without any checks

- **Description:** Promoted GENERIC
- **Result:** Promoted
- **Priority:** after the last decision in the list
- **Grades:** every grade that has no other promotion requirements
- **Rules:** tick **Ignore all rules and apply to every pupil**

## How the promotion conditions work together

For a promotion decision to be applied, a pupil must meet every rule in it. If the pupil does not, the promotion decision is not awarded to them, and ADAM begins looking at the next promotion decision to see if that can be applied. ADAM notes each rule the pupil did not meet in the [reasons for its decision](#interpreting-adams-promotion-decisions), on the pupil’s **aggregate and promotion history** page.

ADAM stops looking for a promotion decision as soon as it finds the first one that matches. For this reason, it is important that the most stringent and difficult decisions are placed first.
