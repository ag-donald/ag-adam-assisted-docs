---
description: How to set up pupil permission groups in ADAM that control what pupils and parents see in the portal, and how to assign pupils to them.
---

# Security Administration for Families and Pupils

While the heading of this section refers to “Families and Pupils”, in fact, it is *only pupils* that are assigned login permissions. The permissions are then assigned to them or their parents. Thus an important point to note at the start is that it is not possible to set up different access for different parents of the same pupil. That means that if one parent can see the pupil’s profile, all the pupil’s other parents will see the same information for that pupil. This is also true for pupils linked to multiple families.

## Login Group Principles

Unlike [staff permissions](security-administration-for-staff.md#security-administration-for-staff), pupils can only belong to one security group. This can be changed individually, per pupil, or can be set for a whole class. Note that giving staff permissions to change permissions for a whole class should be cautioned against since they might inadvertently override a permission group for an individual that they might not be aware of.

## Managing Login Groups

https://www.youtube.com/watch?v=Fj-2ddLxDok

Navigate to the **Pupils** tab, and under the **Security** heading is an option to **Manage permissions groups**. Clicking on this link, brings up a list of security groups:

![The Manage Pupil Permission Groups page, with the Add new Pupil Permission Group link and tables of active and disabled groups showing the number of Pupils and the edit, disable or enable, permissions and pupils actions](assets/screenshots/security-administration-for-families-and-pupils/security-administration-for-families-and-pupils-01.png)

The **Pupils** column shows how many pupils are in each group. Next to each group is an option to **edit** it, manage its **permissions**, or list its **pupils**. Above the table is the **Add new Pupil Permission Group** link.

**disable** appears only for a group that has no pupils in it. To disable a group that is in use, first move its pupils to another group:

1.  Click on **pupils** next to the group. ADAM lists every pupil in the group, with their **Current Group** and a **New Group** drop-down.
2.  Choose a new group for each pupil, or choose one group in **New permission group** at the top to set it for every pupil at once.
3.  Optionally, add **Notes** to explain the change. They are kept in the pupil’s permission group history.
4.  Click on **Save changes**.

If a pupil is a member of a disabled group, even though their login will be successful, they will not see anything when they login to ADAM.

### Adding or Editing a Login Group

The information required to add a new group is very simple.

![The Edit Pupil Permission Group form, with the Permission Group Name, Group Description, the No information messages for families and for pupils, and the Save this Pupil Permission Group button](assets/screenshots/security-administration-for-families-and-pupils/security-administration-for-families-and-pupils-02.png)

Simply provide a **Permission Group Name** and, if you wish, an optional **Group Description**. ADAM shows the description in brackets after the group’s name when staff [choose a new group for a pupil](#assigning-pupils-to-groups-individually), so use it to say what the group is for. The group name is used to refer to this group in other places in ADAM, so it is important that it is clear and conveys its meaning well.

Two **“No information”** message boxes are also shown. These messages are shown on the login screen to a user who does not have permission to see any information on their login, an example shown below:

![The portal welcome page for a logged-in user with no access, showing the warning that the profile has not been granted access to any information and asking them to contact the school](assets/screenshots/security-administration-for-families-and-pupils/security-administration-for-families-and-pupils-03.png)

If you are creating a permission group that is meant to give access to a parent or pupil, then ADAM will ignore these messages entirely as soon as one of the permissions gives permission to a parent. These messages are only displayed to a parent if no permissions are granted to the pupil.

If the group is meant to block access, then this message can provide context. It would therefore be possible to have different groups for different reasons. If a parent hasn’t paid the school fees, one could assign them to a group specifically to address that issue, as opposed to a pupil who has perhaps been suspended due to disciplinary issues.

> [!NOTE]
> Please note that if a family has multiple pupils and each has no access but from groups that have different messages, each message will be concatenated together (although no duplicate messages will be shown). Additionally, these messages will only be shown if NO pupil or family information is permitted to be shown in the profile. Where a family has multiple children and one has access but others don’t, these messages will *not* be displayed.

Once done, click on **Save this Pupil Permission Group**.

### Managing Permissions

If you click on the option to manage a group’s **permissions**, you will see a list of available pupil permissions, including any options that might be already selected for the group. Most options include a description of what they allow, but there are a few issues to note.

![The Pupil Group Permissions page for one group, with Pupils and Families tick boxes for each permission, starting with Pupil appears in portal, followed by the Academic permissions](assets/screenshots/security-administration-for-families-and-pupils/security-administration-for-families-and-pupils-04.png)

Most options in the list will have separate tick boxes for “Pupils” and “Families”. There are some exceptions to this, however, where this distinction doesn’t make sense. For example, it is never possible for a pupil to see into their parents’ document repositories or see records of communications sent to parents.

The **first option**, **Pupil appears in portal**, **is the most important** since it governs whether the pupil’s record will show in the portal or not. Everything else can be ticked (all “Pupil” and all “Family” options in the lists that follow), but the pupil will simply not appear. An example of how this might be used: in a prep school, families are allowed to see some information, but there is no reason for a prep school pupil to log in. Thus the “Pupil” option at the top would remain unticked. This means that even if they did log in, ADAM would show an error message explaining that no information is allowed to be shown.

When you have ticked the permissions that the group needs, click on **Save Permission Group** at the bottom of the page.

## Assigning pupils to login groups

When a pupil is first added to the database, their account is preemptively assigned to the default permission group as configured in Site Settings. This can be changed but be aware that this setting will only impact pupils who are added to the database *after* the change is made.

### Changing the default group

Navigate to **Administration → Site Administration → Edit site settings**. On the **Security** tab of the settings, scroll down to the heading **Pupil & Family Access** and change the setting **Default pupil & family login permissions** to reflect the appropriate group. Any [additional groups](#adding-or-editing-a-login-group) that have been added to ADAM will also show.

![The Pupil and Family Access section of the site settings, with Allow pupil logins and Allow family logins set to Yes and Default pupil and family login permissions set to RC Default](assets/screenshots/security-administration-for-families-and-pupils/security-administration-for-families-and-pupils-05.png)

Save the settings once you’re done.

If you wish to change permission groups for pupils who may already be on the system, this can either be done individually or by class. Both are discussed in [Assigning pupils to groups individually](#assigning-pupils-to-groups-individually) and [Assigning pupils to groups by class](#assigning-pupils-to-groups-by-class).

### Assigning pupils to groups individually

Navigate to the pupil’s information page and click on the “Login Permissions” section. You will see the current permission group that has been assigned to the pupil, an option to assign a new group and, below that, a history of the pupil’s permission changes:

![The Login Permissions page for a pupil, naming the current permission group, with the New Permissions Group list, a Notes box, the Update Permissions button and a history table of Date, Permission Group, Notes and Staff](assets/screenshots/security-administration-for-families-and-pupils/security-administration-for-families-and-pupils-06.png)

To assign a new group to the pupil, simply select it from the dropdown list at the top of the page, enter a note if required, and click on the “Update Permissions” button.

### Assigning pupils to groups by class

From the **Pupils** tab, look under the **Security** heading and click on the option **Change permissions groups for a class**.

Choose the class of pupils whose permissions you would like to change.

![The Change the Permission Groups for a Class of Pupils page, with the New permission group list and Notes at the top, the Save changes button and a table of Pupil, Current Group and New Group](assets/screenshots/security-administration-for-families-and-pupils/security-administration-for-families-and-pupils-07.png)

In the list that is shown, you will see the pupils’ current permission group as well as a potential new permission group that will be applied when you click on the **Save changes** button. If the “Current Group” column is blank, it is because the pupils have not yet been assigned a permission group.

You can either go and change individual pupils or use the option at the top to update all pupils to a new permission group. You can add a note, if required.

Once completed, click on the **Save changes** button.
