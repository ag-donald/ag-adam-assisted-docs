---
description: How to set up ADAM's staff alerts, such as birthdays, absentees, off sport and new online applications, choose who receives them, and stop an alert on My Alerts.
---

# Staff Alerts

A staff alert is an email, or a note on the staff dashboard, that ADAM sends to staff members by itself: a list of the birthdays coming up, the pupils who are off sport today, or a note that a family has submitted new details. They are all set up on one page, **Staff Alerts**. Each staff member can see the alerts they receive, and why, on their own **My Alerts** page.

These alerts are set up on this page:

| Alert | What it sends | Where it was set up before |
| --- | --- | --- |
| [Birthday alerts](#birthday-alerts) | The birthdays of pupils, staff and parents, from today to a number of days ahead. | Settings in the site settings. |
| [Off-sport alerts](#off-sport-alerts) | The current pupils who are off sport for one reason on the day the alert is sent. | **Manage Off Sport Alerts**, in the Medical module, and two site settings. |
| [Medical examination alerts](#medical-examination-alerts) | The readings of each medical examination of the chosen types, when it is saved. | **Automatically notify staff**, on each medical examination type. |
| [Absentee alerts](#absentee-alerts) | The pupils absent today for one reason who have been absent for it on a set number of days. | **Modify the Absentee Alerts**, in the Absentees module. |
| [Records and Points alerts](#records-and-points-alerts) | The pupils given a record in one category who now have a set number of records in it. | **Edit the Records and Points alerts**, in Records and Points. |
| [Absentee recording report](#absentee-recording-report) | For each register class, how many pupils are present, absent and not yet accounted for. | Two settings under **Absentee Alerts** in the site settings. |
| [School event log](#school-event-log) | The entries added to the school event log since the last alert. | The **Receive daily log by email** permission. |
| [Family and staff detail updates](#family-and-staff-detail-updates) | A note that a family, or a staff member, has submitted new details for review. | **Family Detail Update Recipients** and **Staff Detail Update Mail Recipients**, in the site settings. |
| [Alumni registrations](#alumni-registrations) | The details an alumnus submits on the alumni registration form. | **Alumni update recipients**, in the site settings. |
| [New online applications](#new-online-applications) | A note that a family has completed an online application. | **Online Applications Recipients**, in the site settings. |
| [Pupil transfers received](#pupil-transfers-received) | A note that another school has sent a pupil’s information. | **Notify Email Addresses** under **Pupil Transfers In**, in the site settings. |
| [Online applications status](#online-applications-status) | How many online applications came in, the parents who have not clicked their emailed link, and the applications about to expire. | **Send Daily Status Email**, **Online Applications Recipients** and two schedule settings, in the site settings. |
| [Registration status alerts](#registration-status-alerts) | The pupils who have moved into the chosen registration statuses since the last alert. | The **alerts** option beside each status on **Manage Registration Statuses**, and a site setting. |
| [Document uploads](#document-uploads) | The files parents and pupils have uploaded for approval since the last alert. | The **Notify** field of each document upload, and a site setting. |
| [Change log alerts](change-log-notifications.md#change-log-alerts) | The changes made to chosen family, pupil and staff fields and site settings since the last alert. | **Manage Change Log notifications**, under **Change Log**. |
| [Leave approval alerts](#leave-approval-alerts) | The leave requests that wait for a staff member’s approval. | Two settings under **Leave Notifications**, in the site settings. |

When your school was upgraded, ADAM moved the old settings onto this page for you. See [What Changed When the Alerts Moved](#what-changed-when-the-alerts-moved).

Roll call absence alerts are still set up where they always were: see [roll call absence alerts](roll-calls.md#roll-call-absence-alerts).

For any staff alert to be sent, the [cron service](cron-service.md#cron-service) must be running.

## Alerts and Copies

Each alert can have one or more **copies**. A copy is one setting of the alert: what it looks for, who receives it, when it is sent and how. A school might have one off-sport copy for concussions, sent to the director of sport, and another for injuries, sent to each coach.

Copies never replace each other. A staff member who is a recipient of two copies receives both alerts, as two separate emails. When you open a copy that could send the same items as another switched-on copy, the page warns you.

Birthday alerts, the absentee recording report, the school event log, family and staff detail updates, alumni registrations, new online applications, pupil transfers and the two leave approval alerts have only one copy each. The other alerts can have as many as you need.

## The Staff Alerts Page

Navigate to **Administration → Messaging Administration → Staff Alerts**.

The page lists the alerts you may manage, grouped under headings such as **General** and **Wellbeing**. Under each alert is a short description, an **Add a copy** link where the alert can have another copy, and a table of its copies.

![The Staff Alerts page: a switched-on Birthday alerts copy under General, and under Wellbeing a Height and weight checks copy of the medical examination alerts and an Off-sport: Injury copy of the off-sport alerts, each with its schedule, recipients, options and last run.](assets/screenshots/staff-alerts/staff-alerts-01.png)

Each row of the table shows:

-   **Copy:** the name of the copy. Click it to open the copy.
-   **Switched on:** click **Switched on** or **Switched off** to change it at once.
-   **When it is sent:** the schedule, and whether it goes by email, to the dashboard inbox or both.
-   **Recipients:** who receives it. See [Who Receives It](#who-receives-it).
-   **Options:** what the copy looks for, such as the off-sport reason it watches.
-   **Warnings:** anything that stops the copy from working, such as a deleted off-sport reason, a copy with nobody to send to, or a schedule with no send times.
-   **Lack the privilege:** how many of its recipients will not receive it, because they do not hold the permission the alert needs. See [The Permission a Recipient Needs](#the-permission-a-recipient-needs).
-   **Opted out:** how many staff members have stopped receiving it on their [My Alerts](#my-alerts) page. This is blank for an alert that staff cannot stop.
-   **Last run:** when ADAM last checked the copy, or **Never**.
-   **Delete**, for an alert that can have more than one copy.

Below the alerts, a heading **Type no longer available** lists any copy whose alert ADAM no longer has. These copies are never sent. Delete them when you no longer need them.

## Adding or Changing a Copy

Click **Add a copy** under an alert, or click the name of an existing copy. Both open the same form. Its fields are described below. Click **Save** when you are done.

If something on the form is wrong, ADAM shows the form again with your changes and the reasons, and saves nothing until you correct it. ADAM refuses to save a copy that could never match anything, for example one whose off-sport reason has been deleted.

![The top of the form for the Off-sport: Injury copy: its name, Switched on ticked, 13:30 chosen for each day from Monday to Friday, Only within term dates ticked, sent by email and to the dashboard inbox, and the Off-sport reason Injury.](assets/screenshots/staff-alerts/staff-alerts-02.png)

### Name and Switched On

**Name** is the name of the copy, shown on the Staff Alerts page and on each recipient’s My Alerts page. Choose a name that tells the copies of one alert apart, such as “Off-sport: Concussion”. If you leave it empty, ADAM uses the name of the alert.

Tick **Switched on** to start sending the copy. A new copy starts switched off.

A copy that is switched on starts from that moment. It sends first at its next send time, and never sends anything from before it was switched on. This is also true of a copy you switch off and on again: what happened while it was off is not sent.

### When It Is Sent

Under **When it is sent**, choose how the copy is sent in **Send**. Each alert offers only the choices that suit it:

| Choice | What happens | Offered by |
| --- | --- | --- |
| **At set times on each day of the week** | The copy is sent at the times you choose for each day. Click a day’s box and choose one or more times from the list, which offers every quarter of an hour. Type to narrow the list: `13` lists the times from 13:00 to 13:45. Remove a time with the **×** beside it. Leave a day empty to send nothing that day. **Copy Monday to all weekdays** copies Monday’s times to Tuesday to Friday. | Birthday alerts, absentee alerts, Records and Points alerts, off-sport alerts, the absentee recording report, the school event log, the online applications status, registration status alerts, document uploads, change log alerts, leave requests waiting for approval |
| **As soon as each item is raised** | The alert is sent as soon as ADAM has something to send. | Medical examination alerts, family and staff detail updates, alumni registrations, new online applications, pupil transfers received, urgent leave requests |
| **A set number of minutes after the first item** | ADAM waits for the number of **Minutes to wait** after the first item, then sends it. Items that arrive while it waits are sent with it. | The same alerts as **As soon as each item is raised** |
| **Every set number of minutes** | The copy is sent every **Minutes between sends**. | Document uploads, change log alerts |

A send time given before the list was offered, such as 07:20, is kept. It appears in that day’s list beside the quarter hours, already chosen.

![The When it is sent section of the Off-sport: Injury copy: 13:30 is chosen for Monday to Friday, and after typing 13 in Monday’s box the list offers 13:00, 13:15 and 13:45.](assets/screenshots/staff-alerts/staff-alerts-07.png)

![The When it is sent section of a medical examination alert copy: Send set to A set number of minutes after the first item, Minutes to wait 30, and Only within term dates not ticked.](assets/screenshots/staff-alerts/staff-alerts-05.png)

Tick **Only within term dates** to send the copy only in term, as set under **Administration → Site Administration → Manage school term dates**. What happens in the holidays depends on how the copy is sent:

-   A copy sent at set times, or every set number of minutes, skips its sending times in the holidays. Nothing is saved up for the start of term.
-   A copy sent as soon as an item is raised, or a set number of minutes after it, keeps what happens in the holidays and sends it on the first day of term.

### How It Is Sent

Under **How it is sent**, tick **Email**, **Dashboard inbox** or both. The dashboard inbox is the **Staff Notifications** list on a staff member’s ADAM front page. Recipients given as an email address, and the site administrator, always receive email only, because they have no dashboard.

A staff member who has no email address receives the alert only if **Dashboard inbox** is ticked.

**Reply-to address** is where replies to the email go. Leave it empty to use the school’s address.

### What It Looks For

The fields under **What it looks for** depend on the alert. They are described with each alert below: [birthday alerts](#birthday-alerts), [absentee alerts](#absentee-alerts), [Records and Points alerts](#records-and-points-alerts), [off-sport alerts](#off-sport-alerts) and [medical examination alerts](#medical-examination-alerts). The other alerts have nothing to choose here.

### Who Receives It

Under **Who receives it**, choose the recipients. You can combine any of these, and a staff member reached in more than one way receives the alert once.

![The Who receives it section of the Off-sport: Injury copy: Subject teachers ticked and limited to six sport subjects, and the Medical staff group chosen, above the Save and Preview recipients buttons.](assets/screenshots/staff-alerts/staff-alerts-03.png)

-   **Roles.** A role finds the right staff member for each item. Only the roles that suit the alert are offered:
    -   **Subject teachers** and **Subject teaching assistants** of the pupil. Choose subjects in the field below each role to limit it to those subjects. Leave the subjects empty for every subject.
    -   **Register teacher** and **Register class teaching assistants**: the teacher, or teaching assistants, of the pupil’s class in the school’s register subject. If a pupil has been registered in more than one class in that subject this year, for example after changing class, every teacher of those classes receives the alert.
    -   **Staff who approve the leave**, for the [leave approval alerts](#leave-approval-alerts).
    -   **The staff member concerned**, for an alert about a staff member, such as a staff birthday.

    A staff member reached by a role receives only the items for their own pupils. A coach chosen through **Subject teachers** is told only about the pupils they coach.
-   **Staff members:** named staff. They receive every item.
-   **Staff groups:** everyone in the [staff permission group](security-administration-for-staff.md#security-administration-for-staff) when the alert is sent. They receive every item.
-   **Staff with a privilege:** everyone who holds any of the chosen permissions when the alert is sent. They receive every item.
-   **Email addresses:** one address per line, for a shared mailbox or somebody who is not on the staff. These addresses receive every item by email, and ADAM does not check them against permissions.
-   **Site administrator:** the address in the **System Admin’s Email** site setting.

A recipient who no longer reaches anybody, such as a staff member who has left or a deleted staff group, is shown as a warning. ADAM removes it from the copy the next time you save.

### The Permission a Recipient Needs

Some alerts hold information that only some staff may see. A staff member chosen as a recipient of such an alert receives it only if they hold one of the permissions it needs:

| Alert | A recipient needs one of |
| --- | --- |
| Birthday alerts | Nothing: every recipient receives it. |
| Absentee alerts | **Receive absentee alerts** or **List absentees** |
| Records and Points alerts | **Receive Records and Points alerts** or **View Records and Points** |
| Off-sport alerts | **Receive off-sport alerts**, **View Off Sport** or **View medical information** |
| Medical examination alerts | **Receive medical examination alerts** or **View medical information** |
| Absentee recording report | **List absentees** |
| School event log | **Receive daily log by email** or **View school log** |
| Change log alerts | **Receive change log alerts**, or permission to view the pupil, family or staff change log. A sensitive field needs more: see [Who May Receive It](change-log-notifications.md#who-may-receive-it). |
| Leave requests waiting for approval, urgent leave requests | **Approve Leave Requests by Subject** or **Approve Leave Requests Globally** |
| Alumni registrations | **Add and edit families** |
| Family and staff detail updates, new online applications, pupil transfers received, the online applications status, registration status alerts, document uploads | Nothing: every recipient receives it. |

**Receive off-sport alerts** and **Receive medical examination alerts** let a staff member receive the alert without seeing anything else in the Medical module. Give one of them to a coach who should be told who is off sport, but who should not read pupils’ medical records. Both are under **Wellbeing → Medical Administration** when you [change the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group).

**Receive absentee alerts** does the same for absentee alerts: a subject teacher or counsellor can be told who is absent without seeing the rest of the attendance records. It is under **Attendance → Absentees**. **Receive Records and Points alerts**, under **Records and Points**, does the same for Records and Points alerts.

Email addresses and the site administrator are not checked against these permissions.

### Checking Who Receives It

Click **Preview recipients** to see who would receive the copy as the form now stands. Nothing is saved. Under the form of a saved copy, ADAM always shows who receives it now.

![Who receives it now for the Off-sport: Injury copy: three staff members receive it, and a warning that 6 of 9 recipients lack Receive off-sport alerts, View Off Sport or View medical information and will not receive this, followed by their names. Under Recent sends: Nothing has been sent yet.](assets/screenshots/staff-alerts/staff-alerts-04.png)

**Who receives it now** lists:

-   the staff members who would receive the copy, and any email addresses;
-   a warning naming the recipients who lack the permission the alert needs, as described in [The Permission a Recipient Needs](#the-permission-a-recipient-needs);
-   the staff members who have stopped receiving it on their My Alerts page.

For a role, the list shows everyone who could hold the role, such as every teacher of the chosen subjects. Each of them is sent only the items for their own pupils.

**Recent sends** lists the last 20 messages sent for this copy: when, to whom, by email or to the dashboard inbox, and whether each was **Sent**, **Failed** or not sent. A message is not sent when the recipient has no address, or chose not to receive it.

### Switching a Copy Off and Deleting It

To stop a copy for a while, click **Switched on** next to it on the Staff Alerts page, or untick **Switched on** on its form. Its settings are kept.

To delete a copy of an alert that can have more than one, click **Delete** next to it and confirm. Its recipients and opt-outs are deleted with it. The birthday alert always has one copy, so it cannot be deleted: switch it off instead.

## Birthday Alerts

The birthday alert lists the birthdays coming up, grouped by day. It is sent at set times on the days you choose. Under **What it looks for**:

-   **How far to look ahead:** **Today only**, or from 1 day to 31 days ahead.
-   **Include:** tick **Pupils**, **Staff** and **Parents who accept messages**.

Recipients chosen by a role receive only the birthdays that the role covers. For example, with **Register teacher**, each register teacher receives the birthdays of the pupils in their own class. Parents’ birthdays are sent only to named staff, staff groups, staff with a permission, email addresses and the site administrator.

In a year without 29 February, a pupil born on 29 February is listed on 28 February, once.

The birthday alert is managed with the **Manage all staff alerts** permission. Unlike the other two alerts, a staff member can stop receiving it on their [My Alerts](#stopping-an-alert) page. Each birthday email to a staff member ends with a link to that page.

> [!NOTE]
> The **Receive birthday alert messages** permission, under **Site Admin → Birthdays**, does nothing on its own any more. When the birthday settings moved, ADAM chose **Staff with a privilege: Receive birthday alert messages** as the recipients of the birthday alert, so the staff who held it still receive the alert. You can change the recipients like those of any other copy.

## Absentee Alerts

An absentee alert lists the current pupils who are absent today for one reason and who have now been absent for that reason on a set number of days. For each pupil it shows their **Name**, **Class**, the number of **Days** counted, how many days they have been absent for the reason **This term** and **This year**, and today’s **Notes**. See [Absentee Administration](absentee-administration.md#absentee-administration) for recording absentees and setting up the reasons.

Under **What it looks for**:

-   **Absentee reason:** the reason the copy watches, such as “Absent” or “Late”. One copy watches one reason, so add a copy for each reason staff need to be told about.
-   **From this many days** and **To this many days:** a pupil is listed once their days for the reason reach the first number, and no longer once they pass the second. Use 1 and 365 to be told about every absence. Use 5 and 5 to be told only on a pupil’s fifth absence.
-   **Count the days:** the window the days are counted in: **In total**, **This calendar year**, **This reporting period**, **This month**, **In the last two weeks** or **In the last week**. The last week and the last two weeks end today. If the school has reporting periods that overlap, **This reporting period** may count from an unexpected date.
-   **Grades:** only pupils in these grades are listed. Leave it empty to list pupils in every grade.
-   **Heading:** a heading above the list, such as “Frequent absences”. Leave it empty and ADAM describes the alert instead.

![The What it looks for section of an absentee alert copy: Absentee reason Absent, from 3 to 5 days, counted This month, Grades 8 and 9 chosen, and the heading Frequent absences.](assets/screenshots/staff-alerts/staff-alerts-08.png)

Absentee alerts are sent at set times on the days you choose, but only on a school day: ADAM waits until enough pupils have an attendance record that day (the **School Day Threshold** site setting on the **Attendance** tab). Until then it checks again each minute, until the end of the day. Choose a time after the register is normally complete. Each sending lists every pupil who matches that day, so a pupil absent for several days is listed again each day while their count is within the range.

To give each teacher only the pupils they teach, tick **Subject teachers** and choose subjects in **Subject teachers: subjects**, for example every academic subject and the register class. Choose named staff, such as the deputy in charge of pastoral care, only for those who need the whole list.

Absentee alerts are managed with the **Modify absentee alerts** permission, or **Manage all staff alerts**.

## Records and Points Alerts

A Records and Points alert lists the current pupils who were given a record in one category since the alert last ran, and who now have a set number of records in that category. For each pupil it shows their **Name**, **Class**, the number of **Records** counted, and the **New records**: the notes of each record given since the last alert, with the initial and surname of the staff member who added it, or “Automatically generated” for a record made by a [consequence](records-and-points-administration.md#records-and-points-consequences). See [Records and Points Administration](records-and-points-administration.md#records-and-points-administration) for setting up the categories.

Under **What it looks for**:

-   **Records and Points category:** the category the copy watches, such as “Demerit” or “Detention”. One copy watches one category, so add a copy for each category staff need to be told about. Categories in sensitive groups are not offered, because their records are kept from most staff.
-   **From this many records** and **To this many records:** the range of records a pupil must have in the category to be listed. To hear about every record, choose 1 and 1000. To hear only about the fifth, choose 5 for both. To hear about every fifth record, add a copy for the fifth, another for the tenth, and so on.
-   **Count the records:** the window the records are counted in, by the date of each record: **In total**, **This calendar year**, **This reporting period**, **In the last month** or **In the last week**. The last month and the last week end on the day the alert is sent.

![The What it looks for section of a Records and Points alert copy: the category Behaviour Card, from 5 to 5 records, counted This reporting period.](assets/screenshots/staff-alerts/staff-alerts-09.png)

Records and Points alerts are sent as a digest at set times on the days you choose. Each sending lists only the pupils given a new record in the category since the copy last ran, so a pupil is listed once for each new record that brings their count into the range. If ADAM was unable to send for a while, it looks back at most five days. A staff member who has nobody to be told about receives nothing, and if no pupil matches, nothing is sent.

To give each teacher only the pupils they teach, tick **Subject teachers** and choose subjects in **Subject teachers: subjects**, for example the register class or a boarding house. Choose named staff, such as the head of discipline, only for those who need the whole list.

Each copy sends its own email. A staff member who is a recipient of two Records and Points copies receives two emails, one for each copy.

Records and Points alerts are managed with the **Add or edit Records and Points alerts** permission, or **Manage all staff alerts**.

## Off-sport Alerts

An off-sport alert lists the current pupils who are off sport for one reason on the day it is sent, with their **Name**, **Class**, **From** and **To** dates and any **Notes**. See [Off Sport](medical-module.md#off-sport) for the off-sport list itself.

Under **What it looks for**, choose the **Off-sport reason**. One copy watches one reason, so add a copy for each reason staff need to be told about. The reasons are the off-sport types set up under [Manage Off Sport Types](medical-module.md#managing-off-sport-types-and-locations).

Off-sport alerts are sent at set times on the days you choose. Each sending lists every pupil who is off sport for that reason that day, so a pupil is listed again at each sending until their off-sport record ends. A staff member who has nobody to be told about receives nothing, and if nobody is off sport, nothing is sent.

To give each coach a list of only the pupils they coach, tick **Subject teachers** and choose the sport subjects in **Subject teachers: subjects**. Choose named staff, such as the director of sport, only for those who need the whole list.

Each copy sends its own email. A coach who is a recipient of two off-sport copies receives two emails, one for each reason.

Off-sport alerts are managed with the **Edit Off Sport Alerts** permission, or **Manage all staff alerts**.

## Medical Examination Alerts

A medical examination alert sends the readings of a medical examination when it is saved. Each examination is sent in its own message, which names the examination type, the pupil, and the date and time.

Under **What it looks for**, choose one or more **Examination types**. The examination types are set up under [Managing the Medical Examinations](medical-module.md#managing-the-medical-examinations).

An alert is raised whenever an examination of a chosen type is saved:

-   when a staff member records or edits an examination;
-   when a parent or pupil [completes an examination on the portal](medical-module.md#parents-and-pupils-completing-medical-examinations);
-   when a pupil is checked through [Health Monitoring](health-monitoring.md#health-monitoring). An examination type used for screening a whole class therefore sends one message per pupil checked, if it has a medical examination alert.

Medical examination alerts are sent **As soon as each item is raised** or **A set number of minutes after the first item**. They cannot be sent at set times. With a delay, an examination that is edited before the alert is sent is reported once, with its readings as they are when the alert is sent. An examination that is deleted, or whose readings are all removed, before the alert is sent is not reported.

Medical examination alerts are managed with the **Manage Medical Examination Details** permission, or **Manage all staff alerts**.

## Absentee Recording Report

The absentee recording report lists each class in the school’s register subject, with who records its absentees and how many of its pupils are **Present**, **Absent** and **Unaccounted for**, then a line of totals. Use it to see which registers have not been taken yet.

The report is sent at set times on the days you choose, but only on a school day: like [absentee alerts](#absentee-alerts), ADAM waits until enough pupils have an attendance record that day (the **School Day Threshold** site setting). Until then it checks again each minute, until the end of the day. There is nothing to choose under **What it looks for**.

The absentee recording report is managed with the **Modify absentee alerts** permission, or **Manage all staff alerts**.

## School Event Log

The school event log alert lists the entries added to the school event log (**Administration → School Event Log**) since the alert was last sent, grouped by the day of each event. Each entry shows the time of the event, who wrote it and what they wrote. An entry written today about an event last week is sent once, under the day of the event.

The alert is sent at set times on the days you choose. If nothing was added to the log, nothing is sent. There is nothing to choose under **What it looks for**.

The school event log alert is managed with the **Manage all staff alerts** permission. Like the birthday alert, a staff member can stop receiving it on their [My Alerts](#stopping-an-alert) page.

> [!NOTE]
> The **Receive daily log by email** permission now chooses the recipients of this alert: when it moved, ADAM chose **Staff with a privilege: Receive daily log by email** as its recipients, so the staff who held it still receive the log. You can change the recipients like those of any other copy.

## Family and Staff Detail Updates

These two alerts tell the reviewers that new details are waiting: **Family detail updates** when a family submits a [detail update form](family-detail-updates.md#family-detail-updates), and **Staff detail updates** when a staff member [updates their details](staff-information.md#staff-information). Each submission is sent in its own message, which names the family or the staff member and links to the page on which the changes are reviewed. A family or staff member who submits twice before the alert is sent is reported once.

They are sent **As soon as each item is raised** or **A set number of minutes after the first item**. There is nothing to choose under **What it looks for**.

Both alerts are managed with the **Manage all staff alerts** permission.

## Alumni Registrations

The alumni registration alert sends the details an alumnus submits on the alumni registration form, with a link to the page on which the submissions are reviewed. Each submission is sent in its own message.

Because the message holds the alumnus’s contact details, a staff member receives it only if they hold **Add and edit families**, the permission needed to review the submission. Email addresses and the site administrator receive it regardless.

The alert is sent **As soon as each item is raised** or **A set number of minutes after the first item**, and is managed with the **Manage all staff alerts** permission.

## New Online Applications

The new online application alert tells the admissions staff each time a family completes an [online application](online-applications.md#online-applications). Each application is sent in its own message, which names the children applied for. The [online applications status](#online-applications-status) is a separate alert.

The alert is sent **As soon as each item is raised** or **A set number of minutes after the first item**, and is managed with the **Manage all staff alerts** permission.

## Pupil Transfers Received

The pupil transfers received alert tells the admissions staff when another school [sends a pupil’s information](transferring-pupil-information-between-schools.md#transfer-in) to your ADAM. Each transfer is sent in its own message, which names the pupil and the school that sent them, and links to the page on which the information is received. You will need a PIN from the sending school to open it.

The alert is sent **As soon as each item is raised** or **A set number of minutes after the first item**, and is managed with the **Manage all staff alerts** permission.

## Online Applications Status

The online applications status alert is the summary that admissions staff receive each morning: how many [online applications](online-applications.md#online-applications) came in since the last alert, the parents who have not clicked the link ADAM emailed them, and the applications that will soon expire, with telephone numbers to call. What it contains, and the settings that choose who is listed, are described under [Online Application Status Email](online-applications.md#online-application-status-email).

It is sent at set times on the days you choose. If there is nothing to report, or online applications are switched off, nothing is sent. There is nothing to choose under **What it looks for**. It is managed with the **Manage all staff alerts** permission.

## Registration Status Alerts

A registration status alert lists the pupils who have moved into the chosen [registration statuses](enrolment-process.md#managing-the-registration-statuses) since the alert was last sent, under the name of each status. Each pupil is shown with their gender, their grade (for an applicant, the grade and year they are applying for) and the notes written when their status changed.

Under **What it looks for**, choose one or more **Registration statuses**. To send different statuses to different staff, add a copy for each.

The alert is sent at set times on the days you choose. If no pupil moved into its statuses, nothing is sent. Registration status alerts are managed with the **Edit the registration status alerts** permission, or **Manage all staff alerts**.

## Document Uploads

The document upload alert lists the files that parents and pupils have [uploaded for approval](document-repository.md#parent-uploads-into-the-document-repository) since the alert was last sent: who uploaded each file, the document upload it was sent to and the file that was asked for. A button opens the page on which uploads are approved.

Under **What it looks for**, choose the **Document uploads** whose files the copy reports. Choose none to report every document upload, including those added later. To send different uploads to different staff, add a copy for each.

The alert is sent **Every set number of minutes** or **At set times on each day of the week**. If nothing was uploaded, nothing is sent. Document upload alerts are managed with the **Manage parent and pupil file uploads** permission, or **Manage all staff alerts**.

## Leave Approval Alerts

Two alerts tell staff that a [leave request](leave-module.md#leave-module) needs their approval:

-   **Leave requests waiting for approval** lists every request that still needs staff approval and whose departure is still to come. It is sent at set times on the days you choose, and lists a request again at each sending until it is approved or denied.
-   **Urgent leave requests** is sent as soon as a request is made for a leave that departs within the next 24 hours. If the request is approved or denied before the alert is sent, it is not sent.

Each lists the pupil, the leave type, the date and time of departure and the answers to the leave type’s questions, with a button that opens the page on which leaves are approved.

The recipient is the role **Staff who approve the leave**: the teachers and teaching assistants of the pupil’s class in the leave type’s **Subject for Approval**. Each receives only the requests of their own pupils. You can add other recipients, such as a head of boarding, who receive every request.

There is nothing to choose under **What it looks for**. Both alerts are managed with the **Manage all staff alerts** permission. Parents are asked for their approval by separate emails, which are not staff alerts.

## Notices to the Administrator

ADAM emails the site administrator, at the address in the **System Admin’s Email** site setting, when a staff alert cannot do its work:

-   **A copy reaches nobody.** When a switched-on copy is due to send but cannot reach anybody, ADAM sends a notice that says why: the copy has no recipients, its options no longer match anything, or none of its recipients can be sent the alert, for example because they lack the permission it needs. ADAM sends this notice at most once a day for each copy.
-   **A copy fails with an error.** ADAM tells the administrator, at most once a day, and tries the copy again an hour later. Once the fault is fixed, ADAM sends what was missed.
-   **Staff stopped receiving a copy for want of a permission.** When the alerts moved, several alerts started to check the permission described under [The Permission a Recipient Needs](#the-permission-a-recipient-needs). If this stopped the alert for anybody, ADAM sent the administrator one email listing each copy and the staff members it no longer reaches. To restore the alert for one of them, give them one of the permissions the email names.

A copy that reaches nobody because every recipient has stopped it on their My Alerts page does not produce a notice.

## The Wording of the Alerts

The text above and below the list in each alert, and the subject of the email, come from the school’s email templates. Navigate to **Administration → Site Administration → Manage email messages**:

| Heading | Template | Used for |
| --- | --- | --- |
| **Staff Alerts** | **Birthday Alerts** | Birthday alerts |
| **Staff Alerts** | **Off-sport Alert** | Off-sport alerts |
| **Medical** | **Medical Exams - Notify Staff** | Medical examination alerts |
| **Staff Alerts** | **Absentee Recording Report** | The absentee recording report |
| **Staff Alerts** | **School Event Log** | The school event log alert |
| **Families** | **Detail Update - School Notifications** | Family detail updates |
| **Staff** | **Detail Update - Reviewer Notification** | Staff detail updates |
| **Applications** | **Alumni Registration (to Staff)** | Alumni registrations |
| **Applications** | **Notify School of Completed Application** | New online applications |
| **Applications** | **Pupil Transfer Received (to Staff)** | Pupil transfers received |
| **Applications** | **Online Application Status (to Staff)** | The online applications status |
| **Staff Alerts** | **Registration Status Alert** | Registration status alerts |
| **Staff Alerts** | **Document Uploads** | Document upload alerts |
| **Staff Alerts** | **Change Log Alert** | Change log alerts |
| **Staff** | **Pending Leave Approval Notification - Staff** | Both leave approval alerts |
| **Staff Alerts** | **Staff Alert Not Delivered (to Administrator)** | The notice that a copy reached nobody or failed |
| **Staff Alerts** | **Staff Alert Privilege Review (to Administrator)** | The notice listing staff who stopped receiving a copy |

Every copy of an alert uses the same template. Two merge codes tell the copies apart: `{copyname}`, the name of the copy, and `{count}`, the number of items in the alert. See [Email Message Templates](email-message-templates.md#email-message-templates) for how to change a template.

## My Alerts

Every staff member can see the staff alerts they receive. Navigate to **Staff → My Account → My Alerts**. No permission is needed.

The page lists each switched-on copy that the staff member receives, with the description of the alert and the reasons they receive it, such as “The pupil’s Form Class teacher” or the name of a staff group. If they receive no staff alerts, the page says so.

![The My Alerts page of a register teacher: the Birthday alerts copy, received because of “The pupil’s Form Class teacher”, with Receive this alert set to Yes and a Save button.](assets/screenshots/staff-alerts/staff-alerts-06.png)

A staff member who is not listed as a recipient of an alert cannot add themselves to it on this page. Ask whoever manages staff alerts.

### Stopping an Alert

Some alerts can be stopped by the staff member who receives them: the [birthday alert](#birthday-alerts) and the [school event log](#school-event-log).

1.  Navigate to **Staff → My Account → My Alerts**.
2.  Under the alert, set **Receive this alert** to **No**.
3.  Click **Save**.

To receive the alert again, set **Receive this alert** back to **Yes** and click **Save**. A stopped alert stays on the page for this reason.

The other alerts are sent to everyone they reach, and cannot be stopped. Under them, the page says “This alert is sent to everyone it reaches, so it cannot be switched off.” To stop receiving one, ask whoever manages staff alerts to change its recipients.

Stopping an alert affects only you. The administrator sees on the Staff Alerts page how many staff members have stopped each copy, in the **Opted out** column.

## Permissions

| Permission | Where to find it | What it allows |
| --- | --- | --- |
| **Manage all staff alerts** (`staff-alerts:manage-all`) | **Site Admin → Staff Alerts** | Manage every alert on the Staff Alerts page, including the birthday alert. |
| **Modify absentee alerts** (`absenteealert_edit`) | **Attendance → Absentees** | Manage the absentee alerts only. |
| **Add or edit Records and Points alerts** (`disciplinaryalert_edit`) | **Records and Points** | Manage the Records and Points alerts only. |
| **Edit Off Sport Alerts** (`offsportalert_edit`) | **Wellbeing → Medical Administration** | Manage the off-sport alerts only. |
| **Manage Medical Examination Details** (`medical_exam_manage`) | **Wellbeing → Medical Administration** | Manage the medical examination alerts only, as well as the examination types. |
| **Edit the registration status alerts** (`registrationstages_alerts`) | **Admissions and Alumni** | Manage the registration status alerts only. |
| **Manage parent and pupil file uploads** (`docrep_upload_manage`) | **Document Repository** | Manage the document upload alerts only, as well as the document uploads. |
| **Manage change log alerts** (`changelog_notifications`) | **Site Admin → Change Logs** | Manage the change log alerts only. |
| **Receive change log alerts** (`changelog:receive-alerts`) | **Site Admin → Change Logs** | Receive the change log alerts the staff member is a recipient of, without other access to the change log. |
| **Receive absentee alerts** (`absentees:receive-alerts`) | **Attendance → Absentees** | Receive the absentee alerts the staff member is a recipient of, without other access to attendance records. |
| **Receive Records and Points alerts** (`recordsandpoints:receive-alerts`) | **Records and Points** | Receive the Records and Points alerts the staff member is a recipient of, without other access to Records and Points. |
| **Receive off-sport alerts** (`medical:receive-offsport-alerts`) | **Wellbeing → Medical Administration** | Receive the off-sport alerts the staff member is a recipient of, without other access to medical records. |
| **Receive medical examination alerts** (`medical:receive-exam-alerts`) | **Wellbeing → Medical Administration** | Receive the medical examination alerts the staff member is a recipient of, without other access to medical records. |

A staff member with only **Modify absentee alerts**, **Add or edit Records and Points alerts**, **Edit Off Sport Alerts**, **Manage Medical Examination Details**, **Edit the registration status alerts**, **Manage parent and pupil file uploads** or **Manage change log alerts** sees only that alert on the Staff Alerts page. **Staff Alerts** appears on the **Administration** menu for anyone who holds one of the first eight permissions.

The **My Alerts** page needs no permission.

## What Changed When the Alerts Moved

When your school was upgraded, ADAM moved the old settings onto the Staff Alerts page:

-   **Birthday alerts.** The birthday settings in the site settings became the one **Birthday alerts** copy, with the same days, times, look-ahead and kinds of birthday. It is sent to the staff who hold **Receive birthday alert messages**. It was switched on only if it had send times and at least one kind of birthday.
-   **Off-sport alerts.** Each alert on the old **Manage Off Sport Alerts** screen became one copy, named after its reason, such as “Off-sport: Injury”. Each copy kept the alert’s named staff. Its subjects became the **Subject teachers** and **Subject teaching assistants** roles, limited to those subjects. Every copy took the school’s old off-sport days and times, and the **Absentee Alert Reply Address** as its reply-to address. The **Off Sport Alerts** and **Off Sport Alert Days** site settings were removed.
-   **Absentee alerts.** Each alert on the old **Modify the Absentee Alerts** screen, including the disabled ones, became one copy, named after the alert, or “Absentees:” and its reason when it had no name. Each copy kept the alert’s reason, days, period, grades, named staff and heading. Its subjects became the **Subject teachers** and **Subject teaching assistants** roles, limited to those subjects. Every copy took the school’s **Absentee alert times** on every day of the week and the **Absentee Alert Reply Address** as its reply-to address. An old alert with no grades chosen only ever reported Grade R pupils, so its copy kept Grade R rather than starting to report every grade. The **Absentee alert times** and **Absentee Alert Reply Address** site settings and the **Edit absentee alerts** menu option were removed.
-   **Records and Points alerts.** Each alert on the old **Edit the Records and Points alerts** screen, including the disabled ones, became one copy, named “Records and Points:” and its category. Each copy kept the alert’s category, thresholds, period and named staff. Its subjects became the **Subject teachers** and **Subject teaching assistants** roles, limited to those subjects. Every copy took the school’s **Records and Points alerts times** on every day of the week, or 16:00 if the school never changed that setting. A copy was left switched off if its category had been deleted or is in a sensitive group. The **Records and Points alerts times** site setting and the **Edit the Records and Points alerts** menu option were removed.
-   **Absentee recording report.** The **Recipients for absentee recording report** and **Time at which to send absentee recording report** site settings became the one **Absentee recording report** copy, sent at that time on every day of the week (it still waits for a school day). It was switched on only if both settings were filled in.
-   **School event log.** The daily log email became the one **School event log** copy, sent at 06:00 every day to the staff who hold **Receive daily log by email**. It was switched on only if somebody held that permission.
-   **Notifications sent to a list of addresses.** The **Family Detail Update Recipients**, **Staff Detail Update Mail Recipients**, **Alumni update recipients**, **Online Applications Recipients** and **Notify Email Addresses** (**Pupil Transfers In**) site settings each became one copy, sent by email as soon as something happens. An address that belongs to one current staff member became that staff member, so they can also receive it on their dashboard and see it on My Alerts. Any other address was kept as an email address. Where the old notification went to the **System Admin’s Email** when its setting was empty, the copy has **Site administrator** as its recipient; staff detail updates always went to the administrator, so that copy has both. The family and staff detail update copies were left switched off if **Enable internal email** was “No”. These settings were removed.
-   **Online application status email.** The status email became the one **Online applications status** copy, sent on the days and at the time of **Days on which to send the status email** and **Time at which to send the status email**, to the addresses in **Online Applications Recipients** (matched to staff members as above; it never went to the administrator). It was switched on only if **Send Daily Status Email** was “Yes”. Those four settings were removed. The wording of the email was kept: the two lists now come after the text above the list, and whatever followed them in the template, such as the button, moved to the text below it.
-   **Registration status alerts.** The staff chosen on each status’s **alerts** page became copies: staff who were chosen for exactly the same statuses share one copy, named “Registration statuses:” and those statuses, so each staff member receives the same pupils as before. Every copy is sent every day at the times of **Times to send registration alerts**. That setting and the **alerts** pages were removed.
-   **Document upload notifications.** The **Notify** field of each document upload became copies: uploads that notified the same staff share one copy, named “Document uploads:” and those uploads, sent every **Upload Notification Interval** minutes. Staff who have left were dropped. An upload whose list was empty, or held only staff who have left, notified everyone who may approve uploads. When every upload notified the same people, the one copy chooses no uploads, so it also covers uploads you add later. Otherwise a copy for the staff with the **Approve any parent and pupil file uploads** permission chooses no uploads, so they hear of every upload, including new ones and those routed to named staff. The **Notify** field and the **Upload Notification Interval** setting were removed.
-   **Change log notifications.** Each notification became one **Change log alerts** copy with the same name, fields, included fields, interval and staff. Staff who have left were dropped. The **Manage Change Log notifications** page was removed.
-   **Leave approval notifications.** The **Staff Leave Notification Days** and **Staff Leave Notification Times** site settings became the one **Leave requests waiting for approval** copy, on the same days and at the same time. The email about a leave that departs within 24 hours became the **Urgent leave requests** copy. Both go to the staff who approve the leave, and keep the wording of the old email. The two settings were removed.
-   **Medical examination notifications.** Each examination type with staff in **Automatically notify staff** became one **Medical examination alerts** copy for that type, sent by email as soon as an examination is saved, to the same staff. The field was removed from the examination type.

A converted copy was switched on only if the old setting was in use and the copy could reach somebody. None of them sent anything at the upgrade: each sends first at its next send time.

Some things now work differently:

-   **Absentee, Records and Points, off-sport, medical examination, change log and leave approval alerts check a permission.** The old alerts were sent to whoever was chosen. Now a recipient needs one of the permissions under [The Permission a Recipient Needs](#the-permission-a-recipient-needs). ADAM emailed the administrator the names of any staff who stopped receiving a copy for this reason.
-   **One email per off-sport or Records and Points copy.** A staff member in two off-sport alerts, or two Records and Points alerts, used to receive one combined email. Now they receive one email for each copy.
-   **Records and Points alerts list current pupils only.** The old alert could list a pupil who had left.
-   **Change log alerts keep to their interval.** The old notifications were sent too often: one set to 1 day could be sent about every nine hours, and one set to 1 week about once a day. The interval is now exact, so staff may receive fewer emails, each listing more changes.
-   **Change log alerts can watch custom fields.** The old list did not offer them.
-   **Urgent leave requests are for leaves still to come.** The old email was also sent for a leave entered up to 24 hours after its departure.
-   **Medical examination alerts from Health Monitoring.** These are now sent for examinations recorded through Health Monitoring too, one message per pupil checked.
-   **The school event log lists what was added since the last email.** The old email listed the events of the previous day, and was sent even when there were none. Now an entry is sent once, whenever it was written, and nothing is sent when the log is empty.
-   **The alumni registration alert is sent.** The old email had no wording to send, so schools did not receive it.
-   **Approvers may hear of more uploads.** Where uploads notified different staff, the staff who may approve uploads now hear of every upload, not only those with no names chosen. A new upload is always reported to them, as before.
-   **The registration status alert has a new wording.** It was built in code; it is now the **Registration Status Alert** template, which you can change.
-   **The absentee recording report waits for the school day.** The old report was skipped if the threshold was not reached at its time; now ADAM keeps checking until the end of the day.
-   **A birthday alert with nobody to send to** now produces a [notice to the administrator](#notices-to-the-administrator), where before nothing happened.
