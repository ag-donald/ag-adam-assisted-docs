---
description: How administrators manage personal information fields, custom fields, input forms with Show when rules, and scratch list fields in ADAM.
---

# Database Field Management

While the fields in ADAM are reasonably standard, there might be reason for a school to want to edit the headings and order of the fields. Some schools may choose not to use certain fields and would like to streamline the interface so that only the necessary fields appear.

## Sensitive Information

Under the Protection of Personal Information (POPI) Act, schools must be able to take responsible care of the data that they are entrusted with.

To manage sensitive information fields, please visit **Administration → Database Administration → Manage personal information fields**.

![The Manage Personal Information Fields page, with a Select Data Fields drop-down set to Pupil Fields and an Edit button](assets/screenshots/database-field-management/database-field-management-01.png)

You can mark personal information for Pupils, Staff and Families. Mark fields such as medical information and contact information.

> [!IMPORTANT]
> Clearing personal information cannot be undone. Check which fields are ticked before you choose a period under [Clearing personal information](#clearing-personal-information).

Do **not** tick fields such as names. The page controls which information is removed once it is no longer relevant, and a record without a name cannot be identified. If you are asked for historical educational records, you would not be able to find them.

![The Pupil Fields list on Manage Personal Information Fields, with a data loss warning and Field Name, Field Description and Personal Info columns, where fields such as Allergies, Date of Birth and Cell Phone Number are ticked](assets/screenshots/database-field-management/database-field-management-02.png)

Tick the fields that you consider to be sensitive and then click on the **Save** button at the bottom of the screen.

### Clearing personal information

ADAM can clear the ticked fields once somebody has been gone for long enough. It does nothing until your school chooses a period:

1.  Go to **Administration → Site Administration → Edit site settings** and open the **Data Management** tab.
2.  Under the **Data Retention** heading, choose a period for each group:
    -   **Delete personal information from withdrawn applicants**
    -   **Delete personal information from past staff members**
    -   **Delete personal information from past pupils**
3.  Click on **Save Settings**.

The periods run from **Within 48 hours** to **Five years**. Each setting starts at **Never**. If your school chose a period in an earlier version of ADAM, check it and choose it again: the update that made these settings work put them back to **Never**.

ADAM then clears the ticked fields every night:

-   The period counts from the date that the staff member or pupil left, or the applicant withdrew. ADAM never clears the fields of somebody without such a date.
-   The old values are removed from the change log as well.
-   A pupil who was ever enrolled is never treated as a withdrawn applicant.
-   All alumni count as past pupils, including active ones. Ticked fields such as their email address and cell number are cleared, so you will not be able to contact them.
-   Past parents are not cleared, and neither are [custom fields](#managing-custom-database-fields).
-   Up to 100 records are cleared at a time, so a large number takes several runs.

The same heading has a setting for the cases of past pupils. See [Deleting the Cases of Past Pupils](setting-up-pupil-cases.md#deleting-the-cases-of-past-pupils).

To delete the documents of people who have left, choose a time for each [document category](document-repository.md#deleting-documents-of-people-who-have-left).

## Managing Custom Database Fields

https://www.youtube.com/watch?v=RhI3W8qe2cw

It is possible to store any other information you wish in ADAM which is not catered for by the core database fields. You can create custom fields for pupils, families and staff.

Before you create a new custom field, please speak to the development team to see if it would be best served if that field was a part of the core data!

The options for managing the custom database fields are found on the **Administration** tab under the **Database Administration** heading. Click on **Manage custom data fields** to begin.

The page lists your custom fields under **Pupil Fields**, **Staff Fields**, **Family Fields** and **Alumni Fields**. To change the order of the fields, drag a row up or down. ADAM saves the new order immediately. This is the order in which the fields appear in lists such as the scratch list options. The order of the fields on an input form is [set on the form itself](#managing-data-input-forms).

![The Manage Custom Data Fields page, with an Add a new custom field link and one field under Pupil Fields, showing the Sensitive, Uses and Actions columns and the edit and delete links](assets/screenshots/database-field-management/database-field-management-14.png)

### Adding a new custom field

At the top of the page is an option to **Add a new custom field**. Click on this link to begin the process.

![The Add a New Custom Field form filled in for a pupil field named Bursary, a Single option field with the options None, Partial and Full, Sensitive Information set to Yes and Field Visibility set to ALL STAFF](assets/screenshots/database-field-management/database-field-management-12.png)

-   **Table**: Choose which type of record the information belongs with: **Pupils**, **Families** or **Staff**. If you wish to have it with more than one table, you will have to add a custom field for each table.

    You cannot add a new field for alumni. To record something about former pupils, add a field to the **Pupils** table instead. Alumni fields that your school already has stay as they are, and you can still edit or delete them.

-   **Field Name**: Type in the name that should appear next to the field on forms and lists.
-   **Field Type**: Choose what sort of information is to be stored in this field:

    -   **Text box**: This is a straightforward text entry box. Nothing fancy happens!
    -   **Text box with recall**: This text box will suggest options based on previously entered values.
    -   **Long text box**: This text box will provide a number of lines for text entry. This is useful for longer notes or paragraphs of text.
    -   **Date**: This field will store a date. A date-picker will automatically be shown for this field.
    -   **Single option**: A user will choose one out of several possible options that are shown.
    -   **Multiple option**: A user will choose any number of the options that are shown.

-   **Field Length**: The largest number of characters that can be typed into the field, up to 999. It starts at 50. ADAM shows this setting only for the **Text box** and **Text box with recall** types. If you need longer text, use a **Long text box**.
-   **Field Parameters**: The options that users can choose from, each on its own line. This applies only to the **Single option** and **Multiple option** types. Blank lines and duplicates are ignored.

    The first full stop on a line has a special meaning. ADAM stores what is before it as a code, and shows users only what is after it: `1.Yes` is stored as “1” and shown as “Yes”. If an option has a full stop of its own, put a code in front of it. For example, type `1.St. Mary’s`, because “St. Mary’s” alone would appear as “Mary’s”.

-   **Default Value**: What value should ADAM assume for any records that have not yet been given a value? For a **Single option** or **Multiple option** field, the default value must be one of the options in **Field Parameters**.
-   **Sensitive Information**: Choose **Yes** to mark the field as one that holds sensitive personal information. The mark appears in the **Sensitive** column of the list of custom fields. It does not hide the field from anybody, and it does not cause ADAM to erase the information. To limit who can see the field, use **Field Visibility**.
-   **Help**: The guidance that should appear next to the field on forms. ADAM keeps the first 250 characters.
-   **Field Visibility**: Choose the staff groups that may see the information in this field. See [Choosing who can see a custom field](#custom-field-visibility).

Click on **Save field** once you are finished. ADAM then asks you [which forms the field should appear on](#custom-field-input-forms).

### Choosing who can see a custom field { #custom-field-visibility }

A new field starts with **ALL STAFF** in **Field Visibility**, so every staff member can see it. To limit the field to certain groups, remove **ALL STAFF** and choose the groups. If **ALL STAFF** stays in the list, the other groups make no difference. If you leave the list empty, only site administrators can see the field.

This setting applies wherever ADAM shows the information or puts it in a file, not only in scratch lists. For example, it applies to:

-   [scratch lists](scratch-lists.md#scratch-lists) and their filters;
-   the **Overview** of a [pupil, family or staff profile](profile-overview-customisation.md#profile-overview-layouts);
-   [labels](labels.md#labels);
-   merge codes in messages; and
-   data exported to CSV files.

It does not apply to input forms. A staff member who is allowed to edit a pupil sees every field on the **Edit a Pupil** form, whatever the field’s visibility. Parents see the field if it is on a form that they fill in.

You can change the groups later by [editing the field](#editing-custom-fields), or for many fields at once with [**Manage scratch list field permissions**](scratch-lists.md#controlling-access-to-scratch-list-fields).

### Adding a custom field to input forms { #custom-field-input-forms }

A custom field can be filled in only on the forms that it has been added to. When you save a new field, ADAM opens a page headed **Add ‘*the name of your field*’ to Input Forms**, which lists every form for that table. For a pupil field, these include **Add New Pupil**, **Edit a Pupil**, **Online Application - Pupil Details** and **Online Update - Pupil Details**. Every form is ticked at first.

![The Add Bursary to Input Forms page, with a Skip link, four pupil forms all ticked, an Audience column showing two Internal and two External forms, and the Add to selected forms button](assets/screenshots/database-field-management/database-field-management-13.png)

> [!WARNING]
> Check the **Audience** column before you continue. Parents fill in the **External** forms for pupils and families, and staff members fill in the **External** form for their own details. If you leave an external form ticked, these people will see the field and can answer it. Untick the external forms if the field is only for staff to manage.

1.  Untick each form that should not have the field.
2.  Click on **Add to selected forms**. If the field should not be on any form yet, click on **Skip — do not add to any forms** instead.

ADAM adds the field at the end of each form, under the heading **Custom Fields**, with its **Help** text. The field is not required. To move it, put it in another section, make it required or remove it, [edit the form](#managing-data-input-forms).

ADAM shows this page only once, straight after you add the field. To put the field on another form later, edit that form and add the field from its **Unused Fields** list. You will need to type the **Help** text again there.

### Editing custom fields

You can edit any custom field by clicking on the **edit** link next to its entry. A description of the fields is provided under [Adding a new custom field](#adding-a-new-custom-field).

Be careful when you edit a field that is already in use. The information that has already been captured is not converted, so it may no longer fit if you change the **Table**, the **Field Type** or the **Field Parameters**.

A new **Field Name** appears on every form that has the field, unless the form has a label of its own for it. A new **Help** text does not: each form keeps its own copy, which you can change by [editing the form](#managing-data-input-forms).

### Deleting custom fields

To delete a custom field, click on the **delete** link next to its entry, and then on the button to confirm. The **Uses** column shows how many records have a saved value for the field. A value that was saved blank is counted too.

If you delete a custom field, ADAM removes it from every form and list, and you will lose access to ***all*** the information that it contained. ADAM has no option to bring a deleted field back.

## Managing Data Input Forms

ADAM has a number of core and custom fields that can be customised. To manage the fields that are present, including adding fields, removing fields and determining which fields are mandatory, navigate to **Administration → Database Administration → Manage Input Forms**.

A list of customisable input forms will be displayed:

![The Manage Input Forms list, with Table, Audience, Name and Actions columns, listing internal and external forms for families, pupils and staff, each with an edit button](assets/screenshots/database-field-management/database-field-management-03.png)

Each form has an audience (internal vs external) which tells you whether the action is going to be performed by a staff member (which would be considered *internal*) or a parent (which would be considered *external*).

Click on the **edit** button next to the form you would like to customise.

![The Form Fields table for Online Application - Pupil Details, with Field, Section, Label, Help, Required and Show when columns and a remove button for each field](assets/screenshots/database-field-management/database-field-management-04.png)

For each field, ADAM shows the internal field name, a Section header, a Label, Help and whether the field is required or not. You can also drag the ![double-headed arrow](assets/screenshots/database-field-management/database-field-management-05.png) icon in order to change the ordering of the fields, and click on the **remove** button to remove the field from the form.

-   The **Section** is the header that the fields appear under. All the fields in a single section should be ordered together here. You can use any section names that you’d like.

-   ADAM will display fields in the order shown here, regardless of the Section that you put them in. ADAM puts in a new Section heading on the form whenever it sees the Section change. It does not keep track of what sections are already shown and so if you mix the fields up, you may end up with the same heading being repeated in the form.

-   The **Label** is the heading that would appear on the left of the form.

-   The label of a custom field starts as its **Field Name**, and changes with it when you [rename the field](#editing-custom-fields). If you type a different label here, this form keeps its own label.

-   While you can change the wording to anything you’d like, please note that changing the name of the field does ***not*** change its function and, especially, will not change how ADAM treats the field. If you want a field that isn’t present in the list of fields, you will need to add a new field first.

-   The **Help** text appears in grey writing on the right-hand side of the form and provides guidance to the user about completing the field.

-   Again, this text can be customised to contain any information you want, but once more it is important to realise that this will not change how ADAM treats and interprets the field.

-   The **Required** tick box will tell ADAM whether the value must be entered or not. The user will not be able to submit the form if they have not captured any data. A field that a [**Show when** rule](#show-when-rules) has hidden is never required.
-   The **Show when** column appears only on the forms that parents fill in. It lets you ask a question only when an earlier answer calls for it, and is described under [Showing a field only when it applies](#show-when-rules).
-   ADAM allows for fields to be removed from the form by clicking on the **remove** button next to the field.

-   Please be careful about removing fields that ADAM requires. Removing important fields can have deleterious consequences. Please reach out to the ADAM support for guidance if you are not sure.

At the bottom of the page is a list of fields that can be added to the form.

![The Unused Fields table at the bottom of the form, with Field, Section, Label, Help and Required columns and an add button for each unused field](assets/screenshots/database-field-management/database-field-management-06.png)

Click on the **add** button and drag the field into the correct position on the form.

Click on **Save form information** when done.

### Creating a new external form

ADAM ships with one form for each purpose, but a school can create further external forms — for example a short pupil form that asks only for medical information, for use in a [detail update profile](family-detail-updates.md#configuring-an-update-profile).

Click on **Create New External Form** at the top of the list of forms. Type a **Form Name** and an optional **Description**, choose the **Table** the form belongs to (**Pupils**, **Families** or **Staff**), and click on **Create Form**. ADAM copies every field from the matching default update form — **Online Update - Pupil Details**, **Online Update - Family Details** or **Update Personal Staff Details** — including its sections, labels, help, **Required** settings and **Show when** rules. Then edit the new form as described under [Managing Data Input Forms](#managing-data-input-forms).

A form that your school created shows a **delete** button in the list, as long as no detail update profile uses it. ADAM’s own forms cannot be deleted.

### Showing a field only when it applies { #show-when-rules }

Some questions only make sense for some children. Questions about a child’s previous school matter only if the child was at school before, and a study permit number matters only if the child needs a study permit. A **Show when** rule tells ADAM to ask a question only when an earlier answer on the same form calls for it. Until then the question is hidden.

**Show when** rules are available only on the external pupil and family forms — the forms that parents fill in:

-   **Online Application - Pupil Details** and **Online Application - Family Details**, used by [online applications](online-applications.md#customising-the-application-form);
-   **Online Update - Pupil Details** and **Online Update - Family Details**, used by [detail updates](family-detail-updates.md#customising-the-detail-update-forms); and
-   any pupil or family form that your school has [created](#creating-a-new-external-form).

The forms that staff use, and the staff update form, do not show the **Show when** column.

#### Setting a rule

1.  Click on **edit** next to the form. Every field shows **Always** in the **Show when** column until it is given a rule.
2.  Click on **Always** next to the field that should only sometimes be asked. A dialog opens.
3.  Under **Show this field when**, choose the field whose answer decides. Each field is listed by its label, followed by its internal name in brackets, for example **At School Prior to Enrolling (pupil_atschool)**.
4.  Under **is any of:**, tick every answer for which the field should be shown.

    ![The Show when dialog for Country of Previous School, with At School Prior to Enrolling chosen and Yes ticked](assets/screenshots/database-field-management/database-field-management-11.png)

    *Country of Previous School will be asked only when the parent answers Yes to At School Prior to Enrolling.*

5.  Click on **Save**. The **Show when** column now describes the rule in words, for example *At School Prior to Enrolling is Yes* or *Grade is Grade 10, Grade 11 or Grade 12*.
6.  Click on **Save form information**. The rule is not stored until you do.

    ![The Form Fields table with the Show when column, showing Always for most fields and a rule for three of them](assets/screenshots/database-field-management/database-field-management-10.png)

    *Previous School and Country of Previous School depend on At School Prior to Enrolling, and the medical aid principal member’s ID is asked only for Grades 10 to 12.*

To remove a rule, click on its description and then on **Always show**. **Cancel** closes the dialog without changing anything.

#### Which fields can decide

Only a field with a fixed list of answers can decide whether another field is shown. Examples are **Gender**, **Home Language**, **At School Prior to Enrolling**, **Requires Study Permit**, the grade, and custom fields of the **Single option** or **Multiple option** type. A text box or a date cannot decide.

The deciding field must be on the same form, in the **Form Fields** table. A field cannot depend on itself.

-   **The grade** is always listed as **Grade**, whatever label it has on the form. On an application form it is the **Grade of Entry** that the parent chooses for the child. On an update form it is the child’s current grade.
-   **A Multiple option field** shows the dependent field if *any* of the parent’s chosen answers is one that you ticked.
-   **Rules can follow on from each other.** A field can depend on a field that has a rule of its own. If the first field is hidden, every field that depends on it is hidden too. ADAM refuses rules that go round in a loop, where a field ends up depending on itself.

Each field can have one rule, based on one deciding field. That rule can list as many answers as you like.

#### What parents see

A field with a rule appears and disappears as soon as the parent changes the deciding answer. When every field in a section is hidden, the section’s heading is hidden as well.

A hidden field is never required, even if its **Required** box is ticked, so it never stops a parent from submitting the form. Once the field is shown, it is required as usual.

What happens to an answer in a field that becomes hidden depends on the form:

-   **Online applications.** When the parent saves the page, ADAM discards any answer in a field that is hidden at that moment. The staff screen for checking and accepting an application applies the same rules.
-   **Online detail updates.** A hidden field is not sent with the form, so the review screen shows no change for it. The value that ADAM already holds is kept.
-   **Printed detail update forms.** Paper cannot hide a question, so every field is printed. A field with a rule has its condition added after its label, for example *Country of Previous School (only if At School Prior to Enrolling is Yes)*.

#### When a rule cannot be saved

ADAM checks every rule when you click on **Save form information**. If a rule cannot work, ADAM saves nothing, returns you to the form as it was last saved, and shows a message that names the field and the problem. The most common causes are:

-   the deciding field has been removed from the form;
-   a ticked answer is no longer one of the deciding field’s answers; or
-   two or more rules depend on each other in a loop.

ADAM will not let you click on **remove** for a field that other fields depend on. It shows a **Field in use** message that names those fields instead. Change or clear their rules first.

If a field’s rule depended on a field that is no longer on the form — or on answers that no longer exist — the **Show when** column reads *Always (its rule depended on an answer no longer on this form)*. Parents are shown that field every time. The old rule is cleared the next time you click on **Save form information**. When only some of a rule’s answers have been removed, ADAM keeps the rule with the answers that remain.

#### Limits

-   A field cannot depend on an answer on a different form. On an online application the parents’ details and each child’s details are separate forms, so a question about a child cannot depend on a parent’s answer.
-   Each field has one rule. A rule cannot combine two deciding fields, and it cannot say “show unless”. To show a field for every answer except one, tick all the other answers.

## Managing Scratch List Fields

The options for managing the scratch list fields are found on the **Administration** tab under the **Database Administration** heading. Click on **Manage scratch list fields** to begin.

Choose which type of scratch list fields you want to manage and click on the **edit** button.

-   Ordering the fields: If you wish to change the order that the fields are displayed in, you can do so by dragging the ![double-headed arrow](assets/screenshots/database-field-management/database-field-management-07.png) icon up and down.
-   Field description: If you wish to change the field name that is displayed, you can do so. If the field name is removed entirely, ADAM will restore the default field name.
-   Category: ADAM will group the fields under different headings as specified.
-   Each field has two options:

-   Enabled: this setting determines whether the field is available or not to all users.
-   Hidden: In an attempt to simplify the scratch list options, some options can appear hidden at first. If there are any hidden fields, ADAM will show an option to toggle the hidden fields on and off.

To choose which staff groups can see a field, click on **Manage scratch list field permissions** under the same **Database Administration** heading.

Once you’re done editing these options, click on the **Save** button at the bottom of the screen.

### Restoring the Default Settings

Every scratch list field has a set of default settings — its name, its category, its position in the
list and its two options — that ADAM ships with. Anything you change on this screen is stored as
*your school’s customisation* of that field, sitting on top of those defaults.

That means a customisation can always be undone:

-   To restore a **single field**, click on the **Reset** button at the end of its row. ADAM asks you
    to confirm, and then restores that field’s name, category and options to the shipped defaults.

    ![The Pupil Fields scratch list settings, with Field Description, Category and Options columns, enabled and hidden tick boxes, and a Reset button on each row](assets/screenshots/database-field-management/database-field-management-08.png)

-   To restore **every field of this type at once**, click on **Restore all defaults** at the bottom
    of the screen. This discards every customisation for the fields on this screen, so ADAM asks you
    to confirm before doing it.

    ![The bottom of the scratch list fields screen, showing the last field rows, the Save button and the Restore all defaults button](assets/screenshots/database-field-management/database-field-management-09.png)

Neither option deletes any pupil, family or staff information — they only affect how the fields
themselves are named, grouped and offered.

> [!NOTE]
> Because only genuine customisations are stored, improvements that ADAM makes to a field’s default
> name now reach your school automatically, instead of being masked by a stored copy of the old
> name. If a field is showing a name your school has never chosen — an old or plainly wrong one —
> resetting that field is the quickest way to pick up the corrected default.
