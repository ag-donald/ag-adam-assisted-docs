---
description: How to set up Records and Points groups, categories, consequences and alerts in ADAM, and how staff add, edit and re-date records for pupils.
---

# Records and Points Administration

ADAM offers a reasonably sophisticated means to deal with the disciplinary and award records that is compatible with many schools’ requirements. The following sections will explain the different features of the system.

## Events vs Points

Broadly, there are two different kinds of records that can be stored by ADAM. These are broken down into an “event” and a “point”. Distinguishing between the two is best started with some examples:

**Events:**

-   Detention: detentions when detentions are loaded, they indicate that at some future time and date, the pupil will attend a detention.
-   An award made at prize giving: awards are decided on in advance, but are awarded at some specific time and date when the awards ceremony happens.
-   Colours awards: as with the example above, the colours awards are decided in advance and are made at a specific time and date - normally an end of term assembly.

**Points:**

-   Demerits: teachers can record one or more demerits against a pupil’s name.
-   Homework infringements: a teacher can log the dates that a pupil’s homework was not completed. A cumulative total is used for other disciplinary purposes.
-   Service hours: Teachers can log one or more service hours towards a pupil for various activities that they have taken part in.

The key distinguishing elements are:

-   Events are mostly associated with some date in the future to when they were recorded. Importantly, they can record who attended the event (i.e. served their detention or received their certificate) and who might still need to do so.
-   Points either count the number of occurrences (such as homework infringements) or sum a number of points to arrive at a total.

## Managing Records and Points Category Groups

