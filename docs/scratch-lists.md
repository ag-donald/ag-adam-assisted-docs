---
description: How to produce pupil, staff and family scratch lists in ADAM, choose fields and output formats, build pivot tables and control who sees each field.
---

# Scratch Lists

A “scratch list” is often referred to as simply a class list. However, they go beyond just class lists in that you can produce a scratch list for a grade or even using a filter. You can choose a number of different field and output mechanisms when producing a scratch list.

https://www.youtube.com/watch?v=u9R6m_VJqk4

## Choosing Your Data

There are a number of different ways to start off producing a scratch list, depending on what information you want and how you want the lists grouped.

### Pupil Scratch Lists

These can be produced by class, by subject, by grade, by age group, by filter or simply choosing everyone in the school.

To generate these lists, navigate to the appropriate sections:

-   Class lists:

-   The class lists of a single teacher: **Classes → Lists and Labels → A teacher’s class lists**
-   The class lists of the different classes in a subject (e.g. all the English classes): **Classes → Lists and Labels → A subject’s class lists** or **Subjects → Lists and Labels → A subject’s class lists**. It is also possible to produce *all* the academic (or “Sport”, or “General” -- any subject category) class lists by using the option on **Subjects → Lists and Labels → A subject category’s class lists**
-   The eldest children (in the school) by class: **Classes → Lists and Labels → Eldest children by class**
-   Historical class lists (only by subject): **Classes → Lists and Labels → Historical class lists**

-   Subject Lists:

-   All the class lists of a single subject (e.g. all the English classes): **Classes → Lists and Labels → A subject’s class lists** or **Subjects → Lists and Labels → A subject’s class lists**
-   All the pupils registered for a subject in a grade (e.g. All of the Grade 11 Mathematics pupils): **Subjects → Lists and Labels → A subject’s list by grade.**

-   Grade lists:

-   The pupils in one (or more) grades: **Grades → Lists and Labels → Grade list**

-   Whole school lists:

-   A whole school list: **Pupils → Lists and Labels → Scratch list (whole school)**
-   An historic school list: **Pupils → Lists and Labels → Scratch list (whole school, historic)**
-   A list using filters: **Pupils → Lists and Labels → Scratch list using filters**
-   A list of birthdays in the school (grouped by month): **Pupils → Lists and Labels → Birthday List (whole school)**

-   Age Group Lists:

-   **Pupils → Lists and Labels → Age group lists** *or* **Grades → Lists and Labels → Age group lists**

-   Random Lists (e.g. for prizes, or random testing):

-   **Pupils → Lists and Labels → Generate random names list** (this is the first step, once generated, you can view the list of names using the option **View previously generated random names list**).

-   Admissions Lists:

-   View a list of pupils by registration status: **Pupils → Lists and Labels → View Registration Status scratch list**
-   View Admissions pupils for a particular year, and grade:  **Admissions → Lists and Labels → Admissions scratch lists**
-   List applicants matching a set of filters: **Admissions → Lists and Labels → Admissions scratch list using filters**

