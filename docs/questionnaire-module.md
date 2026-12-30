---
description: How to create questionnaires in ADAM, send them to staff or pupils, keep answers anonymous, answer a questionnaire, and read the results.
---

# Questionnaire Module

ADAM can ask staff and pupils to answer questionnaires that your school writes itself. Use one to find out how a pupil is getting on in each class, to ask pupils about their lessons, or to run an anonymous staff survey.

To get something done for one pupil, use a case instead. See [Comment, Questionnaire, Intervention or Case?](comment-questionnaire-intervention-or-case.md#comment-questionnaire-intervention-or-case)

Using a questionnaire takes these steps:

1.  [Give the permissions](#permissions-for-questionnaires) to the people who create, send, answer and read questionnaires.
2.  [Create the questionnaire](#creating-a-questionnaire), and choose who answers it and whether it is anonymous.
3.  [Add the questions](#adding-the-questions).
4.  Send it out. A questionnaire for staff about pupils is [assigned to pupils](#assigning-a-questionnaire-about-pupils). Every other type is [sent in a round](#sending-a-questionnaire-to-staff-or-pupils).
5.  [Read the results](#reading-the-results).

Pupils have their own guide, which you can send to them: [Questionnaires: A Guide for Pupils](questionnaires-a-guide-for-pupils.md#questionnaires-a-guide-for-pupils).

## The Six Types of Questionnaire

The type of a questionnaire says who answers it, and about whom:

| Type | Who answers | About whom | Can be anonymous |
| --- | --- | --- | --- |
| **Staff about pupils** | The pupil’s teachers, once for each subject that they teach the pupil | A pupil | No |
| **Pupils about staff** | Pupils | Each of their current teachers | Yes |
| **Staff about staff** | Staff | The staff you choose | Yes |
| **Pupils about pupils** | Pupils | Their classmates, or the pupils you choose | Yes |
| **Staff survey** | Staff | Nobody | Yes |
| **Pupil survey** | Pupils | Nobody | Yes |

A questionnaire for staff about pupils cannot be anonymous, because a pupil has too few teachers to hide who answered.

Questionnaires that your school created before ADAM had these types are all **Staff about pupils**, and are not anonymous.

## Permissions for Questionnaires

### Staff Permissions

The staff permissions are on the **Pupil Admin** tab, under the **Questionnaires** heading, when [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group):

| Permission | What it allows | Suggested for |
| --- | --- | --- |
| **Create a new questionnaire** | Add a questionnaire. | The person in charge of pupil affairs |
| **Edit an existing questionnaire** | Open **Manage Questionnaires**, change a questionnaire, and disable or enable it. | The person in charge of pupil affairs |
| **Edit questionnaire questions** | Add, change, move and delete questions. | The person in charge of pupil affairs |
| **Assign pupils to questionnaires for completion** | Send questionnaires to staff and pupils, and manage every round. | Grade controllers |
| **Respond to questionnaires** | Answer the questionnaires that the staff member is sent. | All staff |
| **View questionnaire summaries** | Read the results of every questionnaire. | Grade controllers |

Someone who creates questionnaires needs the first three permissions together.

> [!WARNING]
> **Assign pupils to questionnaires for completion** covers all six types, not only questionnaires about pupils. Anyone who holds it can send a questionnaire to every member of staff, and can see who has answered in every round.

### Pupil Permission

Pupils can answer only if both of these are true:

-   Pupils may log in to ADAM. See [Enabling the Portal](parent-and-pupil-portal.md#enabling-the-portal-the-final-settings).
-   Their permission group has **Answer questionnaires**. It is on the **Pupil and Family Logins** tab, under the **Questionnaires** heading, when [managing a login group’s permissions](security-administration-for-families-and-pupils.md#managing-permissions).

Tick **Answer questionnaires** for pupils only. A parent cannot answer for a pupil, so the permission does nothing for a parent’s login.

## Creating a Questionnaire

1.  Go to **Pupils → Questionnaires → Manage Questionnaires**.
2.  Click **Add new questionnaire**.
3.  Fill in the form, and click **Save this questionnaire**. ADAM then takes you to the questions.

![The Add Questionnaire form, with the Name and Description filled in, the empty Subjects box, Staff survey chosen under Who answers, about whom, and Anonymous set to Yes](assets/screenshots/questionnaire-module/questionnaire-module-01.png)

The form has these fields:

-   **Name**: the people who answer see this name.
-   **Description**: a note for the staff who manage questionnaires. It is shown in the list of questionnaires, and not to the people who answer.
-   **Subjects (only for staff about pupils)**: the teachers of these subjects are asked. For example, choose only the sports to ask about pupils’ participation in sport. A **Staff about pupils** questionnaire with no subjects asks nobody. The other types ignore this field.
-   **Who answers, about whom**: the [type](#the-six-types-of-questionnaire) of the questionnaire.
-   **Anonymous**: whether the school can see who gave each answer. See [Anonymous Questionnaires](#anonymous-questionnaires).

> [!WARNING]
> You cannot change **Who answers, about whom** or **Anonymous** once the questionnaire has a round or has been assigned, because people were told how their answers would be kept. Check both before you send it out.

### Disabling a Questionnaire

Click **disable** next to a questionnaire that you no longer use. It moves to **Disabled Questionnaires** and cannot be sent out. It also disappears at once from the lists of the people who have not answered it yet. Results that have already come in can still be read. Click **enable** to bring it back.

## Adding the Questions

ADAM opens the **Questionnaire questions** page when you save a questionnaire. To come back to it later, go to **Pupils → Questionnaires → Manage Questionnaires** and click **questions** next to the questionnaire.

Click **Add a new question**, fill in the form, and click **Save this question**.

![The Edit a question form for a Choose one option question, with four options shown as chips and a box for adding another, empty Lowest value and Highest value fields, and An answer is required set to Yes](assets/screenshots/questionnaire-module/questionnaire-module-02.png)

-   **Question type**: see [Question Types](#question-types).
-   **Question**: the wording of the question, up to 255 characters.
-   **Explanation**: smaller text below the question. For a scale, use it to say what the lowest and highest values mean.
-   **Options**: the answers to choose from. This field appears only when the type is **Choose one option** or **Choose any options**. See [Adding the Options](#adding-the-options).
-   **Lowest value** and **Highest value**: the range of a scale or number question. Both are needed.
-   **An answer is required**: a required question is marked with an asterisk (*). A response is not complete until every required question has an answer.

### Adding the Options

Type an option in **+ Add option** and press **Enter**. It becomes a chip (a small rounded box), and you can type the next one. An option may contain a comma. If you already have the options in a list, copy the list and paste it into **+ Add option**: each line becomes an option.

-   To change an option, click its text and type.
-   To remove an option, click the **×** on its chip.
-   To change the order, drag a chip by the three lines on its left.

### Question Types

| Type | What the person sees |
| --- | --- |
| **Choose one option** | A list from which they choose one of your options. |
| **Choose any options** | A tick box for each of your options. They may tick several. |
| **Comment** | A box for a written answer. |
| **Heading** | A heading that starts a new section. There is nothing to answer. |
| **Help text** | A line of instructions between the questions. There is nothing to answer. |
| **Scale** | A row of whole numbers from your lowest to your highest value, of which they choose one. A scale can have at most 11 points, such as 0 to 10. |
| **Number** | A box for a whole number between your lowest and highest values. |

Questions from before these types existed were changed as follows. Their answers were kept.

| Old type | New type |
| --- | --- |
| **Rating** | **Scale** from 1 to 5 |
| **Yes or No** | **Choose one option**, with the options “yes” and “no” |
| **Options** | **Choose one option**, with the same options |
| **Number** | **Number** from 0 to 100 |
| **Comment** | **Comment** |

None of the old questions is required until you edit it and set **An answer is required** to **Yes**.

### Using the Person’s Name in a Question

Type `^n` in a question where the name of the person it is about should appear. A pupil’s first name is used, so “How often is ^n’s homework done?” becomes “How often is Ayanda’s homework done?”. For a member of staff, the title and full name are used.

The results show the same name. When they combine answers about several people, there is no single name to show, so the question says “this person” instead. The name is always that of the person the question is about, never of the person who answered it.

Do not use `^n` in a survey, which is about nobody: the name is left out.

### Changing the Questions Later

Use the links in the **Actions** column to **edit** or **delete** a question, or to move it **up** or **down**.

![The Questionnaire questions page for one questionnaire, listing seven questions of different types with their edit, delete, up and down actions](assets/screenshots/questionnaire-module/questionnaire-module-03.png)

> [!WARNING]
> Finish the questions before you send the questionnaire out. ADAM lets you change them afterwards, but the answers that are already in were given to the old wording. If you delete a question, its answers no longer appear in the results.

## Assigning a Questionnaire About Pupils

This section is for **Staff about pupils** questionnaires. For the other types, see [Sending a Questionnaire to Staff or Pupils](#sending-a-questionnaire-to-staff-or-pupils).

You choose the pupils, and ADAM works out whom to ask: every teacher who currently teaches the pupil one of the questionnaire’s subjects. A teacher who takes a pupil for two of the subjects answers once for each subject.

### Assigning to a Class

1.  Go to **Pupils → Questionnaires → Assign a questionnaire to a class**.
2.  Choose the subject, the class, the questionnaire and the deadline, clicking **Next** or **Administer the questionnaire** after each. ADAM suggests a deadline two days ahead.
3.  Check the number of pupils and their grades, and click **Confirm and assign**.

The class only decides which pupils are chosen. All of their teachers in the questionnaire’s subjects are asked, not only the teacher of that class. So if your school has a class for each whole grade, choose that class to assign the questionnaire to the whole grade.

ADAM warns you if the pupils are in three or more different grades, in case you chose the wrong class or questionnaire.

### Assigning to One Pupil

1.  Go to **Pupils → Questionnaires → Assign a questionnaire to a pupil**.
2.  Choose the questionnaire and click **Administer the questionnaire**.
3.  Under **Add new pupils**, set the **Deadline**, find the **Pupil**, and click **Next**.

### Following Up and Changing Deadlines

The page that you reach after assigning lists every pupil the questionnaire was assigned to, under **Open** and **Expired**. To return to it, go to **Pupils → Questionnaires → Assign a questionnaire to a pupil** and choose the questionnaire.

![The Administer the Questionnaire page for one questionnaire, with a table of open requests showing the grade, pupil, who requested it, the deadline, the number of responses, and the edit deadline and remove actions](assets/screenshots/questionnaire-module/questionnaire-module-04.png)

-   **Responses** counts the teachers who have finished, out of the teachers who were asked.
-   **edit deadline** changes the deadline for that pupil. For an expired request, the link reads **extend & reopen**, and lets the teachers answer again. If the round was closed, the link reads **view closed round** instead. It opens the round’s page, where you can click **Reopen this round**. This also reopens the round for the other pupils in it whose deadlines have not passed. If the pupil’s own deadline has passed too, go back afterwards and click **extend & reopen**.
-   **remove** takes the pupil off the questionnaire. If teachers have already saved answers, ADAM warns you first, because those answers are lost for good.

> [!NOTE]
> ADAM works out the teachers at the moment that you assign. If a pupil gets a new teacher later, assign the questionnaire to the pupil again. The new teacher is asked, and the teachers who already have an open request are left as they are.

If ADAM says “No pupils were added to the questionnaire.”, check that the questionnaire has subjects, and that the pupils are registered in classes for them.

## Sending a Questionnaire to Staff or Pupils

Every type except **Staff about pupils** is sent out in a **round**. A round is one occasion on which the questionnaire is sent. It has a name and a due date, and its own results, so you can send the same questionnaire every term and compare the rounds.

### Creating a Round

1.  Go to **Pupils → Questionnaires → Send a questionnaire to staff or pupils**.
2.  Click **rounds** next to the questionnaire.
3.  Under **New round**, type a **Name**, such as “Term 4 2026”, and set the **Due date**. ADAM suggests one week ahead.
4.  Click **Create this round**.

Nobody has been asked yet. ADAM opens the round’s page, where you choose whom to ask.

![A round’s page for an anonymous staff survey, with the View the results and Close this round links, the Name and due date form, the Ask staff form set to All current staff, and Nobody has been asked yet.](assets/screenshots/questionnaire-module/questionnaire-module-05.png)

### Asking Staff

Under **Ask staff**, fill in:

-   **Who must answer**: **All current staff**, or **The staff chosen below**.
-   **Staff to answer**: the staff to ask, if you did not choose all current staff.
-   **Staff to answer about** (only for **Staff about staff**): each person who must answer is asked once about each of these people, but never about themselves.

### Asking Pupils

Under **Ask pupils**, choose pupils by class, by grade or by name. You can combine these, and a pupil who is chosen twice is asked only once.

![The Ask pupils form for a questionnaire about staff, with one class chosen, the list of grades, and the Pupils to answer and Only about these staff boxes](assets/screenshots/questionnaire-module/questionnaire-module-06.png)

What else you can choose depends on the type:

-   **Pupils about staff**: each pupil is asked about all of their current teachers, once for each teacher, however many subjects the teacher takes them for. To leave some teachers out, choose the ones you want under **Only about these staff**.
-   **Pupils about pupils**: each pupil in a chosen class is asked about every other pupil in that class. To ask about particular pupils instead, choose names under **Pupils to answer** and **Pupils to answer about**. There is no choice of grades.
-   **Pupil survey**: each pupil is asked once.

### Confirming

Click **Next**. ADAM says how many responses you are about to ask for. Nobody is asked until you click **Confirm and assign**.

![The Please confirm page for a round, saying that 30 responses will be asked for, with a warning that 2 pupils do not have the Answer questionnaires permission, and the Confirm and assign button](assets/screenshots/questionnaire-module/questionnaire-module-07.png)

Check the number. **Pupils about pupils** adds up quickly: a class of 30 pupils makes 870 responses, 29 for each pupil.

ADAM also warns you if some of the people do not have the permission to answer. You can go ahead, and give them the [permission](#permissions-for-questionnaires) afterwards.

To ask more people later, use the same form again while the round is open. People who were already asked are left as they are. A pupil who joins a class later is not asked until you do this.

### Managing a Round

To open a round again, click **rounds** next to the questionnaire, and then **open** next to the round. On the round’s page you can:

-   change its **Name** or **Due date**, and click **Save this round**. A later due date gives people more time, even if the old one has passed.
-   see under **Who has been asked** who has answered and who is outstanding.
-   click **withdraw** next to an outstanding request, if you no longer need that answer. Anything that the person has saved is deleted. A response that has been submitted cannot be withdrawn.
-   click **Close this round** to stop accepting answers before the due date, and **Reopen this round** to accept them again until the due date.

An anonymous round has stricter rules. See [When an Anonymous Round Ends](#when-an-anonymous-round-ends).

ADAM also makes rounds of its own for **Staff about pupils** questionnaires, named after the day, such as “Requested on 2026-12-26”. You can rename or close these on the same page, but you add and remove the pupils as described in [Assigning a Questionnaire About Pupils](#assigning-a-questionnaire-about-pupils).

## Reminders

Staff who have something to answer are told in two ways:

-   A message on their ADAM home page says how many questionnaires they need to complete, with a **Complete them now** link.
-   An email lists the questionnaires that they still have to complete, with the deadlines.

The person who sent the questionnaire also receives an email that names the staff who have not answered yet. For an anonymous questionnaire this gives away nothing about the answers, only who still has to answer.

You can change the wording of both emails in the [Email Message Templates](email-message-templates.md#email-message-templates), under the **Questionnaires** heading.

The emails are sent every day at 08:30, until each person has answered or the deadline has passed. To change the times, go to **Administration → Site Administration → Edit site settings**, open the **Notifications & Scheduling** tab, and change **Questionnaire reminder times** under the **Questionnaire Reminders** heading.

Pupils are not emailed. They see a message on the front page of the portal. Tell your pupils that a questionnaire is waiting for them.

## Answering a Questionnaire

This section is for staff. Pupils answer on the portal: see [Questionnaires: A Guide for Pupils](questionnaires-a-guide-for-pupils.md#questionnaires-a-guide-for-pupils).

1.  Click **Complete them now** on your home page, or go to **Pupils → Questionnaires → Complete questionnaires**.
2.  Choose the questionnaire and click **Next**. ADAM lists the responses you were asked for.
3.  Click **respond** next to one of them.
4.  Answer the questions, and click **Save questionnaire**.

![The Questionnaire Response Summary page, listing pupils with their subject, deadline and a status of Outstanding, Complete or Saved, not complete, and a respond or edit your responses link beside each](assets/screenshots/questionnaire-module/questionnaire-module-08.png)

To work through everything without returning to the list, click **one after the other** above the table. ADAM then shows the next outstanding response each time that you save.

![A Questionnaire Response form about one pupil, with a heading, a scale, a list, tick boxes, a number, a line of help text and a comment box, and asterisks beside the two required questions](assets/screenshots/questionnaire-module/questionnaire-module-09.png)

You do not have to finish everything at once. The **Status** column shows how far you are:

| Status | What it means |
| --- | --- |
| **Outstanding** | You have not saved any answers. |
| **Saved, not complete** | Your answers are saved, but a required question still needs an answer. If you teach the pupil more than one of the subjects, every subject must be answered before the response is complete. |
| **Saved, not submitted** | Only for anonymous questionnaires: your answers are saved, but you have not [submitted](#answering-an-anonymous-questionnaire) them. |
| **Complete** | You are done. |

Until the deadline, click **edit your responses** to change your answers, even if the response is complete. After the deadline, or when the round is closed, the questionnaire disappears from your list.

Unless the questionnaire is about a pupil, a message above the questions tells you who can see your answers.

## Anonymous Questionnaires

### What Anonymous Means

ADAM tells everyone who answers an anonymous questionnaire: “Nobody at the school can see who gave these answers.” That includes the person who sent the questionnaire and the school’s ADAM administrators. No page in ADAM shows them which answers were whose, before or after the questionnaire is submitted.

The school does still know some things, and it is fair to tell people so:

-   ADAM shows who was asked and who has answered, but not what they answered.
-   Until someone submits, their saved answers are kept with their name, so that they can finish later. A backup made in that time holds those answers too.
-   If only a few people are asked, someone may be recognised by what they wrote or how they wrote it.

A short message above the questions tells people that nobody at the school can see who gave the answers, that the school can see whether they have responded, that answers saved for later are stored under their name, and that they should avoid giving details that could identify them. It does not mention backups.

Answers that were saved but never submitted are not in the results, and ADAM deletes them 30 days after the deadline.

An administrator who uses “log in as” to work as someone else cannot open that person’s anonymous questionnaire.

### Answering an Anonymous Questionnaire

An anonymous questionnaire has two buttons instead of **Save questionnaire**:

![An anonymous Questionnaire Response form, with the message explaining how the answers are kept above three questions, and the Save and finish later and Save and go on to submit buttons](assets/screenshots/questionnaire-module/questionnaire-module-10.png)

-   **Save and finish later** keeps your answers with your name, so that you can come back to them. They do not count yet.
-   **Save and go on to submit** saves your answers and opens the **Submit your answers** page. If a required question is unanswered, ADAM names it. Otherwise, click **Submit my answers**.

> [!WARNING]
> After you click **Submit my answers**, you cannot see or change your answers. Your answers count only once you have submitted them.

### When an Anonymous Round Ends

The results of an anonymous round stay hidden until the round has ended. Otherwise, someone who watched the results could match each new response to the person who had just answered. A round ends when one of these happens:

-   everyone who was asked has answered;
-   the due date passes;
-   someone closes the round.

Once a round has ended with at least one response, it is final. It cannot be reopened or extended, and nobody can be added. You can still change its name. To ask again, create a new round.

> [!WARNING]
> Ask everyone in one go. If you ask three people first and all three answer before you add the others, the round has ended and the others cannot be added.

## Reading the Results

### Results of a Round

This applies to every type except **Staff about pupils**.

1.  Go to **Pupils → Questionnaires → Send a questionnaire to staff or pupils**.
2.  Click **rounds** next to the questionnaire.
3.  Click **results** next to the round.

You can read the results if you created the round, or if you have the **View questionnaire summaries** permission. The steps above also need **Assign pupils to questionnaires for completion**.

![The Questionnaire results page for a staff survey with 7 responses, with a bar chart beside a table of each answer, its number of responses and its share for two questions, and a list of the written answers to the third](assets/screenshots/questionnaire-module/questionnaire-module-11.png)

For each question, a chart and a table show how many people gave each answer. The table also gives their **Share** of the people who answered that question. If people could choose several options, the shares can add up to more than 100%. Written answers are listed in full, without a chart.

-   Point to a bar, or tap it, to see its answer and its number of responses.
-   When the answers to a **Number** question are far apart, each bar stands for a group of numbers, such as 50–59. The table still lists every number that was given.

When questions that follow each other have the same scale, or the same options to choose one from, a chart above them compares them. Each question has one bar, divided by the share of people who gave each answer. The colours follow the order of the answers, from light to dark. They do not show which answers are good.

![A chart with the heading The next 3 questions compared, with one bar for each of three statements, divided into the shares of people who answered 1, 2, 3, 4 and 5](assets/screenshots/questionnaire-module/questionnaire-module-14.png)

If the questionnaire is not anonymous, **Individual responses** at the bottom of the page shows who gave each answer.

If the questionnaire is about people, **Results by person** comes first. Click **results** next to a name to see only the answers about that person. **Everyone together** below it combines all the answers.

![The top of the results page for a questionnaire that pupils answered about staff, with the Results by person table showing each teacher, the number of responses received out of those asked for, and a results link](assets/screenshots/questionnaire-module/questionnaire-module-12.png)

> [!WARNING]
> ADAM warns you when an anonymous round, or one person’s part of it, has fewer than five responses. Think carefully before you share such results, because someone may be recognised from them.

ADAM does not show the results to the people they are about, unless they sent the questionnaire or have **View questionnaire summaries**.

### Results About One Pupil

The answers to **Staff about pupils** questionnaires are on the pupil’s profile. Open the pupil’s [profile](pupil-information.md#pupil-information) and click the **Questionnaires** section. You need **View questionnaire summaries** or **Assign pupils to questionnaires for completion**.

![The Questionnaires section of a pupil’s profile, with one questionnaire’s answers in a table that has a row for each subject and teacher and a column for each question](assets/screenshots/questionnaire-module/questionnaire-module-13.png)

Each request has its own table, with a row for each subject. A teacher who has not completed the questionnaire is not listed.

### The Questionnaire Report

You can also reach the answers about a pupil through the person who asked for them:

1.  Go to **Pupils → Questionnaires → View questionnaire report**.
2.  Under **Teacher**, choose the member of staff who *requested* the questionnaire, not one who answered it. Click **Next**.
3.  Choose the pupil and click **Next**. If that person sent more than one questionnaire about the pupil, choose the questionnaire as well.

This report covers **Staff about pupils** questionnaires only.
