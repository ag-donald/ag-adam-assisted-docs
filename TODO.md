# TODO: Outstanding Documentation Work

Most of this file is **screenshots** that the manual needs but does not yet have, or has in a form
that no longer matches ADAM. Each entry says which page the image belongs to, how to get to the
screen, what to frame, and what the data on screen should look like.

The last section, [Missing Written Content](#missing-written-content), is for features that the
manual does not cover at all and that need a page or a section written first.

**Remove an entry from this file as soon as it is done** — a completed task must not be left here.
The whole file can go once it is empty.

Two standing rules from [`CONTRIBUTING.md`](CONTRIBUTING.md) apply to every screenshot below:

- Capture against the **demonstration school**, never a live site. No real pupil, family or staff
  information may appear.
- Save each image at the given path under `docs/assets/screenshots/`, and add the reference to the
  page at the point described, with alt text that describes the new picture. A recapture under an
  existing name needs its alt text checked too: the alt text describes the old picture.

Most pupil screenshots in the manual use the demo pupil **Brandon Dayne Jarred Clark** (admin number
48619), but the Profile Overview Layouts captures were taken against **Riley Anderson** (admin
number 99726). Reuse Riley Anderson on that page and Brandon Clark elsewhere, so that each page at
least reads as one continuous example.

Neither pupil exists on the demonstration server any more: the school was regenerated before
2026-09-16. Existing images keep them, but new captures need a pupil who is there. The medical
captures use **Edward Clark** (pupil 5083, Grade 9 IM5).

---

## Online Applications (`docs/online-applications.md`)

The way an application begins has changed, and the written page now describes the new screens. Four
images have been captured against the demonstration school and are in place: the opening form
(`online-applications-04.png`), the page shown after it is submitted (`online-applications-05.png`),
the confirmation screen an existing parent sees (`online-applications-17.png`) and the portal card
that starts an application without an emailed link (`online-applications-18.png`).

`online-applications-06.png` showed the old "choose the number of children" screen, which no longer
exists in ADAM, and the file has been deleted.

Two images are outstanding.

### 1. The start email — `online-applications-07.png` needs recapturing

The image now in the file is not a start email at all: it is the old plain-link **New Application**
email (the second email, which says the link stops working after 7 days). The current **New
Application** template uses a **Continue Application** button instead. The image sits under the
paragraph about the two start emails, so the replacement must be a start email.

The email that carries the first link is now one of two templates, and the existing image shows
neither. Capture the **Start an Application (Existing Parent)** message as received, since that is
the one whose wording matters most — it reaches somebody who may not have asked for anything, and it
says so. Frame the greeting, the **Start Application** button and the sentence about ignoring the
email.

This one cannot be captured from ADAM itself: the message only exists once it has been delivered.
The demonstration families' addresses are all `testing+…@adam.co.za`, so whoever can read that
mailbox can capture it. Trigger it by entering the ID number of a demonstration parent on
**/apply** — the link is then emailed to the address on file for that parent, not to the address
typed on the form. Note that ADAM sends at most three such emails per parent in 24 hours.

### 2. The thank-you screen — `online-applications-05.png` needs recapturing

The screen shown after the opening form is submitted has changed since this image was taken. It now
bolds the sentence beginning “If you are already a parent at …”, and adds: “This is for your
security and to protect your personal data… If you no longer have access to that email address,
please contact the school so that we can update your details.”

Capture it by submitting the form on **/apply**. Doing so sends a start email, so use the ID number of
a demonstration parent (the email then goes to their `testing+…@adam.co.za` address on file) and
capture image 1 from the same submission. Frame the whole message. The image is used on
`docs/online-applications.md` (*The Application Process: Procedure for Parents*); the parent guide
`docs/online-applications-a-guide-for-parents.md` leaves it out until it is current, so add it
there too, after the paragraph that begins “After you click **Next**, ADAM thanks you”.

---

## Two-Factor Authentication (`docs/two-factor-authentication.md`,
`docs/two-factor-authentication-for-administrators.md`)

