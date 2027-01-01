---
description: How to edit, restore and customise the wording and HTML of the automated email templates that ADAM sends to parents, pupils and staff.
---

# Email Message Templates

Many of the automated emails sent to parents and staff can be customised to meet your language requirements. To find the templates, navigate to **Administration → Site Administration → Manage email messages**.

Click on **edit** next to the template you wish to edit.

![The Account Suspended template on the Manage Email Messages page, with English and Afrikaans (no version yet) under Language, the subject and message, Save Message, and links to restore the English default or all languages](assets/screenshots/email-message-templates/email-message-templates-01.png)

Depending on the template you are editing, you may see one or more of the following sections:

-   **Language:** The languages that the template can be written in. See [Templates in Each Language](#languages).
-   **Email Subject:** This appears in the email subject line when the message is sent.
-   **Top of Message:** This is where the body is displayed. In emails that include automated report content, this message will appear above the report content. The buttons above the box are described under [Formatting](messaging-centre.md#formatting).
-   **Bottom of Message:** This section is often omitted for emails that do not include automated report content. Where it is present, it will appear below the emailed report.
-   **Valid Merge Codes:** Each email template provides different merge codes. These merge codes can be used in any of the sections. They must appear exactly as shown with the braces `{}`.

Click on **Save Message** when done.

## Templates in Each Language { #languages }

A template can have a version for each language that ADAM offers, which are English and Afrikaans. ADAM sends each person the version in their own language.

### Writing a version in another language

1.  Click on **edit** next to the template. The page opens on the version in your school’s [default language](appearance-and-language.md#the-schools-default-language).
2.  Under the **Language** heading, click on the other language. If the words “(no version yet)” are next to it, the page shows the text that its readers are sent now, which is the version in the default language.
3.  Change the **Email Subject** and the message, and click on **Save Message**.

Each language has its own subject and message. The **Reply-To Email Address** is shared by all of them.

**All Email** and **All Messaging Centre Email** have only one version, which is used for every language.

### Which version a person is sent

-   **A person who has chosen a language** from the [**Language** menu](appearance-and-language.md#language) while logged in is sent the version in that language. A choice made in the browser before logging in counts too, if ADAM has no choice for that person yet.
-   **A person who has never chosen a language** is sent the version in the school’s default language.
-   **A family** is written to in the language that its parents chose. If only one parent has chosen, the family’s emails follow that choice. If the two parents chose different languages, the family is written to in the school’s default language. The same applies to any other email that goes to several people.
-   **If the template has no version in the person’s language**, they are sent the version in the school’s default language.

ADAM’s own wording is being translated into Afrikaans. Once the translation of a template is complete, people who chose Afrikaans are sent it automatically, as long as your school has not changed the version in the default language. If your school has changed it, they are sent your school’s text until you write an Afrikaans version or restore the Afrikaans default.

Dates, tables and other details that ADAM fills in stay in the school’s default language. SMS and push messages are not affected.

## Restoring the Default Wording

If you have changed a template and want ADAM’s original wording back, click on **edit** next to the template. Below the **Save Message** button there can be two links:

-   **Restore the English default** or **Restore the Afrikaans default** puts back the language that is open on the page. The other language is kept. If ADAM has no Afrikaans wording for the template yet, your Afrikaans version is removed, and its readers are sent the version in the default language again.
-   **Restore defaults in all languages** puts back every language.

ADAM asks you to confirm. Click on **Yes** to restore the template.

Restoring replaces the **Email Subject**, **Top of Message** and **Bottom of Message** with ADAM’s wording. The **Reply-To Email Address** is kept. Emails that ADAM sends from then on use the restored wording.

Each link appears only when there is something for it to restore. **All Email** and **All Messaging Centre Email**, which have one version, show a single link, **Restore default**.

> [!WARNING]
> Your school’s own wording cannot be recovered once a template has been restored. If you might need it again, copy it somewhere safe before you restore the template.

## The Email Templates

The table below lists the email templates that ADAM provides, grouped by the headings under which they appear on the **Manage Email Messages** screen. Every template is always listed, regardless of which modules your school uses, but a template is only ever sent when the feature it belongs to is in use. The detailed workflow behind each email is covered on the documentation page for the relevant module.

| Section | Template | When it is sent |
|---------|----------|-----------------|
| Applications | Start an Application | Sent to the address typed on the [online application](online-applications.md#online-applications) form when the ID or passport number given is not one ADAM recognises. It carries the link that starts the application. |
| Applications | Start an Application (Existing Parent) | Sent instead when the ID or passport number belongs to a parent ADAM already knows. It goes only to the email addresses the school holds for that parent, never to the address typed on the form. |
| Applications | New Application | Sent to a parent once they have confirmed their details, containing the link to the application form itself. |
| Applications | Notify Parent of Application Submission | Confirms to the parent that their application has been received. |
| Applications | Notify Parent of Application Approval | Tells the parent their application was successful and explains the next steps. |
| Applications | Notify Parent of Application Rejection | Tells the parent that their application was unsuccessful. |
| Applications | Alumni Registration (to Staff) | The [alumni registration alert](staff-alerts.md#alumni-registrations): the details an alumnus has submitted. |
| Applications | Notify School of Completed Application | The [new online application alert](staff-alerts.md#new-online-applications): a parent has completed an online application. |
| Applications | Online Application Status (to Staff) | The [online applications status](staff-alerts.md#online-applications-status) staff alert: new applications, parents who have not clicked their link, and applications close to expiry. The merge codes are listed under [Changing the Wording](online-applications.md#changing-the-wording). |
| Applications | Pupil Transfer Received (to Staff) | The [pupil transfers received alert](staff-alerts.md#pupil-transfers-received): another school has sent a pupil’s information. |
| Applications | Reminder: Application Not Started | Reminds a parent who has been invited to apply but has not yet begun. |
| Applications | Reminder: Application Incomplete | Reminds a parent who has started an application but not yet submitted it. |
| Families | Detail Update - Family Request | Sent to a family inviting them to review and update their details online. See [Family Detail Updates](family-detail-updates.md#family-detail-updates). |
| Families | Detail Update - School Notifications | The [family detail update alert](staff-alerts.md#family-and-staff-detail-updates): a family has submitted changes to their details. |
| Families | Detail Update - Covering Email for PDF Forms | The covering email for a [PDF detail update form](family-detail-updates.md#the-covering-email) that is emailed to a family. The person who sends the forms can change the message for that batch. |
| Families | Email Address Validation | Asks a parent to confirm that an email address belongs to them. |
| Families | Password Creation Email | Sent to a parent so they can create a password for the [parent portal](configuring-logins.md#configuring-logins). |
| Families | Password Reset Email | Sent to a parent who has requested a password reset. |
| Families | Send Class and Teacher Details to Parents | Sends a pupil's class and teacher allocation to their parents. |
| Family Alerts | Parent Alert | The scheduled [family alert](family-alerts.md#family-alerts) digest sent to parents. |
| Family Alerts | Pupil Alert | The scheduled family alert digest sent to pupils. |
| General | All Email | The master HTML wrapper applied to **every** email ADAM sends. See [Editing the Default Template](#editing-the-default-template) below. |
| General | All Messaging Centre Email | The default message body used for emails composed in the [Messaging Centre](messaging-centre.md#messaging-centre) when no other template is chosen. |
| Google Workspace | Google Classroom Reminder (to Staff) | Tells a teacher which of their classes are waiting for them to choose a Google class, and again in the week before the school’s deadline. See [Google Classroom](google-classroom.md#starting-the-sync). |
| Leaves | Approval Notification to Parents | Tells a parent that a pupil's [leave](leave-module.md#leave-module) request has been approved. |
| Leaves | Denial Notification to Parents | Tells a parent that a pupil's leave request has been denied. |
| Leaves | Cancellation Notification to Parents | Tells a parent that a pupil's leave has been cancelled. |
| Leaves | Pending Leave Approval Notification - Families | Reminds parents that leave requests are awaiting their approval. |
| Login | Login Notification | Notifies a user that their account has been logged into. See [Login Messages](login-messages.md#login-messages). |
| Login | Passkey Added | Tells a staff member, parent or pupil that a [passkey](passkey-authentication.md#i-received-an-email-about-a-passkey-that-i-did-not-add) was added to their account, and what to do if they did not add it. |
| Login | Account Suspended (to Staff and Pupils) | Tells a staff member or pupil that their account was suspended, after they used the link in a [login notification email](configuring-logins.md#login-notification-emails). |
| Login | Account Suspended (to Parents) | Tells a parent, after the same link was used, that their password was reset. A separate email lets them choose a new one. |
| Medical | Medical Exams - Notify Staff | The [medical examination alert](staff-alerts.md#medical-examination-alerts) sent to staff when an examination is saved. |
| Messaging Centre | Message Batch Queued (to the Sender) | Confirms that a [Messaging Centre](messaging-centre.md#messaging-centre) batch was queued, with its details and the first message in it. |
| Messaging Centre | Message Batch Aborted (to the Sender) | Says that somebody aborted a batch, and who it was. |
| Messaging Centre | SMS Delivery Report - Delivered | Tells the sender that an SMS batch was handed over for delivery. See [SMS Services](sms-services.md#sms-services). |
| Messaging Centre | SMS Delivery Report - Insufficient Credits | Tells the sender that an SMS batch is paused because there are not enough credits. |
| Messaging Centre | SMS Delivery Report - Low Credits | Warns that the SMS credit balance is low. |
| Messaging Centre | SMS Delivery Report - Delayed | Tells the sender that delivery of an SMS batch is delayed, and until when. |
| Messaging Centre | SMS Delivery Report - Failed | Tells the sender that an SMS batch failed and will not be tried again. |
| Online Agreements | Online Agreement - Copy of Response | Sends a respondent a copy of the [online agreement](online-agreements.md#online-agreements) they have completed. |
| Pupils | Notification of New Pupil Comment | Notifies staff that a new [pupil comment](pupil-comments.md#pupil-comments) has been recorded. |
| Pupils | Notification of New Pupil Comment - to Parents | Notifies parents that a new pupil comment has been recorded. |
| Pupils | Notification of Password Change | Confirms to a pupil that their ADAM password has been changed. |
| Pupils | Send Class and Teacher Details to Pupils | Sends a pupil their own class and teacher allocation. |
| Questionnaires | Questionnaires to Complete (to Staff) | Lists the [questionnaires](questionnaire-module.md) that a staff member still has to complete, with their deadlines. |
| Questionnaires | Responses Outstanding (to the Staff Member Who Sent It) | Names the staff who have not answered a questionnaire yet. |
| Records and Points | Pupil Notification of New Record | Notifies a pupil that a new [records and points](records-and-points-administration.md#records-and-points-administration) entry has been recorded against them. |
| Reports | Report Email | Delivers a pupil's academic report to parents. See [Publishing Reports](publishing-reports.md#publishing-reports). |
| Roll Call | Roll Call Absence Alert | Alerts staff that a pupil was marked absent in a [roll call](roll-calls.md#roll-calls). |
| Roll Call | Roll Call Reminder | Reminds the responsible staff member to complete a roll call. |
| Signup Module | Signup Notification (to Staff) | Notifies staff that a pupil has signed up for an appointment. See the [Sign-up Module](sign-up-module.md#sign-up-module). |
| Signup Module | Signup Notification (to Families) | Reminds families of an appointment a pupil has signed up for. |
| Signup Module | Signup Notification (to Pupils) | Reminds a pupil of an appointment they have signed up for. |
| Signup Module | Signup Approved (to Pupils) | Tells a pupil that their sign-up has been approved. |
| Signup Module | Signup Not Approved (to Pupils) | Tells a pupil that their sign-up was not approved. |
| Signup Module | Signup Removed (to Pupils) | Tells a pupil that their sign-up was removed. |
| Signup Module | Approval Notification (to Staff) | Notifies staff that an appointment signup requires approval. |
| Signup Module | Signup Notification of Cancellation (to Staff) | Notifies staff that an appointment signup has been cancelled. |
| Signup Module | Signup Notification of Staff Cancellation (to Pupils) | Notifies a pupil that a staff member has cancelled their appointment. |
| Signup Module | Family Signup Approval Request (to Staff) | Asks the organiser to approve a [family sign-up](sign-up-module.md#family-sign-ups) booking. |
| Signup Module | Family Signup Notification (to Staff) | Tells the organiser that a family has booked or cancelled an appointment. |
| Signup Module | Family Signup Approved (to Families) | Tells a family that its booking has been approved. |
| Signup Module | Family Signup Not Approved (to Families) | Tells a family that its booking was not approved, with the reason. |
| Signup Module | Family Signup Removed (to Families) | Tells a family that staff removed its booking. |
| Signup Module | Family Signup Appointment Cancelled (to Families) | Tells each booked family that an appointment it booked has been cancelled. |
| SMS Zoom | SMS Reply Message | Forwards a parent's reply to an SMS batch to the school by email. See [SMS Services](sms-services.md#sms-services). |
| Staff | Detail Update - Staff Request | Invites a staff member to review and update their own details online. |
| Staff | Detail Update - Reviewer Notification | The [staff detail update alert](staff-alerts.md#family-and-staff-detail-updates): a staff member has submitted detail changes. |
| Staff | Detail Update - Covering Email for PDF Forms | The covering email for a PDF detail update form that is emailed to a staff member. |
| Staff | Password Change Notification | Confirms to a staff member that their ADAM password has been changed. |
| Staff | Password Reset Notification | Sent to a staff member who has requested a password reset. |
| Staff | Password Reset Not Possible | Sent instead when ADAM does not manage the staff member’s password, so it cannot be reset in ADAM. |
| Staff | Pending Leave Approval Notification - Staff | The [leave approval alerts](staff-alerts.md#leave-approval-alerts): leave requests that need a staff member’s approval. |
| Staff | Two-Factor Authentication - Enabled | Confirms to a staff member that [two-factor authentication](two-factor-authentication.md) was enabled on their account. |
| Staff | Two-Factor Authentication - Removed | Confirms that a staff member removed two-factor authentication from their account. |
| Staff | Two-Factor Authentication - Removed by an Administrator | Tells a staff member that an administrator removed it, and names the administrator. |
| Staff | Two-Factor Authentication - Devices Signed Out by an Administrator | Tells a staff member that an administrator signed out their remembered devices. |
| Staff | Two-Factor Authentication - Recovery Code Used | Tells a staff member that a recovery code was used to log in, and how many are left. |
| Staff | Two-Factor Authentication - New Recovery Codes | Tells a staff member that new recovery codes were made and that the old ones no longer work. |
| Staff Alerts | Absentee Alert | The daily [absentee](absentee-administration.md#absentee-administration) digest sent to staff. |
| Staff Alerts | Absentee Reminder | Reminds a teacher to record absentees for a class. |
| Staff Alerts | Absentee Recording Report | The [absentee recording report](staff-alerts.md#absentee-recording-report): how many pupils in each register class are present, absent and unaccounted for. |
| Staff Alerts | Change Log Alert | The [change log alert](change-log-notifications.md#change-log-alerts): the changes made to the fields a copy watches. |
| Staff Alerts | Document Uploads | The [document upload alert](staff-alerts.md#document-uploads): the files parents and pupils have uploaded for approval. |
| Staff Alerts | Birthday Alerts | The [birthday alert](staff-alerts.md#birthday-alerts): the upcoming birthdays of pupils, staff and parents. |
| Staff Alerts | Registration Status Alert | The [registration status alert](staff-alerts.md#registration-status-alerts): the pupils who have moved into the chosen registration statuses. |
| Staff Alerts | School Event Log | The [school event log alert](staff-alerts.md#school-event-log): the entries added to the school event log. |
| Staff Alerts | Off-sport Alert | The [off-sport alert](staff-alerts.md#off-sport-alerts): the pupils currently excused from sport for one reason. |
| Staff Alerts | Staff Alert Not Delivered (to Administrator) | Tells the site administrator that a [staff alert](staff-alerts.md#notices-to-the-administrator) could not reach anyone, or failed. |
| Staff Alerts | Staff Alert Privilege Review (to Administrator) | Tells the site administrator which staff no longer receive a staff alert because they lack a permission. |

> [!TIP]
> The wording of most of these emails can be tailored to your school in exactly the way described in [Email Message Templates](#email-message-templates) — click **edit** next to the template, change the **Email Subject** and message sections, then click **Save Message**. The **Valid Merge Codes** shown on each template tell you which `{codes}` that particular email understands. To undo your changes, see [Restoring the Default Wording](#restoring-the-default-wording).

## Editing the Default Template

Where schools have demanding CI requirements, ADAM allows for the customisation and modification of the default email template.

> [!WARNING]
> Kindly note that we do not provide any support for the modification or formatting of email messages. This feature is provided for your use entirely at your risk. In the event that your email template is changed in any way, our only offer of support is the default message template. You can put it back yourself with **Restore default**, as described in [Restoring the Default Wording](#restoring-the-default-wording).

Navigate to **Administration → Site Administration → Manage email messages**. Click on **edit** next to the **All Email** template, listed under the **General** heading.

![The General heading on the Manage Email Messages page, listing the All Email template with an edit button](assets/screenshots/email-message-templates/email-message-templates-02.png)

Unlike other message templates, this one does not provide a “rich” text editor and, instead, provides the raw HTML that is used to format every message - including the other templates that ADAM lists.

![The All Email template on the Manage Email Messages page, showing raw HTML in the Top of Message box and Valid Merge Codes for the body, banners, footer, staff signature and sender details](assets/screenshots/email-message-templates/email-message-templates-03.png)

Note carefully the four merge codes. Importantly, the `{body}` and `{footer}` merge codes MUST be included in the template.

> [!WARNING]
> Please be aware that while this allows you to enter and CSS and HTML code you wish, not all CSS styling and HTML is honoured by the email client that will show the email to the final recipient. Additionally, there is no standard as to which email clients honour which CSS directives, meaning that to get an email to display consistently across all email viewers is, in short, impossible. A simple Google search on “email css styling” will reveal as much. You are thus advised to keep your styling general and also to test it across as many email clients as possible to ensure that emails are displayed correctly and are legible in their final destinations. **ADAM will not attempt to make any suggestions or corrections and will assume that you know what you’re doing!**

Alternatively, there are a number of HTML template generators available who will ensure that your emails look as consistent as they can across different email clients. However, these are normally not free and should be used at your own risk.

Finally, if your school employs a graphic designer, they might be able to assist you with the creation of an HTML template.

### Using banner images

There are two merge codes for banner images: `{bannertop}` and `{bannerbottom}`. These banners should be uploaded in the same place as the [school logos](school-logos.md#school-logos).

> [!WARNING]
> Be aware that these banners are not automatically resized by ADAM. While the banner images can be resized in the CSS of the email (perhaps with a surrounding div tag with fixed dimensions), again be aware that no all email clients will support such modifications and you are advised to upload appropriately sized images that will display correctly for a large number of users without and styling intervention. **Again, we emphasise the need to test your emails on a wide variety of email clients and platforms!**

### Staff Sender Details and Signatures

When an email is sent by a particular staff member — for example, a message composed in the [Messaging Centre](messaging-centre.md#messaging-centre) — ADAM can personalise the **All Email** template with that sender’s own details. This allows every message to close with the name, position and contact details of the person who sent it, rather than a generic, school-wide signature.

There are two ways to include sender details: a set of text merge codes for the sender’s details, and an image merge code for an uploaded signature graphic. The two can be used together or independently.

#### Sender detail merge codes

In addition to the structural merge codes (`{body}`, `{footer}`, `{bannertop}` and `{bannerbottom}`), the **All Email** template recognises the following codes. Each is replaced with the corresponding detail of the staff member who is sending the message:

-   `{staff_title}` — The sender’s title (e.g. Ms)
-   `{staff_firstname}` — The sender’s first name
-   `{staff_lastname}` — The sender’s last name
-   `{staff_initials}` — The sender’s initials
-   `{staff_department}` — The sender’s department
-   `{staff_position}` — The sender’s position
-   `{staff_email}` — The sender’s email address

These are the same codes that are listed under **Valid Merge Codes** when you edit the **All Email** template. You can combine them with ordinary HTML to build a signature block, for example:

```html
<p>Kind regards,<br>
{staff_title} {staff_firstname} {staff_lastname}<br>
{staff_position}, {staff_department}<br>
{staff_email}</p>
```

> [!WARNING]
> These codes are only filled in when an email has an identifiable staff sender, such as a message sent from the Messaging Centre. Many of ADAM’s automated emails — system notifications, report deliveries and the like — are sent on behalf of the school as a whole and have no individual sender. In those cases the sender detail codes are replaced with nothing, so be sure to design your template so that it still reads correctly when these details are absent.

#### Signature images

It is also possible, using the `{staffsignature}` code, to have ADAM insert an image signature for the sending staff member. ADAM uses the most recently uploaded file in that staff member’s **Email Signatures** document repository category, so to update a signature all you need to do is upload a new one.

To upload signatures in bulk, please look at the [Document Repository documentation for instructions](document-repository.md#uploading-documents-in-bulk).

You will need to ensure that your images are a suitable width, or that your template contains the necessary HTML to ensure that any over-sized images render correctly on narrower screens.

Note that if a staff member does not have a signature, ADAM will not put a “default” signature in its place, and instead, no image will be displayed.
