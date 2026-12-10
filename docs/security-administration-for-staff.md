---
description: How staff permissions work in ADAM, and how to create staff groups, set their permissions and members, and audit who can do what.
---

# Security Administration for Staff

## Security Principles

ADAM has a two-tiered permission system for staff.

1.  Site Administrative Users
2.  Normal Users

### Site Administrator Users

Within the site administrative users, two types exist: these are effectively hidden and visible users. Hidden users are administrative users who are not (generally speaking) employees of the school. This might include a generic “admin” user, for example. The visible admin users are normally also teachers at the school.

**The site administrator has, automatically, access to every feature and function in ADAM. It is not possible to block any features from an administrative user and thus this permission should be granted with great care.**

Administrative users can only be created by written request to the ADAM support staff. Requests should be made by the school principal or an authorised staff member. Please allow 2 working days for such permission changes.

### Normal users

Normal users, on the other hand, have no automatic access to the system and permissions must be assigned to them. To save administrative overhead, some of these permissions are assigned automatically, and others must be assigned manually.

Permissions are never assigned directly to a user. Instead, permissions are assigned to a security group and then users are either added or removed from groups. A group can have many permissions assigned to it, and a staff member can be assigned to many groups.

> [!WARNING]
> Parents and Pupils use a separate authentication system and so there is no chance that parents will be able to get access to information that has not specifically been approved for parent access.

## Security Group Principles

### Additive Permissions

Permissions in ADAM are “additive”.

If a user belongs to a group that grants a specific permission, it cannot be taken away by the fact that a user also belongs to another group. It is not possible to specifically deny or remove a permission from a user based on their group membership.

To remove a permission from a user, they must be removed from the group (or groups) that assign them those permissions.

### Default Permissions

Security groups can be set as “default” groups, with the **Initial permissions** option. Any new users that are added automatically become members of groups that are set as “default”. One default group will exist on any new installation of ADAM called “General Teacher”. This assigns normal permissions to staff.

You may wish to revise the permissions that this group is assigned.

