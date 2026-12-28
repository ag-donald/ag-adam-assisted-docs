---
description: How administrators read, filter and clear ADAM's error log, and how to use the cron log to see which background jobs ran, failed or were skipped.
---

# Debugging and Error Logging

https://www.youtube.com/watch?v=87PAIa0lcto

ADAM keeps two logs that help to find the cause of a fault. The **error log** records the errors and warnings that ADAM meets while it works. The **cron log** records what the [cron service](cron-service.md#cron-service) did each time it ran.

Both are on the **Administration** tab, under the **Debugging and Error Logging** heading. They are useful when you report a fault to the ADAM Helpdesk ([help@adam.co.za](mailto:help@adam.co.za)).

The same heading has the **Manage backups** option, which only [site administrators](security-administration-for-staff.md#site-administrator-users) see. See [Backups](backups.md).

## The Error Log

Navigate to **Administration → Debugging and Error Logging → View error log**. The page is headed **Error logs and diagnostics**.

![The Error logs and diagnostics page, showing the row of links, the Log Level, the filters with Notice and Warning chosen, and a table of entries with the newest at the top](assets/screenshots/debugging-and-error-logging/debugging-and-error-logging-01.png)

The log is a table with the newest entry at the top. These columns are the useful ones:

| Column | What it shows |
| --- | --- |
| **error\_level** | How serious the entry is. From least to most serious, the levels are Debug, Info, Notice, Warning, Error, Critical, Alert and Emergency. |
| **error\_page\_request\_id** | The number of the page request during which the error happened. It is 0 when the error did not come from a page, for example when it came from the cron service. |
| **error\_user\_id** | The number of the user who was logged in. It is 0 when nobody was. |
| **error\_time** | When the error happened. |
| **error\_page** | The file and line in ADAM’s code that made the entry. |
| **error\_text** | The message itself. Only the first 1,000 characters are shown. You may need to scroll to the right to see it. |
| **error\_trace** | The steps in ADAM’s code that led to the entry. It is meant for the Helpdesk. |

Not every entry is a fault that needs attention. Many notices and warnings are there only to help the Helpdesk.

The **Log Level** above the filters is the least serious level that your server records. Anything less serious is not in the log.

> [!WARNING]
> Error messages can contain personal or confidential information, such as names, email addresses or server details. Check a message before you send it to anyone outside your school.

### Finding an Entry

Use the filters above the table to narrow the list, and then click **Filter**:

-   **Error Level:** choose one or more levels. If you choose none, ADAM shows them all.
-   **Since** and **Before:** the first and last dates to show. Entries made on both of these dates are included.
-   **Page contains:** part of the **error\_page** column. This is a file in ADAM’s code, not the address of the page that the user had open.
-   **Message contains:** part of the error message.
-   **Per page:** how many entries to show at a time. ADAM shows 50 unless you change this.

The filters work together: an entry must match all of them to be shown. **Previous** and **Next**, above and below the table, move through the entries. **Clear** removes the filters.

When you report a fault, the most useful filters are **Since** and **Before**, set to the day on which it happened. Send the Helpdesk the time, the level and the full message.

### The Links at the Top of the Page

The links above the table open other pages that help to find a fault:

-   **Clear filters** shows the whole log again.
-   **Backups** opens the same page as **Manage backups**.
-   **PageLog tracer** shows who made a page request, and the pages that person opened up to that point. Enter the number from the **error\_page\_request\_id** column as the **Log Trace Number**.
-   **Cron logs** opens [the cron log](#the-cron-log).
-   **SQL interface** is for use with the ADAM Helpdesk only.
-   **Verify Installation** checks the server and its settings, and marks anything that needs attention. The **Server information** option in the menu opens the same page.

You see only the links that you can use. **Cron logs** is shown to staff who have [permission to view the cron log](#permissions). **Backups**, **PageLog tracer**, **SQL interface** and **Verify Installation** are shown only to site administrators.

### How Long Entries Are Kept

ADAM deletes old entries by itself, so the log does not keep growing. Unless your school has changed the setting, ADAM checks once a day and deletes entries that are more than 90 days old. It also shortens long messages once they are more than 7 days old: these then start with “TRUNCATED ERROR:”.

To keep entries for a shorter or longer time, navigate to **Administration → Site Administration → Edit site settings** and open the **Backups & Maintenance** tab. Under the **Log Trimming** heading, change **Error log trimming limit (days)**.

### Clearing the Error Log

The **TRUNCATE ERROR LOG** button, below the table, deletes every entry in the error log. Only staff with [permission to do so](#permissions) see it.

> [!WARNING]
> The entries cannot be brought back. ADAM asks you to confirm first. The button ignores the filters: it deletes the whole log, not only the entries that are showing.

There is seldom a reason to clear the log, because ADAM removes old entries by itself. Do not clear it while the Helpdesk is investigating a fault.

## The Cron Log

Navigate to **Administration → Debugging and Error Logging → View cron log**. The page is headed **View Cron Logs**.

The page lists the date and time of each time that the cron service ran, with the newest at the top. Click on one to read its report, and click **OK** to close it. Only site administrators can open a report.

Read the cron log when the [Cron Status warning](cron-service.md#the-cron-status-warning) appears, or when something that ADAM should do by itself has not happened, such as sending a message or an alert:

-   **If the newest entry is old,** the cron service has stopped. The entry shows when it last ran. See [The Cron Status Warning](cron-service.md#the-cron-status-warning) for what to do.
-   **If the newest entry is only a few minutes old,** the cron service is running. Open the report and look for the job that did not do its work.

### Reading a Cron Report

The report lists every background job, with its name in capital letters. The number at the start of each line is the number of seconds since the run began. Under each job, ADAM says what happened:

| Message | What it means |
| --- | --- |
| **Next due to run at** | On its own, this means that it was not yet time for the job to run. Most jobs in a report say this. |
| **CronJob completed successfully** | The job ran and finished. |
| **Job failed** | The job could not do its work. The reason follows. |
| **Job not implemented** | The job is switched off, or is not set up at your school. |
| **Job deferred** | The job could not do its work now, and will try again on the next run. |
| **Cron is still busy from a previous run** | The same job, started by an earlier run, has not finished yet. |
| **Cron had an exception while processing** or **Cron ran into an error while processing** | The job stopped because of a fault. The details are in the error log: type “Cron error” in **Message contains**. |

The **Error Log File Rotation** job does not change the error log described on this page. When ADAM cannot write to the error log, for example because the database is not available, it writes to a file on the server instead. This job starts a new file each night and keeps the ten most recent old ones.

### How Many Reports Are Kept

ADAM keeps the 2,000 most recent reports, unless your school has changed the setting. If the cron service runs every minute, this is about a day and a half. To change the number, navigate to **Administration → Site Administration → Edit site settings**, open the **Backups & Maintenance** tab and, under the **Cron** heading, change **Number of Cron Records to store**.

## Permissions

Site administrators can use everything on this page. Other staff need these permissions, which are [given to a staff group](security-administration-for-staff.md#changing-the-permissions-of-a-group):

| Permission | Where to find it | What it allows |
| --- | --- | --- |
| **View the error log** (`errorlog_view`) | **Site Admin → Error Log** | Open and filter the error log. |
| **Truncate the error log** (`errorlog_truncate`) | **Site Admin → Error Log** | Clear the error log. |
| **View the Cron Log** (`cronlog:view`) | **Site Admin → Error Log** | See when the cron service ran, but not open the reports. |

The error log shows sensitive information. Give these permissions only to staff who need them.
