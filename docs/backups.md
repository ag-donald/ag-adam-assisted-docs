---
description: How ADAM takes snapshots of the database, how site administrators download backups or force a new one, and how to copy backups to another machine.
---

# Backups

ADAM backs up its database by itself, at set times. A site administrator can also download the backup files, or force a new backup at any time.

> [!WARNING]
> These backups hold ADAM’s database only. The files in the document repository, such as uploaded documents, are not in them and must be backed up separately. See [Copying Backups to Another Machine](#copying-backups-to-another-machine).

## Database Snapshots

ADAM will create snapshots of the database at predefined times during the day. Each type of snapshot has its own limit. When the limit is reached, ADAM deletes the oldest file of that type.

| Snapshot | When it is taken | Setting that limits how many are kept | Limit on a new site |
| -------- | ---------------- | ------------------------------------- | ------------------- |
| Daily | Every day, at each of the **Backup times** (18:00 on a new site) | **Daily backup limit** | 30 |
| Weekly | Early every Monday morning | **Weekly backup limit** | 4 |
| Monthly | Early on the 1st of every month | **Monthly backup limit** | 24 |
| Messages | Early every morning | **Backup limit for the Messaging Centre logs** | 7 |
| Error logs | Early every morning | **Backup limit for the error logs** | 1 |
| Year-end | Before the [year-end roll-over](year-end-functions.md) is completed | None: kept indefinitely | – |

The daily, weekly, monthly and year-end snapshots leave out messages and the error logs. Those have their own, separate files.

Your school’s numbers may differ from those of a new site. To see or change them, go to **Administration → Site Administration → Edit site settings** and open the **Backups & Maintenance** tab. The settings are under the **Snapshots** heading.

-   Set **Backup times** to more than one time if you want more than one snapshot a day. Avoid busy times, because ADAM slows down while it makes a backup.
-   A limit of 0 means that ADAM never deletes files of that type. The weekly and monthly limits cannot be 0.
-   If **Perform snapshot backups** is set to **No**, ADAM takes none of these snapshots except the one before the year-end roll-over.

Snapshots depend on the [cron service](cron-service.md#cron-service). If it stops, so do they.

## Managing Backups

The **Manage ADAM Backups** page lists the backup files and lets you make a new one. Go to **Administration → Debugging and Error Logging → Manage backups**.

> [!NOTE]
> Only [site administrators](security-administration-for-staff.md#site-administrator-users) can open this page. The permission cannot be given to a staff group.

![The Manage ADAM Backups page, with the five buttons that force a backup above three tabs of files. The Backups tab is open and shows the date, type, size and name of each backup](assets/screenshots/backups/backups-01.png)

Look at this page from time to time to check that recent snapshots are there.

### Downloading a backup

The files are in tabs. The number next to the name of each tab is the number of files in it.

| Tab | What it lists |
| --- | ------------- |
| **Backups** | Daily, weekly, monthly and year-end snapshots, and the quick and full backups that you force. ADAM shows the type of a daily snapshot as **Snapshot**. |
| **Messaging and error logs** | The separate backups of messages and of the error logs. |
| **Deletions** | The records that ADAM removed when something was [deleted](deleting-information.md). These files are not backups of the whole database. |
| **Other files** | ZIP and SQL files in the backup folder that ADAM does not recognise. This tab appears only when there are such files. |

Each tab lists the newest file first, with its date and size. Click on a tab to see its files, then click on a file name in the **Download** column to download that file.

ADAM cannot offer a file marked “Not downloadable”. Ask the person who looks after your server for it.

The **Deletions** tab shows what was deleted (a pupil, family, staff member, assessment or reporting period) and the ID number that it had in ADAM.

ADAM keeps a deletion file for one year. After that, a daily clean-up deletes it permanently, because it holds the personal information of people whom your school chose to delete. ADAM uses the date shown on the **Deletions** tab, which is the date of the file itself. The clean-up does not delete copies that you have downloaded or saved elsewhere, so delete those yourself.

![The Deletions tab of the Manage ADAM Backups page, listing four files, each with its date, what was deleted, the ID number, the size and the file name](assets/screenshots/backups/backups-02.png)

> [!WARNING]
> A backup holds personal information about every pupil, parent and staff member. Keep downloaded files somewhere safe, and delete them when you no longer need them.

The snapshots, the backups that you force and the deletion files are ZIP files encrypted with a password. This is the **Backup password** setting, under the same **Snapshots** heading in the site settings. Click on the eye icon next to the setting to show the password. Keep a copy of it outside ADAM, because you will need it if ADAM itself is lost. If you change the password, files that were made earlier still need the old one.

The ZIP tool that is built into Windows may not be able to open these files, because they use AES encryption. A program such as 7-Zip can.

You cannot restore a backup from this page. If you need to restore one, contact the ADAM Helpdesk ([help@adam.co.za](mailto:help@adam.co.za)).

### Forcing a backup

Force a backup before you do something that is difficult to undo, such as a large import. There are five buttons at the top of the page:

| Button | What is backed up | End of the file name |
| ------ | ----------------- | -------------------- |
| **Force a backup to be generated now** | The same as a daily snapshot: everything except messages and the error logs. | Nothing added |
| **Force a QUICK backup to be generated now** | The same, but without the history: the change history, the login records, the log of changes to report marks and comments, and the cron log. | quick |
| **Force a Messaging backup to be generated now** | Only messages: those sent from the Messaging Centre, with their recipients, and the mail log. Attached files are not included. | messaging |
| **Force a FULL backup to be generated now** | Everything in the other four, in one file. | full |
| **Force an error log backup to be generated now** | Only the error log and the log of pages that users have opened. | errorlog |

If you are not sure which to use, choose **Force a backup to be generated now**. It has all of the school’s records.

No backup includes data that ADAM keeps only for a short time, such as uploads that are waiting to be reviewed.

Leave the page open while ADAM works. This can take several minutes. When it is done, the page shows “The backup was created successfully.” and the new file is on its tab.

If the page shows “The backup could not be created!”, another backup may already be running. Wait half an hour and try again. If it fails again, look for the reason in the [error log](debugging-and-error-logging.md).

If the error log says “There is no backup password”, ADAM’s configuration file sets the backup password to nothing. ADAM cannot encrypt the files, so it makes no backups at all, and the automatic snapshots have stopped too. Ask the person who looks after your server to put a password in the configuration file, or to remove that line so that the **Backup password** setting is used.

> [!NOTE]
> A forced backup counts towards the limit for its type. For example, **Force a backup to be generated now** counts as a daily snapshot, and can cause the oldest daily snapshot to be deleted. **QUICK** and **FULL** backups have no limit. ADAM never deletes them, so ask the person who looks after your server to remove old ones.

ADAM does not make backups of a [sandbox](sandbox-sites.md#no-backups-are-made), and the buttons do not work there.

### The web root warning

A warning at the top of the page may say that the backup location “is inside the web root, so the backup files may be downloadable by anyone who guesses their name”. This means that the backup files are in a folder that the web server makes public.

Act on this at once. Ask the person who looks after your server to:

1.  Create a folder outside the web root that ADAM can write to.
2.  Move the existing backup files to it.
3.  Change the **Backup location** setting, under **Snapshots** on the **Backups & Maintenance** tab of the site settings. If that setting says “Set in the configuration file.”, it must be changed in ADAM’s configuration file instead.

Open the page again to check that the warning is gone and that your files are listed.

### The backup folder could not be read

If the page shows “The backup folder could not be read.” in place of the tabs, the folder in the **Backup location** setting does not exist, or ADAM is not allowed to open it. Ask the person who looks after your server to correct this at once, because ADAM may not be able to save new backups either.

## Copying Backups to Another Machine

These backups are not much use by themselves. They exist on the same machine as the actual database and so if there is a physical machine failure, it is possible that your backups will be lost too. For this reason, it is incredibly important that your backups are copied to a different physical machine at the very least.

You can download backups by hand from the [Manage ADAM Backups page](#managing-backups), but it is easy to forget. Ask the person who looks after your server to copy the backup folder to another machine automatically, every day. The copy should preferably be kept in a different building.

The files in the document repository are not in these backups. Ask for them to be copied to the other machine as well.

Look at the other machine from time to time to check that recent files are there.