On a new installation of ADAM, the groups that ADAM creates come with [notes](#adding-a-new-staff-group) that describe what each group is for. They are a starting point: once you change a group’s permissions, update its notes to match.

## Managing Security Groups

Security Groups can be managed from the “**Administration”** tab by clicking, under the “**Staff Groups”** heading, on the “**Manage staff groups”** option.

### Adding a new Staff Group

At the top of the page is a link to “**Add new Staff Group**”.

The following screen should appear:

![The Add Staff Group form, showing the Group name and Notes fields, the Initial permissions, Show this staff group to general users and This group has permissions assigned options, and the Save this Staff Group button](assets/screenshots/security-administration-for-staff/security-administration-for-staff-02.png)

The **Group name** can be anything you like, up to 50 characters. Enter something that will tell you about what permissions the group assigns. This will help you later when you determine which groups you need to add a staff member to.

> [!WARNING]
> We recommend using a description of the “role” that permission groups will provide users. For example, instead of creating a permission group that describes a “person” (e.g. not “Jane’s Permissions”, nor “secretary permissions”) rather create a group that link to specific function such as “SMS Sender” or “Report Editing”.

> [!NOTE]
> Remember that people can belong to as many groups as you like.

Use **Notes** to describe what the group is for and who should belong to it. The group name is kept short, so the notes are the place for the detail: which tasks the group allows, and which staff it is meant for. Notes can be up to 1000 characters long. Anyone who later manages the groups can read them when they edit the group. The notes are not shown in the list of groups.

The option for **Initial permissions** says whether you want all new users to automatically become a member of this group. Note that setting it to “Yes” will *only* affect new users and any existing users will *not* be a member of this group until they are manually added.

The option **Show this staff group to general users** allows teachers to use this group to control access to pupil comments and other such areas in ADAM. You can probably leave this set to “No” for most groups.

The option **This group has permissions assigned** makes the group a restricted group. Only staff with the **Manage Staff Group Membership to restricted groups** permission see this option, and only they can edit a restricted group or change its members. As a good rule, if the group is going to be used for permission assignment (as opposed to creating a group to use for easy messaging and list printing of specific staff), then set this option to “Yes”.

Once you’ve named your group and chosen the settings, click on **Save this Staff Group**.

### Editing a group

Click on the **edit** link next to a group to change its name, notes and settings (see [Adding a new Staff Group](#adding-a-new-staff-group)). The edit screen is also where you read a group’s notes.

Every change to a group, including a change to its notes, is recorded in the [Group Change Audit](change-history-reports.md#group-change-audit).

### Disable a group

If you wish to disable a security group so that it cannot be chosen as a new group and to ensure that the permissions that it assigns are ignored, simply click on the “**disable**” link next to the group. The group will move out of the top list into a list below with the heading “Disabled Staff Groups”. You can re-enable the group by clicking on the “enable” link.

> [!WARNING]
> Note that disabling a group does not affect the membership of the group. If you re-enable a disabled group, the original members will regain the permissions that are associated with that group.

### Changing the Permissions of a Group

Navigate to the “[Manage Staff Groups](#managing-security-groups)” page.

By clicking on the **permissions** link next to one of the groups, it is possible to change the permissions that are assigned by that group.

The permissions are separated on to different tabs and under different headings. Ticking a permission will link it to the group and, of course, to any users that are members of the group.

Descriptions of each permission are given next to the permission. If you require more assistance with permissions, please contact [help@adam.co.za](mailto:help@adam.co.za) for more information about your specific query.

### Changing Membership of a Group

By clicking on the **membership** option next to each group, you will be presented with a screen similar to this:

![The Staff Group Membership page for a group, with the Registered staff list on the left, the Not Registered list on the right, the add and remove buttons between them, and the privileges assigned to the group below](assets/screenshots/security-administration-for-staff/security-administration-for-staff-05.png)

Each of the existing members of the group are listed on the left (there are two in the diagram opposite) and those who are not in the group are listed on the right.

To add members to the group, select their names from the list on the right and choose the “**<< add**” option. Their names should then move from the right to the left.

To remove, members, select their names from the list on the left and choose the “**remove >>**” option. Their names should move from the left to the right.

> [!WARNING]
> Remember that you can highlight multiple names by holding down “Ctrl” on your keyboard while you click on the names.

### Editing Group Memberships in bulk

To see which staff members are members of the groups, it can be useful to see this in a single report. This report is possibly easier to deal with when copied and pasted into a spreadsheet which will allow for more custom formatting to make the report easier to read.

Navigate to **Administration → Staff Groups → Edit group membership en masse**.

![The Mass Group Membership Changes page, a grid with a column for each staff group and a row of tick boxes for each staff member](assets/screenshots/security-administration-for-staff/security-administration-for-staff-07.png)

This screen will show all the security groups along the top of the screen, and all the staff members going down. Make any changes and click on **Save** at the bottom of the screen.

## Auditing Staff Permissions

ADAM provides a few techniques for staff to have their permissions audited and checked. Because the permissions are assigned to groups, it is important to understand that staff members get permissions by virtue of the groups that they belong to in ADAM. If a permission is added or removed from a group, it will affect all the members of that group.

Remember that site administrators do not get their permissions via the Staff Group mechanism. A site administrator is allowed to perform any action in ADAM regardless of what their permissions indicate they should be able to do. Please read more about Site Administrators in [Site Administrator Users](#site-administrator-users).

### Individual Permission Audits

To investigate the permissions of a staff member, navigate to the staff information page: **Staff → Staff Administration → Staff Info**. Search for the staff member you want, and visit the **permissions** section:

![The permissions section of a staff member's information page, showing a normal account in the General Teacher and HOD groups, the Edit group memberships link, and the assigned permissions with the granting group in italics](assets/screenshots/security-administration-for-staff/security-administration-for-staff-08.png)

With the user above, we can see that they are a “normal account” (i.e. not a site administrator) who belongs to two groups, including the “General Teacher” group.

Below the list of groups is a link, “**Edit *name*’s group memberships...**”. It opens a screen that lists the groups as tick boxes: tick the groups the staff member should belong to and click **Save changes**. The link is there even when the staff member belongs to no groups, so you can use it to give a new staff member their first group.

At the bottom is a list of permissions that are available to the teacher because of this. Next to each permission, in *italics* is the name of the group, or groups, that have assigned the permission concerned to the staff member. To remove a permission from a staff member, then either they need to be removed from the group that is assigning that permission, or the [permission needs to be removed from the group](#changing-the-permissions-of-a-group).

### Auditing Group Membership in bulk

To view the group memberships on a single screen, navigate to **Administration → Staff Groups → View group membership matrix**.

Here, a readonly view of the [mass editing screen](#editing-group-memberships-in-bulk) is shown.

It may be easier to deal with this report in a spreadsheet. You can copy and paste it there.

### Auditing Group Permissions in bulk

To view all the permissions that are assigned to all the groups in a table, navigate to **Administration → Security Administration → View group permission matrix**.

It may be easier to deal with this report in a spreadsheet. You can copy and paste it there.

### A Summary view of membership and permissions

For an easier-to-read report, although perhaps more difficult to cross-check, can be found at **Administration → Security Administration → View group permission report**. This report shows all the members of each group and all the permissions assigned to each.

![The Staff Group Membership and Privilege Report, listing the members of a group and the privileges assigned to it](assets/screenshots/security-administration-for-staff/security-administration-for-staff-09.png)
