---
description: How to view, read and print the longitudinal and subject progress graphs in ADAM, and which terms parents and pupils see on them.
---

# Progress Graphs

ADAM draws two graphs that show how a pupil’s report marks change from term to term:

-   The **longitudinal progress graph** shows all of a pupil’s academic subjects together, with one line for each subject.
-   The **subject progress graph** shows one subject, with the pupil’s marks against the marks of the whole grade.

Staff can open the graphs for a whole class or for one pupil. Parents and pupils can see them on the portal, if the school allows it.

## Viewing the Graphs of a Class

The class pages show one graph for each pupil in the class:

1.  Click on the **Assessment** tab. Under the **Results Analysis** heading, click on **Longitudinal progress graphs** or **Subject progress graphs**. Both are also on the **Classes** and **Reporting** tabs.
2.  Choose the **Subject Category** and the **Subject**, and click on **Next**.
3.  Choose the **Class** and continue.

For the longitudinal graphs, the subject only helps you to find the class. Each graph shows all the pupil’s academic subjects.

![The Longitudinal Progress Graphs page for a class, with the link to download the graphs as a PDF and a pupil’s graph with a line for each subject, where a box lists every subject’s mark for one term](assets/screenshots/progress-graphs/progress-graphs-01.png)

### Printing the Longitudinal Graphs

At the top of the class’s **Longitudinal Progress Graphs** page, click on **Download these graphs in PDF format for printing**. The PDF has three graphs on a page.

> [!WARNING]
> The PDF includes terms that are not published yet, as the page does. Where a graph has a term that the pupil and their family cannot see on the portal, ADAM prints “(includes unpublished terms)” after the pupil’s name. Look for these words before you hand the graphs out.

## Viewing the Graphs of One Pupil

Open the pupil’s profile (**Pupils → Pupil Administration → Pupil Info**) and click on **academic records**.

-   The longitudinal progress graph is at the bottom of the page.
-   For the subject progress graphs, click on **subject progress graphs** under **Academic Progress**. The page shows a graph for each of the pupil’s subjects.

## Reading the Graphs

The terms run from left to right, named by the **Shortened Name** of each [reporting period](reporting-period-administration.md#adding-a-new-reporting-period). The marks are percentages.

To see the exact values for a term, point at the term, or tap it on a phone or tablet. A box lists every value for that term, the highest first. To close the box on a phone or tablet, tap somewhere else.

On a wide screen, each line ends with its name and its latest mark. On a phone, the names are in a list below the graph:

![A pupil’s longitudinal progress graph on a phone, with a box of the marks for one term and the subjects listed with their colours below the graph](assets/screenshots/progress-graphs/progress-graphs-03.png)

### The Longitudinal Progress Graph

The graph has a line for each academic subject on the pupil’s most recent report. A subject that the pupil no longer takes is not shown. A term appears when the pupil has a report with at least one academic result for it.

### The Subject Progress Graph

The dark line is the pupil’s mark. The coloured bands behind it show how the marks of the whole grade are spread:

![The Subject Progress Graphs page for a class, with a pupil’s dark line over four coloured bands and a box listing the pupil’s mark, the highest and lowest marks, the quartiles and the median for one term](assets/screenshots/progress-graphs/progress-graphs-02.png)

| Band | Marks it covers |
|---|---|
| Green | From the **Upper quartile** to the **Highest** mark: the top quarter of the grade. |
| Yellow | From the **Median** to the **Upper quartile**. |
| Orange | From the **Lower quartile** to the **Median**. |
| Red | From the **Lowest** mark to the **Lower quartile**: the bottom quarter of the grade. |

The dashed line is the **Median**, the middle mark of the grade. Each term is compared with the grade that the pupil was in at the end of that term, and each pupil in the grade counts once. Pupils without a mark for the subject are left out. If fewer than two pupils in the grade have a mark, there are no bands for that term.

This graph shows only reporting periods that are set as a **Formal Report** (see [Editing a Reporting Period](reporting-period-administration.md#editing-a-reporting-period)).

## What Parents and Pupils See

On the portal, the graphs are under the **Academic** heading, as **Academic progress graphs** (the longitudinal graph) and **Subject progress graphs**.

Staff see every term on the graphs, published or not. Parents and pupils see a term only once it is published, which means that the reporting period’s **Publish Date** has passed. A reporting period without a publish date counts as unpublished.

### Showing an Unpublished Term

Some schools show the term average on the portal before the report is published. The graphs then show that term too. All of these must be set for the reporting period (see [Editing a Reporting Period](reporting-period-administration.md#editing-a-reporting-period)):

-   The reporting period is shown on the parent and pupil portals.
-   In the grade’s advanced settings, **Show this mark book on the portal** is **Yes**.
-   In the grade’s advanced settings, **Show averages on the parent portal when** is **Unpublished**.

To keep an unpublished term off the graphs, set **Show averages on the parent portal when** to **Published** or **Never**. This also stops the portal’s mark book from showing the average before the report is published.

## Who May See the Graphs

Staff permissions are on the **Reporting Admin** tab, under the **Results Review** heading, when [changing the permissions of a group](security-administration-for-staff.md#changing-the-permissions-of-a-group):

| To see | Staff need |
|---|---|
| The longitudinal graphs of a class | **View Longitudinal Progress Graphs by class** |
| The subject graphs of a class | **View a Subject Progress Graph for a class** |
| The subject graphs on a pupil’s profile | **View a Subject Progress Graph for a pupil**, and access to the pupil’s academic records |
| The longitudinal graph on a pupil’s profile | Access to the pupil’s academic records |

For parents and pupils, tick **View longitudinal progress graph** and **View subject progress graphs** under the **Academic** heading when [managing the permissions](security-administration-for-families-and-pupils.md#managing-permissions) of their login group. Each has a separate tick box for pupils and for families.

## Troubleshooting

| What you see | Why |
|---|---|
| “There are no results to show yet.” | The pupil has no marks for the graph. On the portal, it can also mean that no term is published yet. |
| “No published reports could be found.” on the portal’s subject progress graphs | There is no published report that the pupil and their family may see. |
| A parent cannot see a term that staff can see | The term is not published. Check the reporting period’s **Publish Date**. |
| A term is missing from the subject graph, but is on the longitudinal graph | The reporting period is not set as a **Formal Report**, or the pupil has no mark for that subject. |
