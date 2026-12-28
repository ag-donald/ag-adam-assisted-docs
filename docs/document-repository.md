---
description: How to set up Document Repository categories and permissions in ADAM, collect and approve parent uploads, and upload or delete documents in bulk.
---

# Document Repository

https://www.youtube.com/watch?v=v-7J2HtRrQY

The Document Repository is an online file storage utility that can store files against pupil, staff or family profiles. This makes finding information easier.

## Document Repository Location

To begin with, ADAM needs a location in which to save files on the actual server. A folder needs to be created on the server and configured in the [site settings](changing-site-settings.md#changing-site-settings).

> [!WARNING]
> Please ensure that this folder is not a sub-folder of the web-root. If it is, then files can be accessed without necessarily following the correct permissions.

## Categories

ADAM allows you to create multiple categories in which to save your documents.

> [!NOTE]
> Two categories behave differently from the rest. Photographs placed in the **Photographs** category become a pupil’s or staff member’s display picture, and audio placed in the **Name Pronunciation** category is played from their name card. The **Name Pronunciation** categories are also the one place in the repository where a permission granted elsewhere carries weight: a staff member holding **Manage Name Pronunciations** may delete from them even without category access, because rejecting a recording has to destroy it. See [Name Pronunciations](name-pronunciations.md#name-pronunciations).

To edit the categories, click on the “**Administration**” tab, and under the “**Document Repository**” heading, click on “**Edit Document Repository categories**”.

### Adding a New Category

To add a new category, click on the “Add new document category” at the top of the screen.

Simply enter the name of the category, a description and then the parent category. The parent category (staff, pupils or families) cannot be changed later, although the category can be moved around within those three areas.

You can also choose when ADAM should [delete the documents of people who have left](#deleting-documents-of-people-who-have-left). A new category starts at **Never**.

### Editing a Category

You can edit both your own categories and the built-in ones. Editing a category allows you to change its name, its parent (within its existing group of staff, pupils or family) and the time after which ADAM deletes the documents of people who have left. The built-in categories cannot be deleted, because ADAM needs them.

### Deleting Documents of People Who Have Left

Each category has a choice called **Delete documents of people who have left**. When the chosen time has passed since somebody left, ADAM deletes their documents in that category. This applies to past pupils, withdrawn applicants and past staff members. The times run from **Within 48 hours** to **Five years**. Every category starts at **Never**, so nothing is deleted until you choose a time.

> [!WARNING]
> Check how long your school must keep each kind of document before you choose a time. What ADAM deletes cannot be brought back.

To choose a time, click on the edit option next to the category, make your choice and save it. ADAM then says how many documents are already past that time and will start to be deleted that night. The **Deleted after people leave** column in the list of categories shows the choice for each one.

-   The time counts from the date that the person left, not from the date of the document. For a pupil or applicant, this is the date of their current registration status. Documents of somebody without such a date are not deleted.
-   A document that also belongs to somebody else, such as a sibling who is still at the school, stays with that person. ADAM deletes it only when nobody else has it.
-   The choice applies to every kind of document in the category, including archived reports, photographs and name recordings.
-   A subcategory does not take over the choice of the category above it. Choose a time for each one.
-   Documents of families and site documents are not deleted.
-   ADAM deletes up to 100 documents at a time, so a large number takes several runs.

ADAM can also clear the personal information in the records of people who have left. See [Clearing personal information](database-field-management.md#clearing-personal-information).

### Deleting a Category

The “delete” option next to the custom categories allows you to delete a category. However, it will not delete the files. When you delete a category, ADAM will move all the files within that category to a category that you specify when you delete it.

## Pupil and Family Permissions

If you allow parent and pupil access to the Document Repository through the Parent and Pupil Portals, then you can control which categories they can see. Note that parents are not able to upload information into the repository or delete anything from it – only access information, and only from the categories that you give access to.

[Allowing parents to upload documents](#parent-uploads-into-the-document-repository) to the document repository is handled separately to this and parents do not need specific permissions granted here in order to upload a document.

Even if you do give access to categories, parents still won’t get access to the Document Repository until they are given the permission to actually [see the Document Repository in the portal](security-administration-for-families-and-pupils.md#security-administration-for-families-and-pupils).

To edit the permissions, click on the “**Administration**” tab, and under the “**Document Repository**” heading, click on “**Edit family and pupil permissions to the Document Repository**”.

![The Document Category Permissions for Families table, listing family and pupil categories with their permission groups and a change link, and the Reports category marked in red with a warning sign](assets/screenshots/document-repository/document-repository-02.png)

Note, carefully, the warning messages that ADAM shows for certain categories (such as the “Reports” category in the image above). Some categories are used internally by ADAM and can store temporary documents. In the case of reports, for example, each time a report is generated, a copy is stored in the archive. This copy is continually updated until the report is published. If you allow parent access to this category, they will be able to see draft copies of the reports *before* the reports are published.

Click on the “change” option to adjust the permissions for that category:

![The Edit Category Permissions for Families page for the Timetable category, with Family and Pupil tick boxes for each permission group and the Save permissions button](assets/screenshots/document-repository/document-repository-03.png)

When done, click on the **Save permissions** button.

If you change the permissions for one of the categories that ADAM uses internally, ADAM shows the following warning:

![The Edit Category Permissions for Families page for the Reports category, with the warning Stop what you’re doing and read this carefully, advising against parent and pupil access](assets/screenshots/document-repository/document-repository-04.png)

Unlike the [staff permissions](security-administration-for-staff.md#security-administration-for-staff), we now are simply controlling whether the categories can be seen by families or pupils. Parents and pupils can only ever get read-only access from this screen.

## Parent Uploads into the Document Repository

ADAM can allow parents, and potentially pupils, to upload documents to ADAM for potential inclusion into the Document Repository. All files that are uploaded by parents or pupils are not directly loaded into the document repository and must first be approved by either the site administrator or a staff member with appropriate permissions to do so before the document is available.

### Creating Upload Spaces

ADAM allows you to create a number of different upload spaces and, within each of these, specify a number of files, with descriptions, for parents to upload. Uploads on the family and pupil portal are optional and cannot be forced. In an online application, a document can be made **Requested** or **Mandatory** instead, as described below.

Navigate to **Administration → Document Repository → Manage parent and pupil uploads**.

![The Manage File Uploads page, with an arrow pointing to the Add a new upload link above a table of uploads showing each one’s Audience, number of Files and edit or delete actions](assets/screenshots/document-repository/document-repository-05.png)

Click on “**add a new upload**” to begin. Consider the example here where a file upload slot is being created to gather documents for a “Sports Tour to Zimbabwe”. You might want to create an upload space for “Admissions Documents”. Note that we are not specifying yet which documents need to be uploaded. This comes next.

![The Edit a File Upload form, with the Name, Description, Audience and Notify fields and a Files table of Name, Description, Max Size, Category, Required and Accepted Types, plus Add a new file and Save File Upload](assets/screenshots/document-repository/document-repository-06.png)

Please take note: The “audience” allows us to focus these upload forms to families or pupils who are either applicants to the school or are current pupils.

The audience selects **who** an upload is shown to, based on a person's admissions status: **Applicant** uploads are shown to applicants, and **Current** uploads to current pupils and families.

**Applicant** uploads do double duty. They are presented to parents as a step within the [online application](online-applications.md#collecting-supporting-documents-during-the-application) itself; documents uploaded there are staged against the application and filed automatically into the document repository when it is approved, *without* passing through the approval step described in [Approving Documents](#approving-documents). The *same* upload definitions are also shown in the portal to anyone already in the database whose status is still at the applicant stage — for example, an applicant who has been approved but not yet enrolled — and documents that they upload through the portal **do** go through that approval step. Likewise, **Current** uploads are shown in the portal to current pupils and families.

In other words, only documents collected *during an online application* are filed automatically when the application is approved. Everything uploaded through the portal — whatever the audience — must be [approved by a staff member](#approving-documents) before it appears in the document repository.

Note also, that the audience choice (pupils vs families) will dictate which of the [document repository categories](#categories) you can choose from. Choosing a “Family” audience and a “Pupil” category will result in the documents being uploaded to the “Unfiled” category in the “Family” section of the document repository. The same is true if a “Pupil” audience is selected, but a family category is chosen.

Documents will *not* appear in the document repository until they have been approved by a staff member with the permission to approve them. Who is told that new documents are waiting is set on the **Staff Alerts** page: see [Document Uploads](staff-alerts.md#document-uploads). A new upload is reported by a document upload alert that chooses no uploads, or by one you add it to.

You can add more upload slots by clicking on the “**add a new file**” at the bottom. You can remove existing slots by clicking on the “**bin**” next to the row.

The “Max Size” column specifies how large the file may be in megabytes. The size here may vary depending on what sort of documents you are asking parents to upload.

The **Requirement** column lets you choose how strongly each document is enforced. This only has an effect for uploads whose audience is set to **Applicant**, where the choice controls what happens when those documents are [collected during the online application](online-applications.md#collecting-supporting-documents-during-the-application). There are three options:

-   **Optional** — nothing is shown to the applicant about this document, and it is never enforced.
-   **Requested** — the applicant sees a **Requested** badge next to the document, and is warned if they try to move on without uploading it. They can still submit the application without it.
-   **Mandatory** — the applicant sees a red **Required** badge, and cannot submit the application until the document has been uploaded. The final review step withholds the submit button and lists what is still missing, and ADAM also refuses the submission on the server if it is somehow bypassed.

None of this affects an upload anywhere outside the online application — uploads made through the [Parent and Pupil Portal](parent-and-pupil-portal.md#parent-and-pupil-portal) are never blocked by the Requirement setting.

> [!WARNING]
> If your school upgraded from an earlier version of ADAM, every slot that was previously marked "Required" has been carried forward as **Requested**, not **Mandatory**. Nothing about how applications are enforced has changed on its own — if you want ADAM to actually stop an application being submitted without a document, you need to open the upload and change the relevant slot to **Mandatory** yourself.

> [!NOTE]
> Setting a slot to **Mandatory** means an application that is missing that document simply cannot be submitted — it stays incomplete rather than arriving at your school in an incomplete state. Incomplete applications are covered by the [reminder emails](online-applications.md#online-application-reminder-emails) already sent to parents, but if they are never completed, they will eventually expire and be removed. If you mark a lot of slots as Mandatory, expect more applications to expire unsubmitted and fewer to reach you. That may well be the outcome you want — just make the choice deliberately, rather than by marking everything Mandatory without thinking through the trade-off.

The **Accepted Types** column controls which kinds of file a parent or applicant may upload into that slot. Tick one or more of the file types on offer — **PDF document**, **JPEG image**, **PNG image**, **GIF image**, **Word document**, **Excel spreadsheet**, **CSV file** and **Plain text**. A parent is only able to upload a file whose type you have ticked here, and the accepted types are shown to them alongside the slot (see [Instructions for Parents](#instructions-for-parents) below). Each slot must have at least one type ticked. If you leave a slot with nothing ticked, ADAM will refuse to save the whole upload and ask you to choose at least one accepted file type for that slot.

Once you are done, click on the **Save File Upload** button.

Look carefully at the example above. Within the one file upload section, we are asking for three documents. This allows parents to see the different upload sections and easily differentiate between them. These details, with some others already existing on the system, may look like this on the parent portal:

![The Upload Documents page in the parent portal, showing two upload boxes, Doctor’s Note for Absentees and Sports Tour to Zimbabwe, each with a Choose file button per document and an Upload documents button](assets/screenshots/document-repository/document-repository-07.png)

### Instructions for Parents

Parents see each upload space as a box on an **Upload Documents for …** page in the portal, reached from **Upload pupil documents** on each child’s card or **Upload family documents** under the **Family** heading. Pupils with their own login see **Upload pupil documents** on their own card. They choose a file for each document and click the upload button for that box; each upload then waits for [approval](#approving-documents).

Beneath each document, ADAM shows the file types that may be uploaded into that slot — for example *Accepted: PDF document, JPEG image*. These are the accepted types you ticked when [creating the upload space](#creating-upload-spaces). Where a slot has not had any file types configured, ADAM shows *Accepted: no file types configured* instead, and nothing can be uploaded until you tick at least one type.

Step-by-step instructions written for parents and pupils, including the messages they see when a file is the wrong type or too large, are in [Uploading Documents: A Guide for Parents and Pupils](uploading-documents-a-guide-for-parents-and-pupils.md#uploading-documents-a-guide-for-parents-and-pupils). You can send this link to parents.

### Approving Documents

The staff who receive the [document upload alert](staff-alerts.md#document-uploads) are told when new documents have been uploaded and need approval.

To begin the approval process, navigate to **Administration → Document Repository → Approve parent and pupil uploads**.

You may be asked to choose a particular section, particularly if there have been files from multiple sections being uploaded.

![The Approve File Uploads page for the Sports Tour to Zimbabwe upload, with a virus warning and a table of Person, Document, File Name and Uploaded, and the reject and accept options circled](assets/screenshots/document-repository/document-repository-13.png)

Click on a **File Name** to download it and view it.

Once you have made a decision, you can then click on the **reject** or **accept** option next to the file. If you accept it, the document will automatically appear in the appropriate category within the document repository.

If you choose to reject the upload, be aware that it will be deleted with no way of recovering it.

> [!WARNING]
> Note that ADAM makes no attempt to scan any uploaded files for viruses and provides no warranty that the uploaded files will be safe to open. Please ensure that staff who are responsible for approving document uploads are well-versed in the appropriate computer security protocols to follow, and that their computers are equipped with up-to-date antivirus scanners.

## Staff Permissions

https://www.youtube.com/watch?v=5qafEwcPXLg

You can customise the access to the Document Repository based on the staff security groups.

To edit the permissions, click on the “**Administration**” tab, and under the “**Document Repository**” heading, click on “**Edit staff permissions**”.

The different categories are listed and, next to each, the staff groups that have permissions for it. Each group is followed by a three-character code. The characters stand for reading, adding and deleting, in that order:

-   R – the group has permission to read and view the files.
-   A – the group has permission to add files to that category.
-   D – the group has permission to delete files from that category.
-   A dash (-) – the group does not have that permission.

A lower-case letter is a limited permission. In a pupil category, “t” means that staff may read the files of pupils they teach, and “d” means that they may read the files of pupils in their own register class (the class in your school’s default subject). In a staff category, “o” means that staff may read, add or delete only their own files.

Next to each category is a “change” option. Click on this option to change the permissions for that category.

In the **Staff Group** column, find the group. Next to it, choose an option in the **Read Documents**, **Add Documents** and **Delete Documents** drop-down lists.

Click on the “Save permissions” button at the bottom to save these changes. The permission category table should now reflect these new permissions.

### File Types Staff May Upload

A site setting controls which file types staff are allowed to upload into the document repository. Navigate to **Administration → Site Administration → Edit site settings**, open the **Documents** category and find the **Document Repository Staff Allowed Filetypes** setting in the **Storage** section. It holds a comma-separated list of file extensions (by default `pdf,jpg,jpeg,png,gif,doc,docx,xls,xlsx,csv,txt`) that staff may upload.

If you upload one or more documents whose type is not on this list, ADAM skips those files and shows a warning that names them and lists the accepted types, so that nothing disappears without explanation — for example *These files were not uploaded because their type is not allowed: notes.key. Accepted types: PDF document, JPEG image, …*

This staff allow-list is separate from the per-slot accepted types you set for parent and applicant uploads (see [Creating Upload Spaces](#creating-upload-spaces)). The **Document Repository Banned Filetypes** setting alongside it always applies as a final backstop, regardless of what is allowed.

## API Token Permissions

Another program can read, add, change and delete documents through ADAM’s API, using an API token. Which categories a token may use,
and what it may do in each, is set separately from the [staff permissions](#staff-permissions). Staff with the **Assign API tokens** permission can set it:
navigate to **Administration → Document
Repository → Edit API token permissions**. See [Document Category Permissions](api-access-to-adam.md#document-category-permissions).

## Uploading Documents in Bulk

Pupil and staff documents can be uploaded in bulk to the document repository.

To upload one document per person and email each person their own document, use [Email Personal Documents](email-personal-documents.md#email-personal-documents) instead. It files the documents in the Document Repository when it emails them.

### Naming of Documents

ADAM matches each document to a pupil or staff member by its file name. The upload page lists these rules:

-   The person’s name can be anywhere in the file name, with other words around it and in any order. For example, `Term 3 report Mokoena Thabo 9B.pdf` is matched to Thabo Mokoena. The name is not case sensitive.
-   An admin number, username or ID number on its own also matches. For example, `12345.pdf`.
-   You can upload a ZIP file of documents. Each document in it is matched by its own file name.
-   Anything ADAM is unsure of is shown for checking before anything is saved.

You can mix these in one upload. [How ADAM Matches a Name](matching-uploads-to-people.md#how-adam-matches-a-name) gives the full rules.

Documents can only be uploaded for current staff and pupils.

### Uploading the Documents

Navigate to **Pupils → Document Repository → Upload documents in bulk** or to **Staff → Document Repository → Upload documents in bulk**. Both options take you to the same screen with the same set of options.

![The Upload Documents to the Document Repository page, listing the file-name matching rules and upload limits above the Document Repository Category, Description and Choose Documents fields](assets/screenshots/document-repository/document-repository-15.png)

Take special note of the limitations with regards to uploading files. These are server specific and so yours may well be different to the limits shown in the diagram above. A ZIP file counts as one file against these limits.

-   Choose the appropriate **Document Repository Category** to upload the documents into. The category decides who the documents are matched against. If you choose a pupil category, ADAM matches the documents against current pupils. If you choose a staff category, ADAM matches them against current staff.
-   Add in a **Description** for the documents. This description is important because all your documents are currently named to identify which pupil they belong to and so it will not be apparent what their content is.
-   Finally, use the **Choose Documents** button to select the files that you wish to upload. You can select multiple files, subject to the limits set on your server.

Click on the **Upload Documents** button. ADAM does not save anything yet. If some files are of a type ADAM does not accept, ADAM leaves them out and names them in a warning that starts “These files were not uploaded, because ADAM does not accept their type or could not read them”. If none of the files can be used, ADAM returns you to the form.

ADAM then shows the review page, “Upload documents to the Document Repository”. Check the matches there, choose a person for each row that needs one or tick **Ignore**, and click **Confirm**. [Matching Uploads to People](matching-uploads-to-people.md#the-review-page) describes the review page.

After you confirm, ADAM saves the documents and shows a **Bulk Upload Results** page. A short summary line at the top counts the outcomes (for example *8 uploaded, 1 ignored.*), followed by a table with a row for each file you uploaded:

-   **File** — the name of the file you uploaded.
-   **Person** — the pupil or staff member the document was saved for. For a current pupil, the grade and class are shown in brackets. A dash (—) appears for a file you ignored.
-   **Status** — the outcome for that file: **Uploaded**, **Ignored** or **Upload failed**. A failed file also shows the reason.

![The Bulk Upload Results page, with the summary 7 uploaded, 1 ignored and a table of File, Person and Status, showing Uploaded or Ignored for each file and Upload more documents links](assets/screenshots/document-repository/document-repository-16.png)

An **Upload more documents** link appears above and below the table so that you can start another upload straight away.

> [!NOTE]
> Only you can see the results of your upload, and only for one day after you confirm it. After that, the page is gone.

### Troubleshooting Failed Matches

The review page shows every file that ADAM could not match with certainty, so you can choose the person yourself before anything is saved. When you correct a file name that ADAM could not match, ADAM remembers your choice and matches the same file name next time. See [Remembered Matches](matching-uploads-to-people.md#remembered-matches).

If ADAM finds nobody, or the wrong people, for many files, check these causes:

-   You chose the wrong category. If you are uploading staff documents, you must choose a staff category, and if you are uploading pupil documents, you must choose a pupil category. ADAM will specifically look at the category to decide which people to check the documents against.
-   The document name has a spelling mistake.
-   The document uses a nickname or other variation of the name. ADAM matches the first name or the full first names as they are stored in ADAM.
-   The pupil is not a currently registered pupil or the staff member is not an active member of staff. ADAM won’t allow bulk uploading for people who are not currently enrolled or engaged in the school.

## Removing Documents

Documents can either be removed individually or in bulk. To remove an individual document, navigate to the Document Repository of the person concerned and click on the **delete** option next to the file that you would like removed:

![A category in a person’s Document Repository listing files with Filename, Info and Actions columns, with the delete option next to one file circled](assets/screenshots/document-repository/document-repository-17.png)

### Removing Documents in Bulk

To remove many documents at once, ADAM provides a tool to do this. Navigate to **Administration → Document Repository → Delete documents in bulk**.

![The Delete Documents from the Document Repository page, with the Email Attachments category chosen, a Start Time and End Time, and the Next button](assets/screenshots/document-repository/document-repository-18.png)

Choose the category to delete documents from (in the example above, we are deleting documents from the “Email Attachments” category - a category that ADAM uses to store files that are sent via the Messaging Centre).

Choose a “Start” and “End” time - only documents that were uploaded or created during this time window will be deleted.

Click on the **Next** button to continue.

ADAM will now create a ZIP backup of these files which you can download for backup purposes.

> [!WARNING]
> Note that if you do not download this ZIP file and continue with the deletion, you will not be able to access these files since ADAM will delete them permanently from its storage.

ADAM will also show a list of the files that will be deleted. Scroll to the bottom of the page and click on **Delete these files permanently…**

> [!WARNING]
> If ADAM is unable to generate the ZIP backup - perhaps because there are too many files or the files are too big - then you will need to select a smaller date range to delete.

Once the files are deleted, ADAM will confirm the number of files that were removed.

### Deleting Unlinked Files

ADAM links every file in the document repository to either a pupil, a family or a staff member. Occasionally, if one of these data entries is deleted, it can result in there being “orphaned” files in the Document Repository. Navigate to **Administration → Document Repository → Delete unlinked documents**.

![The Clean Orphaned Documents page, showing how many unlinked documents were found, a Download these files link, a data-loss warning and the Remove these files button](assets/screenshots/document-repository/document-repository-21.png)

ADAM will show you a list of these documents and invite you to download a ZIP copy of them for backup purposes. If you do not download them here, ADAM will delete them permanently and they will not be recoverable.

Click on the **Remove these files** to delete them.

## Site Document Repository

Some files are needed for sharing across the site. These can include graphics that are used for reporting templates. To upload a document to the Site Repository, navigate to **Administration → Document Repository → View the Site Document Repository**.

![The Site Document Repository page, with the Site category open to show Choose Files and Upload files, and collapsed Certificates, Logos and Reporting categories](assets/screenshots/document-repository/document-repository-22.png)

The category is important here:

-   The **Site** category is not used, currently, and will only act as a store for site-related information. *You are encouraged not to use this category*.
-   The **Certificates** category is used for PDF certificate templates for electronically generated certificates. Note that these PDFs must be saved in PDF Version 1.4 for ADAM to understand them. See [Uploading Certificate Templates](certificates.md#uploading-certificate-templates).
-   The **Logos** category is used for specifying logos that ADAM should use for display and printing. It also can store email banners and imagery. For more information about school logos, please see the [specific documentation](school-logos.md#school-logos).
-   The **Reporting** category is used for miscellaneous files that ADAM might need for report templates. Note that this may include logos, but those will probably catered for in the **Logos** category above. You will be given specific instructions regarding your report templates.