> [!NOTE]
> The same filters are available in the Messaging Centre, where they select who receives a message rather than who appears on a list. See [Messaging applicants and their parents](messaging-centre.md#messaging-applicants-and-their-parents) for applicants, and the **Pupils by filter** audience under [Choosing an audience](messaging-centre.md#choosing-an-audience) for current pupils.

-   Alumni:

-   View a list of all the pupils who graduated in a particular year:  **Alumni → Lists and Labels → Alumni scratch lists**
-   View a list of all the pupils who *left* in a particular year: **Alumni → Lists and Labels → Leavers’ scratch lists**

### Staff Scratch Lists

Staff scratch lists are all found on the “**Staff**” tab, under the “**Lists and Labels**” heading. There are four of them:

-   List the members of a security group: **Staff → Lists and Labels → Staff scratch list**
-   List the staff who were employed on a particular date: **Staff → Lists and Labels → Historical staff scratch list**
-   List staff matching a set of filters: **Staff → Lists and Labels → Staff scratch list using filters**
-   List staff by whether their employment contracts are past, current or still to start: **Staff → Lists and Labels → Staff scratch list by contract**

The last of these is described in more detail under [Finding current, past and future staff](staff-information.md#finding-current-past-and-future-staff).

### Family Scratch Lists

It is also possible to produce scratch lists with families as the primary area of focus at **Families → Lists and Labels → Family scratch list by Grade**.

This is essentially no different from the pupil grade list mentioned in [Pupil Scratch Lists](#pupil-scratch-lists), except that families are listed first and in order of family surname.

### Building a Filter

Three of the lists above start with a filter: **Scratch list using filters**, **Admissions scratch list using filters** and **Staff scratch list using filters**. All three use the same filter builder. The Messaging Centre uses it too, for its **Pupils by filter** and **Admissions by filter** audiences.

The builder is a table with the columns **Field**, **Comparison** and **Values**. Each row holds one criterion. When the page first opens there are no criteria, so every pupil, applicant or staff member matches.

To add a criterion:

1.  In the empty row at the bottom of the table, choose a field from the drop-down in the **Field** column. The list includes any custom fields your school has added.
2.  Choose a comparison in the **Comparison** column, such as “is equal to”, “includes the text” or “is greater than”. The comparisons offered depend on the field. A field with a fixed set of options offers only “is equal to” and “is not equal to”. Text, date and number fields offer more.
3.  Enter the value to compare against in the **Values** column. The value box appears once you have chosen a comparison. For a field with a fixed set of options, choose the option from the drop-down instead. The comparison “is included in the range” shows two boxes, for the lowest and the highest value.
4.  Click on **Update the filter**.

ADAM reports how many records match, for example “12 records match the criteria supplied.” If 200 or fewer match, ADAM lists their names underneath, so that you can check that you have the right people. If more than 200 match, ADAM shows “There are too many records to display.” A new empty row appears below your criteria, ready for the next one.

A record must meet every criterion to match. Adding a criterion can never make the list longer. The builder cannot find records that meet one criterion or another.

To remove a criterion, set its **Field** back to “(Select a field)” and click on **Update the filter**.

When the list is right, click on the button at the bottom of the page. It reads **Next – with 12 pupils selected** (or **staff selected** on the staff list), with your own count in place of 12. A scratch list then goes on to the options described under [Choosing the List Options](#choosing-the-list-options). The Messaging Centre goes on to its list of recipients.

## Choosing the List Options

Each scratch lists will have a slightly different path from the options you choose in [Choosing Your Data](#choosing-your-data). This manual will not attempt to describe them all! However, once you have made the choices for which subject, teacher, class, grade and so on, there are some standard options that you will be faced with at the end which bear some discussion. The options might change for pupils, alumni, families and staff, but the principles will remain the same.

![The scratch list options, with the Output choices Web browser, Excel, Pivot Table, Photo List and Comma-separated variable (CSV), the Columns list set to 4, and Pupil Information field tick boxes](assets/screenshots/scratch-lists/scratch-lists-01.png)

Below the button which would otherwise produce and display the scratch lists to you, there are several options that you can customise.

### Output:

https://www.youtube.com/watch?v=-GuB4h5FtZY

ADAM allows you 5 different ways to display your data. These are:

-   **Web browser:** This is the most common option and is selected by default. The lists will be generated in a new window and can be printed directly from your web browser. If there are multiple lists (e.g. more than one class), then each list will automatically start on a new page when printed, even though it might look as if they are running into each other on the screen.
-   **Excel:** ADAM will create an Excel spreadsheet of your class lists for you to download. You can then manipulate these as you require. If you have selected multiple lists (e.g. more than one class), then each class will appear on its own worksheet or tab in the spreadsheet.
-   **Pivot Tables:** Pivot Tables are excellent mechanisms to summarise your data. If you are more interested in “how many” rather than “who”, consider a pivot table. Note that if you choose a pivot table, only the first list you choose is considered. [We discuss the pivot tables in more detail later on.](#pivot-tables)
-   **Photo List:** This will include a photograph of each pupil in your list. If you include multiple classes or lists, each will start on a new page when you print them.
-   **Comma-separated Variable (CSV)**: This is the least commonly used output format as most people prefer dealing with the data in Excel format. Users who require CSV output are likely to know why and what they will do with it. It’s normally a safe assumption that most users will never choose this option.

### Columns:

In the Web browser and Excel output modes, you can choose for ADAM to include a number of blank columns. These can be used to record marks, ticks and so on (in fact, this “scratching” is why the lists are called what they are). If you don’t want any blank columns, you can change this to “No extra columns”. You can have a maximum of 20 columns. If you require more, you will have to take your list into Excel for manipulation there.

### Field Information:

In the screen shot in [Choosing the List Options](#choosing-the-list-options), you will notice that there is the heading **Pupil Information**. Some of the fields are ticked and will be ticked when you first get to this screen. If you need any additional information to appear on your list, you can simply tick the field.

If you are using the pivot table, discussed in [Pivot Tables](#pivot-tables), then you should choose the different fields that you want to summarise your information by.

### Class Registration Information:

Additionally, if you select a list of pupils that involves currently registered pupils (i.e. not admissions lists or alumni), then there are additional options right at the bottom of the screen:

![The Classes option at the bottom of the scratch list options, with Show subject registration details not ticked, Class Description chosen to show, and Tutor Group in the subject list](assets/screenshots/scratch-lists/scratch-lists-02.png)

For some schools, this is turned on by default, for others it isn’t. In the image above, the option is not ticked and therefore is not turned on.

Here you can choose whether ADAM should show information about subject registrations for the pupils in the list. For example, you could choose to show a list of pupils with their Mathematics teachers by:

-   Tick the box on the left (“show subject registration details”), if it is not already ticked
-   Change the “Class Description” to “Teacher”
-   Remove the default selected class in the list and choose “Mathematics”

Your final set of options should look like this:

![The Classes option with Show subject registration details ticked, Teacher chosen to show, and Mathematics (NSC) as the only subject](assets/screenshots/scratch-lists/scratch-lists-03.png)

Other common uses are to see which second languages a pupil is registered for. We could change the settings to include both Afrikaans and IsiZulu:

![The Classes option with Show subject registration details ticked, Class Description chosen to show, and Afrikaans First Additional Language (A) and IsiZulu (B) as the subjects](assets/screenshots/scratch-lists/scratch-lists-04.png)

Where a pupil is registered for one of the subjects (say “Afrikaans”) their class details (we’ve chosen “Class Description” above) will appear in the “Afrikaans” column. The Zulu column for that pupil would be empty. The opposite would be true for pupils who take Zulu and not Afrikaans.

This is often used when printing lists for Cycle tests where these tests are written in a registration class venue. The testing teacher would produce scratch lists for each Register Teacher (using the option “**Classes → Lists and Labels → A subject’s class lists**” and choose “General / Registration Class” as the subject. In the scratch list options, they would choose to show the registration details of **their** specific subjects. This allows the registration class teacher to see which pupils should be writing that cycle test.

## Pivot Tables

In order to work through the pivot tables, we will make use of an example to illustrate the functionality. We need to know the number of learners in each grade, broken up be age and gender.

-   Because we are looking to summarise information across the whole school, let’s start with a Whole School Scratch List: **Pupils → Lists and Labels → Scratch list (whole school)**.
-   Choose the **Output** for the scratch list to be **Pivot Table**.
-   In the field options, choose the fields that we want to summarise by: tick the boxes for Age Group, Gender and Grade Text (there are other fields that show similar information - we would not choose “Age” for example, because that includes the pupils’ age in years and days which is too details for our analysis).
-   Click on the **Show List** button.

ADAM will show the following on your screen (obviously your numbers will be different!):

![A pivot table of the Whole School Scratch List, with the fields Last Name, Preferred Name, Age Group, Grade Text and Gender along the top, each with a ▾ menu, Count Pupils, and a total of 146 pupils](assets/screenshots/scratch-lists/scratch-lists-05.png)

Notice that the fields we’ve selected are displayed along the top of the table. If you select many of them, they may appear down the left column.

We tell the pivot table how to summarise our data by dragging these field names into either the header space (the empty space to the right of “Count Pupils”) or the row space (the empty space below “Count Pupils”).

You can also move a field without dragging it. Click the ▾ next to its name and choose **Use as rows** or **Use as columns**. The same menu lets you choose which of the field’s values to include in the table. It also works with the keyboard and on a touch screen.

For example, if I drag the “Grade Text” field into the row space, ADAM will summarise the information by Grade, adding each grade on a different row:

![The pivot table with Grade Text dragged into the row space, showing the number of pupils in each grade from Grade 8 to Grade 12 and the total](assets/screenshots/scratch-lists/scratch-lists-06.png)

Now, lets break up each grade into Male and Female columns by dragging the “Gender” field into the column space:

![The pivot table with Gender dragged into the column space, showing the Female and Male pupils in each grade with totals](assets/screenshots/scratch-lists/scratch-lists-07.png)

If we drag “Age Group” down into the column space, next to Gender, note what happens:

![The pivot table with Gender and then Age Group in the column space, showing each age group from U13 to U18 beneath Female and Male for each grade](assets/screenshots/scratch-lists/scratch-lists-08.png)

You can change the order of the fields within either the column space or the row space. Note what happens if the “Age Group” field is dragged to before “Gender”:

![The pivot table with Age Group moved before Gender in the column space, showing Female and Male beneath each age group from U13 to U18 for each grade](assets/screenshots/scratch-lists/scratch-lists-09.png)

It’s the same information, but just arranged slightly differently. See now that instead of each age group appearing beneath each gender, we now have each gender appearing below each age group.

To show the numbers in another way, choose **Table with bars**, **Heatmap**, **Heatmap by row** or **Heatmap by column** in place of **Table** from the list above the fields.

## Controlling Access to Scratch List Fields

The Scratch List fields are used widely across ADAM to show information about pupils, staff and families. However, it may be desirable to limit the information that specific teachers can see, specifically in light of the POPI Act. ADAM Allows you to restrict the fields that the groups of teachers can see. These changes will impact both the scratch lists that are generated and other areas in ADAM where the values are shown.

https://www.youtube.com/watch?v=Aup59n6XZhM

> [!WARNING]
> Note carefully that people who have the permissions to add and edit pupils, families or staff will always be able to see all the information on the respective editing screens. However, they may still be restricted from creating scratch lists with that information.

Navigate to **Administration → Database Administration → Manage scratch list field permissions**.

![The Control field visibility page, with collapsed headings for the data types, from Alumni to Pupils and Staff, and a Save button](assets/screenshots/scratch-lists/scratch-lists-11.png)

A list of data types will appear. Click on one of the headings to expose the fields that exist under each heading:

![The Pupils heading opened on the Control field visibility page, listing each field under The field and the groups under Is visible to staff, with ALL STAFF set for each](assets/screenshots/scratch-lists/scratch-lists-12.png)

Next to each field, you can choose the groups that are able to see it. You can select one or more groups for each field.

![The Is visible to staff list opened for a pupil field, showing the staff groups that can be chosen, with General Teacher already selected](assets/screenshots/scratch-lists/scratch-lists-13.png)

It is not necessary to select any other groups if you choose “ALL STAFF” as one of the groups.

Once you have finished customising the groups that can see each field, click on the **Save** button at the bottom of the screen.

An immediate consequence of this is that the scratch list fields will update to only show the fields that have been selected.
