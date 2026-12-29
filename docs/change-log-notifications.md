---
description: How to set up change log alerts in ADAM, which tell staff when chosen family, pupil, staff or site setting fields change.
---

# Change Log Alerts

A change log alert tells staff members when chosen fields of a family, pupil or staff record, or chosen site settings, are changed. For example, the school office can hear of every change to a family’s address, with the Family Admin Number beside it.

Change log alerts are one of the [staff alerts](staff-alerts.md#staff-alerts). They used to be set up under **Administration → Change Log → Manage Change Log notifications**. When your school was upgraded, ADAM moved each notification to the Staff Alerts page: see [What Changed When the Alerts Moved](staff-alerts.md#what-changed-when-the-alerts-moved).

## Adding a Change Log Alert

Navigate to **Administration → Messaging Administration → Staff Alerts**. Under **Change log alerts**, click **Add a copy**, or click **Edit** next to a copy to change it.

![The Change log alerts section of the Staff Alerts page, with an Add a copy link and a table of copies showing when each is sent, its recipients, the fields it watches, and its Edit and Delete links.](assets/screenshots/change-log-notifications/change-log-notifications-01.png)

The form is the same for every staff alert, and is described under [Adding or Changing a Copy](staff-alerts.md#adding-or-changing-a-copy). For a change log alert:

-   **Name** is used in the subject of the email, so choose one that says what is watched, such as “Family addresses”.
-   **Send** is **Every set number of minutes** or **At set times on each day of the week**. An alert is sent only if something changed since the last one.
-   **Fields to watch:** the fields and site settings whose changes are listed. The list has a heading for **Family information**, **Pupil information**, **Staff information** and **Site settings**. Your school’s [custom fields](database-field-management.md#adding-a-new-custom-field) are listed too. One alert may watch fields of more than one kind.
-   **Fields to include:** fields that are always shown beside a change, whether or not they changed, such as the Family Admin Number. Only fields of the changed record are shown: an included family field appears beside a change to a family, but not beside a change to a pupil.

![The What it looks for section of a change log alert copy, with a family’s residential address fields chosen in Fields to watch and the Family Admin Number chosen in Fields to include.](assets/screenshots/change-log-notifications/change-log-notifications-02.png)

> [!TIP]
> To test an alert, set **Minutes between sends** to 5, switch the copy on and change one of the fields. Once you are happy with it, choose a longer time. ADAM only reports changes made after the copy was switched on.

## What the Alert Shows

The alert has a table for each record that changed, under the name of the family, pupil or staff member. Each change shows the **Field**, its **Old value** and **New value**, and who made it, in the **Changed by** column. Any included fields follow under **Included information**.

Changes that ADAM makes itself are listed too, and name the process that made them: **ADAM upgrade**, **ADAM scheduled task**, **ADAM command line** or **ADAM background job**. A change that another program made through ADAM’s API names the API token, as **API:** followed by the token’s notes (see [Changes Made Through a Token](api-access-to-adam.md#changes-made-through-a-token)).

If ADAM was unable to send for a while, it looks back at most seven days.

## Who May Receive It

A staff member receives a change log alert only if they hold one of these permissions:

-   **Receive change log alerts**, under **Site Admin → Change Logs**, which gives no other access to the change log;
-   **View Pupil information change log**, **View Family information change log** or **View Staff information change log**.

Some fields are marked as sensitive, such as a staff member’s ID number, or a custom field that your school marked as sensitive. A change to a sensitive field reaches only the recipients who may view the change log of that kind of record: **View Staff information change log** for a staff field, for example. The same applies to every change in an alert that includes a sensitive field of the changed record. Email addresses and the site administrator are not checked against permissions, so take care when you send them sensitive fields.

Change log alerts are managed with the **Manage change log alerts** permission, or **Manage all staff alerts**.

## Watching Site Settings

As well as fields, you can watch your **site settings**. The **Site settings** heading in **Fields to watch** lists every setting that can be watched.

![The Fields to watch box of a change log alert copy with “backup” typed in, listing the matching settings under the Site settings heading.](assets/screenshots/change-log-notifications/change-log-notifications-03.png)

> [!NOTE]
> Secret settings, such as passwords, are left out of this list, so their values are never included in an alert.

To review setting changes afterwards, super administrators can see the complete audit trail on the **Site settings history** page. See [Change History Reports](change-history-reports.md) for details.