`two-factor-authentication-05.png` (the phone-side authenticator app screenshot) has been checked
against the rebuilt page and still matches. `-07.png` and `-08.png` were the same file — the old
management screen — and have been deleted; the *Removing Two-Factor Authentication* section now uses
`-15.png`.

*The reminder on your dashboard* is deliberately without an illustration. The card could not be made
to appear on the demonstration server, and the section reads perfectly well without a picture, so
nothing is outstanding there.

---

## Medical Module — consultation form width (`docs/medical-module.md`)

`medical-module-15.png` shows the consultation form cut off on the right at 900px. Recapture it when
ADAM's layout changes (ADAM's `TODO.md`, “Medical consultations: the form does not fit a narrower
window”). The setup is in `docs/assets/screenshots/medical-module/captures.yml`. Check `-17` (the off
sport list, 1340px wide) at the same time.

---

## Debugging and Error Logging — a cron report (`docs/debugging-and-error-logging.md`)

### 1. `debugging-and-error-logging-02.png` — a cron report, open

[Reading a Cron Report](docs/debugging-and-error-logging.md#reading-a-cron-report) explains the
messages in a report, but has no picture of one. The randomised site has no cron reports, and the
cron service must not be run there, because its jobs could send mail. This needs a site where the
cron service runs safely.

As a site administrator, open **Administration → Debugging and Error Logging → View cron log** and
click on an entry. Frame the report window only, scrolled to a part that shows several jobs with
different results: one that says **Next due to run at**, and one that says **CronJob completed
successfully**. Check that no names, email addresses or server details are in view. Put the image
under the first paragraph of the section.

---

## Name Pronunciations (`docs/name-pronunciations.md`)

Seven of the nine images this page needs are captured and placed; their setup is recorded in
`docs/assets/screenshots/name-pronunciations/captures.yml`. **Two remain, and both need a machine
this one is not.**

The recorder is built on an AudioWorklet. On the WSL2 machine the captures were run from,
`audioWorklet.addModule()` never settles — it neither resolves nor rejects, headless and headed
alike, on both bundled Chromium builds, with no CSP violation and no network request for the module.
`getUserMedia()` itself succeeds and the fake-device flags work, so this is not a permissions
problem: there is no audio device for Chromium's audio rendering thread to start on, and the worklet
global scope is never created. It is an environment limitation, not a fault in ADAM — the feature
works in an ordinary browser.

**Both images below therefore need capturing from a machine with a real microphone and working
audio**, driving the browser by hand if need be. No other setup is needed: these two images
are taken as staff, and a staff recording needs no portal permission.

Reach the recorder at **Pupils → Names and Faces → Record Name Pronunciations by Class**, choose
**Register Class: Grade 4 CM9** (class 17 — the class images 1 and 9 use), then
**Record the missing**. Frame the recorder card only, 8px padding, 900px viewport, and check the
page is in light mode first.

### 2. `name-pronunciations-02.png` — the recorder mid-recording

Capture the **Recording — say … now** state: the card with the pupil's name, that status line, and
the progress bar beneath it. The countdown state (**Get ready… 3**) is an acceptable alternative if
the five-second window proves too tight to catch — say which one the image shows when placing it.

It goes in the **How the recorder works** section, after the numbered steps.

### 3. `name-pronunciations-03.png` — listening back before saving

The same recorder in its review state: the playback control, the duration line, and the **Try again**
and **Save** buttons together. This is the step readers most need to see, because nothing is sent to
ADAM until **Save** is clicked, and the page says so.

It goes immediately after image 2, before the sentence about the five-second limit.

---

## Guides for Parents and Pupils — pictures still needed

The parent and pupil guides (issue 20) reuse the staff pages' screenshots. These were recaptured on
2026-11-17 against the Bhabha family (SJC Default permission group), and their setup is recorded in
each folder's `captures.yml`: `medical-module-09.png`, `online-agreements-09.png` to `-12.png`, and
`document-repository-08.png` and `-09.png`. The rest are below.

### 1. Goal Setting — `goal-setting-07.png` and `goal-setting-08.png`

Neither image is used any more. Both show goals that ADAM filled in by itself, with an “automatically
set by ADAM” note. ADAM no longer writes that note: it suggests a value beside each subject instead.
It still fills in every goal with 60 (ADAM's `TODO.md`, “Goal setting: every goal opens at 60, and
smaller faults”).
Recapture both, keeping the filenames, and place them in
`docs/goal-setting-a-guide-for-pupils-and-parents.md`:

- `goal-setting-07.png` — the **Academic Goal Setting** page as a pupil sees it while the window is
  open: the “Goals and strategies for …” message, and the **Subject**, **Goal**, **Strategy** and
  **Actions** table with **edit** links. Place it after the paragraph that ends “…an **edit** link
  in the **Actions** column.”
- `goal-setting-08.png` — the form opened by **edit**: two or three subjects, each with a goal box,
  the “Based on your past performance in …” suggestion and the **My strategy to reach this goal:**
  box, and **Save**. Place it after step 3 of *Setting Your Goals*.

**Setup needed, and it cannot all be undone.** On **Reporting → Reporting Period Administration**,
set the pupil’s grade to set goals in **Edit reporting period**, and open a **Capture Goals (for
pupils)** time frame in **Edit reporting period timeframes**. Use a pupil whose permission group
grants **Capture academic goals** to pupils. Opening the page creates a goal row for each of that
pupil’s subjects, each set to 60, and goals cannot be removed from a reporting period once added (see the warning in
*Choosing Which Grades Should Set Goals*), so use one pupil and say which in `captures.yml`. Close
the time frame and reset the grade setting afterwards.

`goal-setting-10.png` (the mark book with the **Goal** row) is still used on both pages. Its
Afrikaans card shows the old automatic-strategy text; recapture it in the same session if the mark
book shows a goal.

### 2. Document Repository — `document-repository-07.png`

The image on `docs/document-repository.md` (*Creating Upload Spaces*, after “…may look like this on
the parent portal:”) shows the old portal styling and the old **Upload documents** button. The
button now reads **Upload '<upload name>' documents**, and each document shows an *Accepted: …* line.
The paragraph above it describes one upload space asking for three documents. The demonstration
school’s spaces ask for one or two, so create a three-document upload space for families first
(through **Manage parent and pupil uploads**), capture the family upload page, then delete the space.

`document-repository-11.png` and `-12.png` are no longer used. They showed the rejected file in red
and the button reading “Documents too large for upload”, neither of which ADAM does now. Delete them
unless a new picture of the too-large state is wanted; the parent guide describes it in words.

### 3. Passkeys — optional

`docs/passkeys-a-guide-for-parents-and-pupils.md` has no pictures and reads well without them. If
pictures are wanted, the two that would help are the “Log in with your fingerprint or face” card on
the portal home page and the **Passkeys** page with one passkey listed. The card is hidden on “Login
as a family” sessions, so it needs a real parent login, not the staff impersonation used above.

---

## Pupil Comments — an AI summary (`docs/pupil-comments.md`)

The *AI Summaries* section has no picture of a summary. Add `pupil-comments-06.png`: the
**Summary** block above a pupil’s comments on the **Comments** tab of the **Pupil’s Info** page,
with the note under it that names who wrote it. Place it after the first paragraph of
*AI Summaries*.

It could not be captured on 2026-11-24. The randomiser blanks every stored summary
(`ai_summary.ai_response`), so no pupil on the screenshot site has one to show, and a new one needs
ADAM’s in-house assistant to answer the screenshot site. Ask the developer how to get a summary
written for a pupil with randomised comments, then capture it as a staff member with the
**View AI Summary** permission.

---

## Sandbox Sites — the banner (`docs/sandbox-sites.md`)

The page has no pictures. Add `sandbox-sites-01.png`: the **Sandbox** banner at the top of a staff
page, with enough of the page below it to show that it sits above ordinary content. Place it in
*Recognising a sandbox*, after the quoted banner text.

**The screenshot site is not a sandbox.** The banner shows only when the site's configuration sets
`env = sandbox` and `sandbox_source`. Do not set these on the screenshot site's own configuration
without the developer: `sandbox:prepare` deletes the contents of folders the configuration names,
and the banner prints the `sandbox_source` host, which must not be a real school's address. Ask for
a sandbox of the demonstration school, then capture it.

---

## Logging on as a Parent — the reset email (`docs/logging-on-to-adam-a-guide-for-parents.md`)

Issue 24 recaptured every other image on the page. `logging-on-to-adam-a-guide-for-parents-06.png`
still shows the old email from “Random High School”, in an old mail client.

The screenshot site cannot produce the email yet. The randomiser replaced the body of the
password reset email template with placeholder Latin, so the email that reaches Mailtrap has no
greeting, no text and no link. Restore the template first: open it in ADAM's email message editor
(the `family_passwordreset` message, and `family_password_new` for a parent without a password)
and click **Restore default**. Then request a link through **Parent Login → New
account? Forgotten password?** with ID number `123456789` (Dr Alec van der Merwe, family 2304), and
capture the email as it appears in Mailtrap. It must show the school name and a
`testing+…@adam.co.za` address only. The capture browser cannot reach Mailtrap, so this capture
needs a person.

---

## SA-SAMS Export — school profiles (`docs/sa-sams-export.md`)

Issue 95 added the *School Profiles* section with one picture of the form, and left one old picture
in place.

1. `sa-sams-export-08.png`: the **School Profiles** page (**Administration → Site Administration →
   Edit school profiles**), framed from the **Add a profile** link to the bottom of the table. Place
   it in *School Profiles*, after the paragraph that starts “The page lists every profile”. The data
   should show the default profile and one extra profile, such as a high school with Grade 8 to
   Grade 12.
2. `sa-sams-export-04.png`: the first page of the export. Recapture it: ADAM now shows the
   school-profiles advice above the date field (ADAM commit `4849b8a298`, in ADAM's `main`). Keep
   the same frame: the heading, the advice and the date field with **Next**.

**The screenshot site's data does not suit 1 yet.** Its grade range is 0 to 12 since 2026-11-30,
and the two seeded profiles with only out-of-range grades are deleted. The third,
Summerton Technical Institute #3, still holds Grade 0000, Grade 000 and Grade 00 (grades -3 to -1)
as well as Grade 0 to Grade 7, so the table shows those names. Ask the user whether to delete it or
give it Grade 0 to Grade 7 only, then add the high-school profile and capture.

## SA-SAMS Export — Information SA-SAMS Refused (`docs/sa-sams-export.md`)

`sa-sams-export-11.png`: the page shown after **Generate SA-SAMS Export** when SA-SAMS refused
something, framed from the **Download the SA-SAMS database** link down to the end of the list under
**Information SA-SAMS Refused**. Place it in *Information SA-SAMS Refused*, after the paragraph that
starts “Below the message is a list”. At least one entry should start with a learner's name and
Pupil ID.

This page appears only after a real conversion on ADAM EduTech's SA-SAMS conversion server, and
only once that server sends the explanations (issue 136, ADAM PR 710). The screenshot site must not
contact the conversion server, so this waits for a demonstration site that may, with a learner whose
information SA-SAMS will refuse.

## Report Verification — pictures of the connected screens (`docs/report-verification.md`)

Every report verification screen except **Check a Report** appears only when the school is connected
to verify.adam.co.za, and the screenshot site is not connected (its database copy has no
verification secret, and sandboxes never connect). Capture these once a connected demonstration
site exists, and place each in `docs/report-verification.md` where described.

### 1. `report-verification-02.png` — a verification page

A report's last page with the verification page, after the Grade 12 report of a published period.
Frame the whole A4 page. Place it after the bulleted list under **The Verification Page**.

### 2. `report-verification-03.png` — the Verification Page setting

The reporting period's grade tab, **Report Template** heading: **Report Template**, **Periods to
Display** and **Verification Page** set to **Yes**, with its help text. Place it under
**Switching the Verification Page On**, after the first paragraph.

### 3. `report-verification-04.png` — the report list with check counts

**Pupils → Pupil Administration → Pupil Info → academic records → Previous Reports**, for a pupil
whose report has been checked at least once: the row with “Checked N times, last on …” and the
**Issue a verification code** button. Place it under **Issuing a Verification Code**, before the
steps.

## Google Classroom — pictures of the connected screens (`docs/google-classroom.md`)

These screens show what ADAM read from, or changed in, Google Classroom, so they appear only when
the school is connected to a Google Workspace domain and syncing has started. The screenshot site is
not connected. Capture these once a demonstration site is connected to a test Google Workspace
domain, and replace each `<!-- screenshot: … -->` comment in `docs/google-classroom.md` with the
image.

### 1. `google-classroom-05.png` — the Google Workspace page after a sync

**Administration → Import & Export → Google Workspace**, as staff with **Manage Google Workspace
sync**, after syncing has started and at least one sync has run. Frame from the **Preview the sync**
and **Sync now** buttons down to the end of the **Problems** list: the **Last sync** heading with
its “Started …, completed.” line and a few rows of its Class / Change / Result table, and at least
one group under **Problems** (for example **Pupils without a Google address**). Place it at the
comment under **The Google Workspace page**.

### 2. `google-classroom-06.png` — the link preview

**Classes → Class Administration → My Google classes** as a teacher whose class is **Waiting for
you**, then **Use one of my Google classes**, choose a Google class the teacher owns, and **Next**.
The page is headed **Link “…” to …**. Frame the form: **Add** with a pupil or two, **Remove** with at
least one ticked student, **Keep**, **Teachers** with “The class teacher stays the owner.”, and the
**Link** button. Do not click **Link**. Place it at the comment under **Using one of your own Google
classes**, after the steps.

## Google Workspace mailing lists — the extra members page (`docs/google-workspace-mailing-lists.md`)

The page opens from a list under **Lists ADAM manages**, and ADAM has a list there only after a
sync has created or taken over a group in Google. The screenshot site is not connected to Google.
Capture this once a demonstration site is connected to a test Google Workspace domain and has
synced mailing lists, and replace the `<!-- screenshot: … -->` comment with the image.

### 1. `google-workspace-mailing-lists-03.png` — a list’s extra members

**Administration → Import & Export → Google Workspace**, then click a list’s address under **Lists
ADAM manages**. Add one member of staff as an extra member first, through **Add a member of staff**,
so that the table is not empty. Frame from the heading (the list’s address) down to the end of the
**Members ADAM put on the list** table, cut short after a few rows: **Extra members** with its text,
the **Add a member of staff** and **Add a pupil** buttons, the Name / Role / Remove table, and the
first rows of **Members ADAM put on the list**. Place it at the comment under **Extra members**.

## Document Repository — the upload form without Notify (`docs/document-repository.md`)

The **Notify** field left the Edit a File Upload form when document upload notifications moved to
Staff Alerts (phinor/adam, branch `claude/project-thread-misvza`). Recapture once that change is on
the screenshot site.

### 1. `document-repository-06.png` — the Edit a File Upload form

**Administration → Document Repository → Manage parent and pupil uploads**, edit the “Sports Tour to
Zimbabwe” upload (or any upload with two or three files). Frame the whole form, from the **Name**
field to the **Save File Upload** button, as the old image does. Then update its alt text, which
still lists the **Notify** field.

## Database Field Management — the list of input forms (`docs/database-field-management.md`)

### 1. `database-field-management-03.png` — needs recapturing

The page now has a **Create New External Form** link between the heading and the list. The picture
does not show it, although [Creating a new external form](docs/database-field-management.md#creating-a-new-external-form)
tells the reader to click on it at the top of the list.

As staff, open **Administration → Database Administration → Manage Input Forms**. Frame from the
**Manage Input Forms** heading to the last row of the list, with the link in view. The list must
hold only the eleven forms that ADAM ships with. Update the alt text to name the link.

---

## Pictures made out of date by the text corrections of 2026-11-18

The text of these pages was corrected against ADAM on 2026-11-18. The images below still show the
old screens. Recapture each on the screenshot site under the same file name.

- `online-agreements-01.png` (*Creating Online Agreements*): has no **Agreement is Rescindable** row.
  Choose an audience with “by” in its name, such as **Families (by Pupil Grade)**, so that its
  selection field shows as well.
- `roll-calls-13.png` (*Configuring Roll Calls*): the **Roll Call** heading on the **Attendance**
  tab now starts with **Cron interval (minutes)** and ends with **Reason to show for Leaves** and
  **Reason to show for Off Sport**. The image has none of the three.
- `goal-setting-01.png` (*Permissions required for Goal Setting*): says “privilege” where ADAM now
  says “permission”. Wait until ADAM corrects the **View academic goals** help text (ADAM's
  `TODO.md`, “Goal setting: every goal opens at 60, and smaller faults”), or the new image will show
  the misleading description.

## Pictures that still say “privilege”

ADAM says “permission” wherever it used to say “privilege” (issue 115). These images still show the
old wording. Recapture each on the screenshot site under the same file name.

- `sms-services-10.png` says **Edit Messaging Privileges** and “security group”. It needs a second
  messaging module, such as ZoomConnect, switched on in the site settings. Saving the site settings
  emails the administrators, so ask the user first. Its alt text must change with it.
- `staff-alerts-01.png` and `-03.png` match ADAM, which still says “privilege” on these screens. Wait
  until ADAM changes them (ADAM's `TODO.md`, “"Privilege" is still on some screens, and other wording
  faults”).
- In these, only the profile's section bar has the old word. Recapture each when its page is next
  worked on: `enrolment-process-08`, `-16` and `-20`, `year-end-functions-02`,
  `family-detail-updates-02`, `profile-overview-customisation-11`, `promotion-requirements-01`,
  `pupil-comments-03`, `pupil-information-07`, `tags-for-pupils-families-and-staff-04`, `-07` and
  `-08`, and `name-pronunciations-08`.

`goal-setting-01.png` is listed above.

---

## Pictures that disagree with their text, found on 2026-12-10

Found while writing alt text for every screenshot. In each case either the picture or the text is
wrong, and which one needs checking against ADAM. The alt text describes the picture as it is, so
change it with the picture.

- **Database Field Management:** `-05` and `-07` are icon crops with stray text, and the icon differs
  from the arrows in `-04`.
- **Document Repository:** `-06` has a **Required** column (Yes/No) where the text describes
  **Requirement** (Optional, Requested, Mandatory), and shows a different upload from the text's
  “Sports Tour to Zimbabwe” example.
- **Email Message Templates:** the text says “the four merge codes”; `-03` lists 12. `-01` has no
  **Reply-To Email Address** field.
- **Enrolment Process:** `-04`'s statuses do not match the text's defaults (Confirmed Enrolment,
  Alumnus (Active)/(Inactive), no Deceased, Applicant rather than Current Applicant). `-05` shows
  **Show Pupil on Family Portal** and a typo in ADAM itself: “Reson for Leaving School”.
- **Family Detail Updates:** `-04` has no **Courtesy email** control. `-08` heads fields **First
  Parent** rather than prefixing each. `-10` says “No automatic updates”; the option is **No forced
  updates**. `-11` shows **Log in with a passkey**; the text says **Confirm with a passkey**. `-05` is
  a 2018 email with the old `familyupdate.php` link.
- **Labels:** `-03`'s measurements are on the right, not the left; the page is titled **Edit Label
  Sizes**, the text says “Manage Label Sizes”.
- **Learning Support and Accommodations:** `-09` shows the old Site Settings tabs. `-06` has a red
  arrow drawn on it, which its alt text mentions.
- **Mark Book Administration:** `-06` and `-09` show **Create assessment** where the text says
  “Next”. `-08` copies from the teacher's own class with **Link** chosen, which the text says never
  happens. `-15` repeats the `-10`/`-13` crop and has no Examinations section. `-29` shows an existing
  assessment where the text describes a new one.
- **Medical Module:** `-02` and `-06` say **Add new Medical Examination Type/Metric**; the text says
  **Add**. `-03`'s help text says staff instructions appear on the form, which the page's warning
  denies. `-07` says **Options for Choice**.
- **Moodle Integration:** `-02` sets the course category to “Academic”; the running example says
  “Subject Resources”.
- **Online Applications:** `-01` lists five email templates; the text lists eight.
- **Online Applications (parents' guide):** `-04` shows the error below the fields; the text says
  above the form.
- **Parent and Pupil Portal:** `-04` is the old Parent Login page, without passkeys.
- **Psychometric Testing:** `-01` to `-11` are an older interface: `-03` says **Add new Psychometric
  Assessment**, `-06` lacks **Comment** and **Report**, `-10` shows every pupil as “0 years 7 months”,
  `-11` is titled **Edit Evaluation Results**.
- **Pupil Comments:** `-03` is headed **Student Comments**.
- **Pupil Information:** `-02`'s button is **Add these pupils to the family**.
- **Records and Points Administration:** `-03` describes an **Options** points type the text omits;
  `-04` has no **Qty** column.
- **Report Comments:** `-03`, `-17`, `-18`, `-19` say **General Syllabus Comment**.
- **Reporting Period Administration:** `-05` shows a term with no year, which the text says is now
  always shown.
- **Result and Aggregate Audit:** `-02` shows a pull of −2.67 in red; the text says red means 5 marks
  or more.
- **Roll Calls:** `-17` says **Roll Call Finish Time** (text: End Time); `-19`'s key shows Absent as a
  red dotted circle (text: a red cross).
- **SA-SAMS Export:** `-03` shows the Administration menu where the text expects the validation
  report.
- **SMS Services:** `-06` has no API token or **Regenerate** button; `-07`, `-08`, `-10` list no
  SMSGuys.
- **Staff Information:** `-11` has no name card or **Skip for now**, unlike `-23` and the text.
- **Staff Photographs:** `-05`, `-06` and `-09` are pupil screens, and the text says “pupil” in two
  places. The page also says a repository upload does not change the photo; Pupil Photographs says it
  does.
- **Subjects:** `-07` has 13 language fields; the text says eleven official languages.
- **Third Party Integration:** `-02` has no **Ed-Admin Grade Definitions** field.
- **Timetable Module:** `-19` has a date filled in; the text says one is yet to be chosen. `-13` says
  “N lessons assigned”, not classes.
- **Two-Factor Authentication for Administrators:** `two-factor-authentication-11` shows the old
  **Window** setting, not **Time Drift**; `-01`'s **Last Signed In** column is not mentioned.
- **Old styling only**, no contradiction found: Configuring Logins `-07`, Deleting Information `-01`,
  Enrolment Process `-13`, `-18`, `-19`, Mail Logging `-02`, Mark Book Administration `-20`, `-22` to
  `-30`, Medical Module `-01`, Records and Points `-07`, Reporting Period Administration `-01`, `-11`
  to `-16`, Staff Information `-08`, `-13`, `-14`, Subjects `-01`, Aggregated Results `-04`.

---

## Text faults found on 2026-12-10

Found while writing the glossary and fixing “see above” references. Check each against ADAM first.

- **Grades:** `grade-settings.md` says -3 to 12; `api-reporting.md` says -3 to 13 (Post Matric).
  Checked 2026-12-14: the **Starting Grade** and **Finishing Grade** settings offer -5 to 25, and
  ADAM's code names no grade 13. Ask development what the range and grade 13 should be.
- **References with no target**, left as they were: “the Active Directory/LDAP authentication
  mentioned above” (`moodle-integration.md`), “the actions in the Active section”
  (`family-detail-updates.md`), “categories (see above)” (`database-field-management.md`), and “The
  screen that follows shows some commonly used shortcuts” with no picture (`pupil-information.md`).

---

# Missing Written Content

## Connected apps — a page for schools, parents and pupils

`docs/api-connected-apps.md` is for developers. Nothing explains connected apps to the people who use
them. Write a page that covers the **Allow AI agents and apps to connect (OAuth)** site setting, the
**Connect apps and AI agents** permission, the approval page, and the portal's **Connected apps** page
with **Revoke**. Include screenshots.

## Parent and Pupil Portal — Today's Birthdays (`docs/parent-and-pupil-portal.md`)

The new **Today's Birthdays** section is written but has no images. It needed three: the permission,
the settings, and the result as a parent actually sees it. The permission is captured; the settings
and the parent's-eye view remain. The feature is off by default on the demonstration school, so each
capture needs setting up first.

Image 1 was captured against the **Full Access** pupil login group, chosen because it was the only
login group with any pupils assigned. Use the same group for images 2 and 3 — item 3 needs a parent
login, so keeping the group consistent across all three matters.

Grant **View birthdays** to the login group that the demonstration families use, and set
**Birthdays visible in the portal** to **All pupils in the school** before capturing — at the
default class scope, a demonstration login will usually see nobody and the section will not render
at all.

### 2. `parent-and-pupil-portal-11.png` — the list as a parent sees it

**Families → Security → Login as a family** for a demonstration family with more than one child, so
that the birthday card can be seen sitting *below* the children's cards — that placement is the
point of the image and is easy to lose by cropping too tightly. Frame the foot of the portal front
page: the last child's card, the **Family** and **Security** menu, and the **Today's Birthdays**
card. Photographs off and names abbreviated, matching the defaults in image 2.

**Blocked on demonstration data, and this is the setup it needs first.** No family on the
demonstration school currently satisfies the brief. `pupil_login_privileges` puts only three pupils in
the **Full Access** group, and just one of them, **Riley Anderson** (pupil 4753, family 1902), is a
current pupil — an only child. Every other family, including the two-child families, gets *"your
profile has not been granted access to any pupil information"* on logging in, so there are no
children's cards for the birthday card to sit below.

Pick a family with two current children — **de Villiers** (family 3090: Owen and Sheryl) is one — and
put **both** children into the **Full Access** pupil login group, so the portal renders two cards.
Keep to Full Access, so all three birthday images stay on one group.

The settings side is already done and needs no repeating: **Birthdays visible in the portal** is
**All pupils in the school**, photographs are **No**, names are **First name and surname initial**.
Two pupils genuinely have a birthday today, so no date of birth needs moving — but note that the two
with birthdays are **Yasmin Butcher** and **Coral Till**, in other families, which is exactly why the
school-wide scope matters for this image.

## Document Repository API Permissions — the category grid (`docs/api-access-to-adam.md`)

Recapture `api-access-to-adam-07.png` when ADAM indents subcategories in the grid (ADAM's `TODO.md`,
“Document Repository API permissions: subcategories are not indented”), and remove the sentence that
says the grid does not indent them. The setup is in
`docs/assets/screenshots/api-access-to-adam/captures.yml`.

---

## Promotion Requirements History — the requirements in force (`docs/promotion-requirements.md`)

Waits for ADAM to name DBE subjects correctly in the history (ADAM's `TODO.md`, “Promotion
requirements: the history names the wrong DBE subjects, and two defaults miss two subjects”).

### `promotion-requirements-16.png` — the requirements in force at the end of a period

**Administration → Academic Administration → Edit promotion requirements → History of changes**,
choose a reporting period whose last day is on or after the start of the history, and click on
**Show requirements in force**. Frame the period list and button, the “In force at the end of …”
heading, the paragraph under it, and the first decision with its result, grades and rule lines.
Check that the rule lines name the same subjects as the decision’s rule editor. Place it in
`docs/promotion-requirements.md` under **The requirements in force at the end of a reporting
period**, after the numbered steps.
