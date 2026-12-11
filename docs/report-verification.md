---
description: How universities and schools check an ADAM report at verify.adam.co.za, and how to add the verification page and issue verification codes.
---

# Report Verification

A university or high school that receives one of your pupils’ reports can check that your school issued it and that it has not been changed. The check is made at **verify.adam.co.za**, which asks your school’s ADAM for the answer. ADAM can also add a verification page to the end of each report. The page carries a code that the person checking the report enters at verify.adam.co.za.

Report verification works only once ADAM has connected your school to verify.adam.co.za. Until then, the **Verification Page** setting, the check counts and the **Issue a verification code** button do not appear (see [Switching the Verification Page On](#switching-the-verification-page-on), [How Often a Report Has Been Checked](#how-often-a-report-has-been-checked) and [Issuing a Verification Code](#issuing-a-verification-code)). Ask the ADAM Helpdesk to connect your school.

## How a Report Is Checked

ADAM keeps an archived copy of each pupil’s report in the [Document Repository](document-repository.md#document-repository) (see [Refreshing Archived Reports](report-publishing.md#refreshing-archived-reports)). Each time it stores a report, ADAM records a verification code for it and a fingerprint of the file. A [custom report](report-publishing.md#creating-custom-reports-for-individuals) that you upload for a pupil is recorded in the same way.

At verify.adam.co.za there are two ways to check a report:

-   **Upload a PDF.** This is best for a report received by email or download. The site says whether the file is identical to the one the school issued.
-   **Enter a code.** This is best for a printed or scanned report. The site shows the school’s original so that the person checking can compare it with their copy.

The site always tells people to type verify.adam.co.za themselves: “Always type verify.adam.co.za yourself. Never follow a link or QR code to it.” Give the same advice to anyone who asks.

ADAM confirms nothing about a report before the reporting period’s publish date. Until then, a check says only that the report has not been released yet. It gives no pupil, grade or period.

### What a Check Can Show

-   **Genuine.** The report is the one the school issued, and it is the current version. When a PDF is uploaded, the check also says whether the file is unchanged.
-   **Replaced.** The report is genuine, but the school replaced it with a later version on the date shown. This happens when a published report is refreshed after a correction (see [Refreshing Archived Reports](report-publishing.md#refreshing-archived-reports)). Marks or comments may differ between the two versions.
-   **Not the file the school issued.** The code belongs to a genuine report, but the uploaded file is different. Someone may have changed it, or it was saved again in another program.
-   **Can no longer be confirmed.** The school withdrew the report, or its file has changed since it was issued. This is the answer after you [delete a pupil’s report](report-publishing.md#deleting-a-pupils-report).
-   **Not released.** The reporting period’s publish date has not passed.

### Report Files

Report PDFs are not password-protected. A parent or pupil who downloads one report gets exactly the file that ADAM stored, and that is the file that verifies when it is uploaded. Any change to the file, even saving it again in another program, means that it no longer matches. A parent or pupil who has to send a report to a university should send the file as downloaded.

Only the full report is stored. If you print or email reports with some **Sections** left out, or with more than one report on a page, ADAM prints or sends that copy but does not store it as the pupil’s report. The copy on the portal stays the full report.

## The Verification Page

The verification page is one extra A4 page at the end of a report. It is headed “Check that this report is genuine” and shows:

-   the report’s **Verification code**, with “Check it at verify.adam.co.za”;
-   the safety line “Always type verify.adam.co.za yourself. Never follow a link or QR code to it.”;
-   the details of the report: **School**, **Pupil**, **Grade**, **Report**, **Issued**, and the number of **Pages** before the verification page;
-   the two ways to check, **Upload a PDF** and **Enter a code**; and
-   a note asking parents and pupils to keep the page with the report when they send it to a university or school.

Without the page, a report can still be checked by uploading the PDF, or with a code that you [issue from the pupil’s report list](#issuing-a-verification-code). The page saves that step.

Switch the page on for the reports that pupils use in applications, for example the reports of Grades 7, 11 and 12.

### Switching the Verification Page On

Open the reporting period (see [Editing a Reporting Period](reporting-period-administration.md#editing-a-reporting-period)) and click on the grade’s tab. Under the **Report Template** heading, set **Verification Page** to **Yes**, and save. The default is **No**.

Each grade has its own setting. Copying a reporting period copies the setting with the rest of the grade’s settings.

The setting applies to reports when ADAM generates them:

-   Before the publish date, ADAM generates a report again each time it is printed or emailed, so the reports gain or lose the page then.
-   After the publish date, ADAM uses the archived copy. A report that ADAM has already stored keeps the file it has. To add the page to it, [refresh the archived copy](report-publishing.md#refreshing-archived-reports). The refreshed report is a new version, so a check of the earlier version shows it as replaced.

### Templates That Cannot Take the Page

Booklet templates cannot take the page, and neither can most older templates. When the grade’s template is one of these, the text beside **Verification Page** says: “Reports from this template carry no verification page. They can be verified by upload, or with a code issued from the pupil’s report list.” ADAM can enable the page for an older template once it has checked that template. Ask the ADAM Helpdesk.

## Issuing a Verification Code

A university may hold a printed report that has no verification page, and ask the school for its code. To give it the code:

1.  Open the pupil’s profile (**Pupils → Pupil Administration → Pupil Info**) and click **academic records**.
2.  Under **Previous Reports**, find the report and click **Issue a verification code**.
3.  ADAM shows the **Report Verification Code** page with the code. Pass the code to the person who asked for it, and tell them to enter it at verify.adam.co.za.

ADAM records who issued each code.

The button appears only once the reporting period is published. If ADAM can no longer confirm the report, because it was withdrawn or its file has changed, the page says so instead of showing a code.

## How Often a Report Has Been Checked

Under **Previous Reports**, each report shows how often people outside the school have checked it, for example “Checked 2 times, last on 3 Feb 2027”, or “Not checked yet”. Anyone who can see the pupil’s report list sees these counts. The list never shows the code itself.

## Checking a Report Yourself

The **Check a Report** page runs the same check as verify.adam.co.za, for example to answer a telephone query. Enter the **Verification code**, or choose the **PDF file**, and click **Check**. A check made here is not counted as a check by an outside party.

![The Check a Report page, with a Verification code field, a PDF file field with a Choose file button, and a Check button](assets/screenshots/report-verification/report-verification-01.png)

ADAM shows the answer above the form. If you may see the pupil’s academic records, it also shows the school, pupil, grade, report and issue date, and a link to **Open the pupil’s current report**. Otherwise it shows the answer alone.

The **Check a Report** page has no menu entry yet. Ask the ADAM Helpdesk for its address.

## Who Can Use Report Verification

Issuing codes and using the **Check a Report** page need the **Issue Report Verification Codes** permission. It is on the **Reporting** tab under the **Report Verification** heading when [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group). Issuing a code for a pupil also needs permission to see that pupil’s academic records.

Parents and pupils see the verification page on their reports when the school switches it on.