Three default groups are provided: “Good”, “Neutral” and “Bad”. These groups are used only to sort the Records and Points categories and have no other meaning. Some combined primary and secondary schools choose to have groups such as “Junior Primary”, “Senior Primary” and “High School” to help separate out the categories. This also allows different consequences (see [Records and Points Consequences](#records-and-points-consequences)) for demerits in the prep school vs in the high school.

On the **Administration** tab, look for the **Pastoral Administration** heading and click on the option to **Edit the Records and Points category groups**.

On this screen, you can edit existing groups, add new ones and change the order of the groups.

![The Manage Records and Points Category Groups page, listing the Good, Neutral and Bad groups with Running Total and Sensitive columns and edit, disable, up and down buttons, above an empty list of disabled groups](assets/screenshots/records-and-points-administration/records-and-points-administration-01.png)

### Adding a New Group

![The Add Records and Points Category Group form, showing the group name, Show Running Total, Sensitive and List Order fields and the Save this Records and Points Category Group button](assets/screenshots/records-and-points-administration/records-and-points-administration-02.png)

ADAM also allows you to maintain a running total for each group if you would like an indication of a pupil’s records with a very high-level summary.

Schools can optionally restrict categories within a group to be used solely by people who have permission to view sensitive information of pupils within the school. Marking a group **Sensitive** also stops records in its categories being reported to pupils or parents: pupil notifications are not sent, and the records are left out of the periodic [Family Alerts](family-alerts.md#records-and-points) email whatever their publishing setting.

## Managing Records and Points Categories

This is certainly where most of the work is done when setting up Records and Points for your school.

From the **Administration** tab, look under the **Pastoral Administration** heading and click on the **Edit the Records and Points categories** option.

### Adding a new Records and Points Category

![The Add Records and Points Category form, showing the Category Name, Category Group, Attendance Register, Points Type, Expiry settings, Expire after, Publish to parents and pupils, Show teacher name, Publish on supported report templates, Send email notification to pupils, Options, Allow additional notes and Set category as Read-Only fields](assets/screenshots/records-and-points-administration/records-and-points-administration-03.png)

The screen, shown above, has a number of options, explained below:

-   **Records and Points Category Name:** This may be something like “Demerit” or “Detention”.
-   **Records and Points Category Group:** While the group has no effect on the function of the Records and Points Category that you are adding, it does influence the order and grouping of the categories when you come to add and find the lists.
-   **Attendance Register:** Choose whether the category requires an attendance register. Setting this option to “Yes” sets the category as an “Event” so that you can record exactly when the pupil attended this. In the context of a “Detention” this would be the date that the pupil attended the detention. In the case of a positive reward, such as a “Colours Award”, this would be the date that the award was made.
-   **Points Type:** This setting has no effect if you’ve chosen the attendance register option above, since that implies that we must count individual events. However, if you wish to record points, ADAM can either force each entry to be counted as one point or allow a varying number of points to be entered. In other words, the first option, forces each entry to count 1 point whereas the other allows for records to count a variable number of points. If this option is selected, teachers will be able to capture a number of points between 1 and 100.
-   **Expiry Settings:** ADAM will show a running total of points and of events recorded. Setting an expiry date will allow older events not to be counted. The records are never, however, deleted - even if they have expired. Options for the expiry settings are:

-   No expiry: points and events will never expire. The running total will show the total number of points earned.
-   Expire after a number of hours/days: The records will only be counted if they fall within this time period. The actual time period is set in the field below (it is currently hidden in the screenshot above, next to **Expire After**).
-   Expire after a number of calendar weeks/months/years: The records will not be counted if they fall before the first day of the week, month or year. For example, if points are set to expire after one calendar month, then if a pupil has a running total of 10 points on October 31st, their total will drop to 0 on November 1st.
-   Expire at the end of a reporting period: This allows points to expire at the end of a reporting period. *Schools who use multiple concurrent reporting periods should use this setting carefully since there will be unpredictable behaviour when multiple reporting periods are opening and closing at different times.*
-   Expire before the start of this week/month/year: This setting is identical to the calendar periods above, but have a fixed time period of 1 week, month or year.
-   Expire on a specific date: Here, you can specify a date before which all points will expire.

-   **Publish to parents and pupils:** Decides whether parents and pupils see records in this category, on the Parent and Pupil Portal and in the [Family Alerts](family-alerts.md#records-and-points) email. Parents and pupils also need permission to see Records and Points. The options are **Publish once the record is added** and **Do not publish**, which is the default. If the category has an attendance register, a third option appears: **Publish once attendance is recorded**, which holds a record back until the pupil has been marked as present on the attendance register.
-   **Show teacher name to parents and pupils:** Decides whether a published record names the teacher who added it, on the Parent and Pupil Portal and in the Family Alerts email. Sometimes, particularly when records related to [consequences](#records-and-points-consequences) are shown to parents, it can be confusing to see the teacher who triggered the consequence shown there. When consequences are awarded, they are automatically assigned to the teacher that awarded them. This can make it seem that a relatively minor infraction caused an over-reaction from the teacher, without the context that this consequence is as a result of a number of other issues. Hiding the teacher’s name prevents this confusion.
-   **Publish on supported report templates:** This setting will be used by specific reporting templates to draw further information onto the reports. If this is one of the categories that should be displayed on a report, you can change this setting to “Yes”. Note that only supported templates will search for any categories that are set to display.
-   **Send email notification to pupils:** This will alert pupils of the fact that they have received a an entry in the Records and Points module. The email notification is automatically delayed by 5 minutes in case there was an error while adding.
-   **Options:** Normally, when recording an entry for a pupil, the notes field is a free text field. However, you can limit the options available and show cause a drop-down list to show by typing in the allowed options here. Leaving these empty allows the free text field.
-   **Allow Additional Notes:** This applies only if “Limited Notes Options” are set in the line above. This allows a hybrid of teachers being forced to choose a predefined reason, but can still provide context or further information, as it is required.
-   **Set category as  Read-Only:** Things change! If you no longer wish to make use of the records and points that are being recorded by this category, you can mark them as read-only which will keep users from adding new entries for pupils under these categories. The records will still be visible, but won’t have the option to add a new entry shown.

Click the button at the bottom to **Save the Records and Points Category**.

## Adding and Editing Records and Points

https://www.youtube.com/watch?v=1OlbmacaFz0

You can add records for one pupil at a time, or for several pupils in a class at once.

To add records you need one of these permissions:

-   **Add Records and Points**, which lets you add records for any pupil.
-   **Add Records and Points (only to pupils in their classes)**, which lets you add records only for pupils you teach.

Each record is saved in your name. If you also have the **Add Records and Points on behalf of other teachers** permission, the form has a **Staff Member** box with your own name already chosen. Choose a colleague in it to save the record in their name.

### Adding Records for One Pupil

1.  From the **Pupils** tab, under the **Records and Points Admin** heading, click on **Add Records and Points (by pupil)**.
2.  Type in the pupil’s name and click on **Next**.
3.  Choose the **Records and Points Category** and click on **Next**.
4.  Fill in the form. **Quantity** appears only for categories that record points. **Effective Date** is the day the incident happened, and starts on today’s date. Be sure to include a note explaining the reason for the record.
5.  Click on **Save Records and Points**.

![The Records and Points Record form for one pupil, showing the Recording, Quantity, Effective Date, Staff Member and Notes fields and the Save Records and Points button, above a table of the pupil's last 20 records with the running total](assets/screenshots/records-and-points-administration/records-and-points-administration-11.png)

The new record appears in the table below the form, which shows the pupil’s 20 most recent records in that category.

You can also add a record from a pupil’s profile. Click on **Records and Points**, click on the category’s tab, and fill in the same form below the pupil’s records.

### Adding Records for a Class

1.  From the **Pupils** tab, under the **Records and Points Admin** heading, click on **Add Records and Points (by class)**.
2.  Choose the class:
    -   With the **Add Records and Points** permission, choose the **Subject** and click on **Next**, then choose the **Class** and click on **Next**. If your school has a default subject, such as a registration class, a **Skip ahead to choose a … class** link takes you straight to that subject’s classes.
    -   With only the **Add Records and Points (only to pupils in their classes)** permission, choose one of your own classes from the **Class** list and click on **Next**.
3.  Choose the **Records and Points Category** and click on **Next**.
4.  ADAM lists every pupil in the class, each one ticked. At the top of the page, fill in the details that most pupils share — the **Effective Date**, the **Notes** and, where they appear, the **Quantity** and **Staff Member** — and click on **Copy to all pupils below**.
5.  Change the entry of any pupil whose details differ, and untick any pupil who should not get a record.
6.  Click on **Save Records and Points**.

![The Records and Points Record by Class page, with shared Quantity, Effective Date, Staff Member and Notes fields and the Copy to all pupils below button, above a list of ticked pupils, each with a Current total and their own fields](assets/screenshots/records-and-points-administration/records-and-points-administration-12.png)

ADAM saves a record for each ticked pupil who has a note, an option chosen from the list, or a quantity above 0, and tells you how many records were saved. For categories that record points, the **Current** column shows each pupil’s running total in the category.

If the category is in a **Sensitive** group, ADAM skips any pupil whose sensitive information you do not have permission to see.

### Editing and Deleting Records

The **Actions** column of the records table shows an **edit** link when you have one of these permissions:

-   **Edit any Records and Points**, for every record.
-   **Edit own Records and Points**, for records saved in your name.

It shows a **delete** link when you have one of these permissions:

-   **Delete any Records and Points**, for every record.
-   **Delete own Records and Points**, for records saved in your name.

A record that a colleague saved in your name, using the **Staff Member** box, counts as yours. Records in a read-only category show no **edit** or **delete** link.

When a record is deleted, ADAM will check whether any automatically generated consequences are affected and flag them for review if necessary (see [Flagged Consequences](#flagged-consequences) below). Editing a record does the same, but only when the change lowers the pupil’s running total in the record’s original category — for example, by reducing the amount, moving the record to another category, or moving its **Effective Date** outside the category’s expiry period.

Editing a record does not notify the pupil again, and it does not send the record to parents again in the [Family Alerts](family-alerts.md#records-and-points) email. If an edit moves a record to a different category that notifies pupils, the pupil is notified about the new category.

## Changing the Effective Date of Several Records

Every record has an **Effective Date** — the day the incident happened — as well as the date and time it was captured. If a batch of records was captured with the wrong date, for example a whole class recorded under today’s date instead of the day of the incident, you can correct all of them in one step instead of editing each record.

You need the **Edit any Records and Points** permission to use this option.

1.  From the **Pupils** tab, under the **Records and Points Admin** heading, click on **Change effective dates in bulk**.
2.  Choose one or more **Categories**, and set **From** and **To** to the range of effective dates that the records currently have. Both dates are included. If the records were all captured by one person, choose them under **Captured by** to narrow the list; otherwise leave it on **Anyone**. Click on **Find records**.

    ![The Change effective dates in bulk filter form, showing the Categories, From, To and Captured by fields and the Find records button](assets/screenshots/records-and-points-administration/records-and-points-administration-09.png)

3.  ADAM lists the matching records, showing the **Pupil**, **Category**, **Details**, **Amount**, **Effective date**, **Captured by** and **Captured on** for each one. Every record is ticked. Untick any record that should keep its current date.
4.  Choose the **New effective date** and click on **Change dates**.

    ![The list of matching records on the Change effective dates in bulk page, with Pupil, Category, Details, Amount, Effective date, Captured by and Captured on columns, most rows ticked and one unticked, and the New effective date field and Change dates button](assets/screenshots/records-and-points-administration/records-and-points-administration-10.png)

Every ticked record is given the new date, and ADAM then tells you how many records were moved, how many already had that date, and how many were skipped and why. The changes are made together: if anything goes wrong while saving, none of the records is changed.

Some records are never offered for a change:

-   Records that ADAM created automatically as a [consequence](#records-and-points-consequences). These keep the date on which the consequence was awarded.
-   Records in a **Sensitive** group, unless you have permission to see sensitive information for that pupil.
-   Records that have been deleted.

A record on the list can still be skipped when you click on **Change dates**: for example, if someone else edited or deleted it after the list was shown, if its option has since been deleted from the category, or if you do not have permission to add records for that pupil. Each skipped record keeps its date, and ADAM gives the reason.

At most 500 records can be changed at a time. If more than 500 records match, ADAM asks you to narrow the filters — choose fewer categories, a shorter date range, or the person who captured them.

Changing the dates has the same effect as editing each record by hand:

-   **Running totals and consequences.** If the expiry settings of a category count only recent records, moving records into or out of the expiry period changes the pupil’s running total. Moving records into the period can award a consequence. Moving records out of it can flag a consequence for review (see [Flagged Consequences](#flagged-consequences)). Moving a record to another date within the period does neither.
-   **Notifications.** Pupils are not notified again, and parents do not receive the records again in the Family Alerts email.
-   **History.** Each record keeps the name of the person who captured it and the date and time it was captured. The original version of each changed record is kept as a deleted record.

## Displaying a Pupil’s Records and Points

From a pupil’s profile, you can click on the **Records and Points** option and you will see a tabbed summary page of the different categories. Click on each category to see that pupil’s records.

## Records and Points Consequences

Consequences allow ADAM to automatically generate records when a pupil's running total in a category reaches a defined threshold. For example, when a pupil accumulates 5 demerits, ADAM can automatically create a detention record.

### Setting Up Consequences

Navigate to **Administration → Pastoral Administration → Edit the Records and Points consequences**.

![The Edit Records and Points Consequences page for a category with a zero-based expiry, with rows for totals 1 to 5 that each generate a Demerit with a quantity and a note, the Add consequence button and the Next button](assets/screenshots/records-and-points-administration/records-and-points-administration-04.png)

Select the source category (e.g. "Demerits"), then configure one or more threshold rules:

-   **Total** — the running total that triggers the consequence
-   **Automatically generates a...** — the target category (e.g. "Detention")
-   **Qty** — how many points to award in the target category (for points-based categories only, this will not be available if the points type is set to “Points from Options” or “Count individual entries”)
-   **With the note...** — a description attached to the generated record

For categories with a zero-based expiry, you set cumulative thresholds (e.g. 5, 10, 15). For categories with a sliding expiry, you set a single threshold that resets after each consequence is triggered.

Consequences can chain. If a generated consequence record itself triggers another consequence rule, ADAM will follow the chain automatically.

To add further consequences, click on the “**Add consequence**” button at the bottom of the table.

Click on the **Next** button to save the consequences.

### Flagged Consequences

When a Records and Points entry is deleted (e.g. because it was added in error), any consequence that was automatically generated from it may no longer be valid. ADAM detects this and flags the affected consequence record for review. The same happens when an entry is edited in a way that lowers the pupil’s running total, such as moving its effective date outside the category’s expiry period.

Flagged consequences appear in two places:

-   Inline on the pupil's Records and Points view within their profile — a warning icon appears next to the flagged record's notes. Hovering over the note explains that the source event has been deleted and thus this record may require attention.

![A pupil's Recent Records table, with a warning icon next to the note of a Demerit recorded by Automatic Consequence](assets/screenshots/records-and-points-administration/records-and-points-administration-05.png)

-   Central review queue — navigate to **Administration → Pastoral Administration → Review flagged consequences** to see all flagged records across all pupils:

![The Flagged Consequences for Review page, listing a flagged record with its Consequence Category, Date, Notes and the Deleted Record that triggered it, and keep, edit and delete buttons](assets/screenshots/records-and-points-administration/records-and-points-administration-06.png)

For each flagged consequence, staff with the appropriate permissions can:

-   **Keep** — dismiss the flag; the consequence record remains unchanged
-   **Edit** — modify the consequence record (the flag is cleared on save)
-   **Delete** — remove the consequence record

If a flagged consequence is deleted and it had *itself* triggered further consequences, those downstream consequences will be flagged in turn.

## Records and Points Alerts

Using Records and Points Alerts, ADAM is able to send emails to staff on a regular basis to alert them to records and points that have been added to a pupil’s profile. Alerts are sent at a regular time interval each day to staff members. The exact staff members that are alerted can be configured per alert.

### Timing of the Alerts

To configure the time at which ADAM sends Records and Points alerts, navigate to **Administration → Site Administration → Edit site settings**. On the Site Settings page navigate to the **Notifications & Scheduling** tab and scroll down to the **Records and Points Alerts** section. Within that is a time selector for  **Records and Points alerts times**.

Click to select a time to send the alert. It is possible to send alerts multiple times each day. Alerts will only be sent for items that were added since the last time the assessments were run.

### Creating Alerts

To create a new alert, navigate to **Administration → Pastoral Administration → Edit the Records and Points alerts**. You will be shown a list of existing alerts, if there are any on your server.

![The Modify the Disciplinary Alerts page, with the Click here to add a new alert link and a Current Alerts table showing each alert's Reason, Start, End, Period, Email recipients and disable and edit links](assets/screenshots/records-and-points-administration/records-and-points-administration-07.png)

Any existing alerts can be edited or disabled from this screen by clicking on the **edit** or **disable** links to the right of each entry.

To add a new alert, click on **Click here to add a new alert** at the top of the page. The following screen is shown:

![The Add a new Records and Points alert form, showing the Records and Points reason, Starting threshold, Ending threshold, Alert period, Email staff and Email teachers of these subjects fields and the Save changes button](assets/screenshots/records-and-points-administration/records-and-points-administration-08.png)

The **Records and Points reason** is the specific category that should generate an alert. If you wanted to be notified when a demerit was awarded to a pupil, you would select “Demerit” from this list.

The **Starting threshold** and **Ending threshold** are the totals that a pupil must reach before the alert is triggered. If you want to alert a teacher to every incident, set your Starting threshold to 1 and your Ending threshold to the highest value possible (ADAM only lists numbers to 1000 - if you think pupils might get more than that, please contact the developers). If you only want staff members to be notified on the 5th occurrence, then choose “5” for both your Starting and Ending thresholds.

If you want to be alerted to every 5th occurrence, you will have to add in additional alerts for the 10th, 15th and 20th occurrences - and more if you think a pupil will reach those levels.

The starting and ending thresholds are counted according to the **Alert period**. You can choose to count from the current reporting period (“Period”), the current year, month, week or a pupil’s entire career at your school (“Total”).

The last two options determine who ADAM will send the alerts to.

Choosing a staff member in the **Email staff** block will cause that staff member to always be emailed. In the case of a detention, for example, this might be the head of discipline.

The second option, **Email teachers of these subjects**, will alert any staff member that teaches the offending pupil for one of the selected subjects. While this may include academic staff, the list of teachers would also be those of subjects like “Registration Class” or boarder house parents. In these cases, you would select “Registration Class” or “Boarding House” and the teacher who has that pupil in his or her class would be notified of the pupil’s alert.

Click on **Save changes** to save the alert.

## Certificates from Records and Points

Where a Records and Points category has an attendance register, ADAM can print certificates for the pupils who have a record in that category. Certificates are printed from saved layouts, so that a school can keep separate layouts for, say, sport and cultural certificates. ADAM can also print one-off certificates for awards that are not recorded in Records and Points.

See [Certificates](certificates.md#certificates) for setting up layouts, uploading certificate templates and printing.
