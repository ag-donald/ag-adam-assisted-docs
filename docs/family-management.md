---
description: How to edit a family's details in ADAM, link children to a family, and merge, split or swap the parents in families, including non-conventional set-ups.
---

# Family Management

## Editing a Family’s Details

To edit or update a family’s details, navigate to **Families → Family Administration → Edit a family’s details**. Here, type in part of either the primary or secondary parent’s names and choose the family that you’d like to edit from the list.

After making the necessary changes to the family information, please remember to save your changes using the button at the bottom.

Each parent has an **ID or Passport Number** field. Parents use this number to log in to ADAM. Type it with or without spaces: ADAM removes the spaces from a parent’s number when it saves the family, whether it is a South African ID number or a passport number. A valid South African ID number also loses any hyphens. A parent can log in with the number typed either way.

When you type a valid South African ID number, ADAM also fills in that parent’s **Date of Birth** and **Gender**, if they are blank. It does not replace a date of birth or gender that is already saved, or one that you have changed. If you correct the ID number of a saved parent, check that both are still right. See [Date of birth and gender from the ID number](pupil-information.md#filled-in-from-the-id-number).

### Removing a parent or changing their ID number { #removing-a-parent }

Changes to a parent’s details can end their access to ADAM as soon as you save the family:

| What you change | What ADAM does |
| --------------- | -------------- |
| You clear the parent’s first name, last name **and** ID number | Logs the parent out, and removes their passkeys, connected apps, password and email addresses for this family. |
| You remove or replace only the ID number | Logs the parent out, and removes their passkeys and connected apps. Their password and email addresses stay. |
| You correct a name, or type the same ID number with or without spaces | Nothing. |

The other parent is not affected. If the same parent is linked to more than one family, the change applies to each of them.

> [!IMPORTANT]
> If you correct a parent’s ID number, tell them. They must log in with the new number, and set up their passkey again.

## Linking Children to a Family

https://www.youtube.com/watch?v=ZKH_-TT2dAY

If you are adding a new pupil to the database, once you’ve saved the pupil, ADAM will provide a short-cut link at the end of that process to add a new family or link the pupil to an existing family. However, it is not always convenient to add a family at that point. It can always be done later in the following manner.

To link existing pupils to a family, navigate to **Families → Family Administration → Link Children to a Family**.

Type in the name of the family that the pupil is to be linked to and click on the **Next** button.

![The Add Children to the Family page, with the linked pupils and each parent's relationship at the top, a list of pupils who match the family surname below, and a search for children box](assets/screenshots/family-management/family-management-01.png)

ADAM will allow you to make changes to the family structure (which we describe how to do below). After each change, it is a good idea to click on the **Update the list above** button to see the changes. Note that the changes are not made immediately and you will need to click on the **Confirm changes** button before they will be saved.

A list of currently linked pupils is shown at the top. You can untick any pupil to have them removed.

On the lower left side, a list of pupils that share the same last name as either of the parents will be shown. Simply tick any pupil to have them added to your list.

On the lower right side, you will see a search box. Here you can search for any pupil. This is useful if the child does not share the same last name as the family member (this can often be the case when one is adding an *au pair*, guardian or other contact for the pupil. Click on the **Search** button to show any pupils that match the surname you specified.

Once you’ve clicked on the **Confirm changes** button, ADAM will show a summary of the options it is about to perform on the family. It will confirm pupils that are being added and being removed from the family. You can then click on the **Save Changes** button to save these to the database.

## Deleting a Family

> [!WARNING]
> **Deleting a family is destructive and you will lose information regarding that family which cannot be easily restored.**
>
> Deleting families is only occasionally necessary when facing issues of duplication or erroneous correction. However, you should **not** be deleting families as a normal course of business. It is done on the exception, rather than as a rule.

## Merging Two Families into One

On occasion, two families might need to merge into a single family. This might be to correct a data capturing error, or to reflect two parents that are now living together.

Navigate to **Families → Family Administration → Merge two families into one**.

ADAM will ask you for two families.

It is important to note that the **primary** parent in each family will be used to make the merged family. If you need to move a **secondary** parent into the new merged family, you can either first [swap the parents](#swapping-parents-in-a-family) so that the secondary parent becomes the primary parent in the original family, or, which makes more sense, [split the family into two](#splitting-a-family-in-two) first.

The primary parent of the family that you search for first will become the primary parent in the merged family. The primary parent of the family that you search for second will become the secondary parent in the merged family. If you get these the wrong way around, you can always [switch the primary and secondary parents](#swapping-parents-in-a-family) after you’ve merged.

If a family you choose to merge has a secondary parent, that parent is separated from the primary parent before the merge takes place. For the **first** family, its secondary parent is [split off into a new family](#splitting-a-family-in-two). For the **second** family, its secondary parent stays behind in the original family and keeps that household’s existing history (its communication records and uploaded documents), while its primary parent joins the merged family. Messages that ADAM sent to one parent alone [go with that parent](#what-happens-to-messages). Please check the important notes about splitting a family in [Splitting a Family in Two](#splitting-a-family-in-two).

ADAM separates the secondary parent even if only some of their details were captured, such as an ID number, a phone number or an email address. The confirmation page then warns you: “This family has a secondary parent whose name is not complete. Please note that they will be split into a separate family before the merge.” In this case, the secondary parent moves to a new family, also when the family is the **second** one, and the household’s history follows the primary parent into the merged family.

> [!WARNING]
> When you merge two families, the communication records and uploaded documents belonging to the second family follow into the merged family rather than being lost. The parent who joins the merged family also keeps their own login and password.
>
> If you want a particular parent’s history to stay with a particular family, [swap](#swapping-parents-in-a-family) and/or [split](#splitting-a-family-in-two) the families first, so that the history sits where you want it before you merge.

![The Merge Families confirmation page, showing the Primary Parent and Secondary Parent of the merged family and the Merge families button](assets/screenshots/family-management/family-management-02.png)

Click on the **Merge families** button to merge the families.

After the merge, links that ADAM emailed to the parents earlier may no longer work. See [What Happens to Emailed Links](#what-happens-to-emailed-links).

## Splitting a Family in Two

https://www.youtube.com/watch?v=USPb4bBfNpw

From time to time, it may be necessary to separate the parents of a family, each into their own families. This might be necessary after a divorce, for example.

Navigate to **Families → Family Administration → Split a family into two**.

Type in the name of the family that needs to be split.

![The Split a Family page, explaining that each parent becomes the primary parent of a new family and the children and addresses are copied to both, with the Split button](assets/screenshots/family-management/family-management-03.png)

To confirm the operation, click on the **Split** button at the bottom of the screen.

> [!WARNING]
> Note that when first split, each family will have a copy of the same household information. It will be necessary to update this manually.

The children that were linked to the family will automatically be linked to both families.

> [!WARNING]
> The uploaded documents stay with the original family, because ADAM creates a brand new family for the secondary parent. That parent keeps their own login and password, so they can still sign in with their existing credentials.

### What Happens to Messages

Messages that ADAM sent to one parent stay with that parent. The messages that went only to the secondary parent move to the message log of the new family, and no longer show in the original family’s log.

| Message | After the split |
|---|---|
| An SMS to the secondary parent | Moves to the new family |
| An email that ADAM addressed to the secondary parent alone | Moves to the new family |
| A message to the primary parent | Stays with the original family |
| A message to the whole family, such as an email from the [Messaging Centre](messaging-centre.md) | Stays with the original family |
| An older message, from before ADAM recorded which parent it was sent to | Stays with the original family |

If your school lets parents see their messages on the portal, each parent sees the messages of their own family after the split.

### What Happens to Emailed Links

ADAM emails links to parents, to choose a password or to update the family’s details. When the parents of a family change, some of the links that were already sent stop working, so that a link cannot open the account or the details of somebody else:

| Link | Stops working when |
|---|---|
| The link to choose a password | The parent it was sent to is no longer in the same place (primary or secondary) in the same family, for example after a split, a merge or a [swap](#swapping-parents-in-a-family) |
| The link to [update the family’s details](family-detail-updates.md#family-detail-updates) | A parent leaves or joins the family: after a split or a merge, or when a parent is removed on the family’s form. Swapping the parents does not affect it |

-   **For a password**, the parent asks for a new link on the parent login page. The same applies if you corrected the parent’s ID number, or the name of a parent who has no ID number, after the link was sent.
-   **For a detail update**, the request itself stays open, so ADAM still asks the family for the update when they log in to the portal. To send a new link, use **require detail update** or **generate update link**, as described in [Flagging Families for an Update](family-detail-updates.md#from-a-family-profile).

## Swapping Parents in a Family

Occasionally, perhaps because of how information was first captured in ADAM, it may be necessary or, at the least, desirable, to swap the primary and secondary parents. It may also be necessary to swap them prior to a [merge of families](#merging-two-families-into-one).

Two swap the parents in a family, navigate to **Families → Family Administration → Swap parents in a family**.

Type in the name of the family and click on the **Next** button. ADAM will show the following confirmation screen:

![The Swap Parents in a Family page, naming the current primary and secondary parents to be swapped, with the Swap Parents button](assets/screenshots/family-management/family-management-06.png)

Click on the **Swap parents** button to make the changes in the database.

If ADAM had emailed either parent a link to choose a password, that link no longer works after the swap. The parent must [ask for a new one](#what-happens-to-emailed-links).

## Non-Conventional Family Setups

https://www.youtube.com/watch?v=qMpxDDQNeuM

### Separated parents
In the instance where the biological parents of a pupil have separated, it is advisable to keep these parents in separate families. This allows each to be addressed separately and, importantly, for new partners to be recorded in the database. Use the [Split Family](#splitting-a-family-in-two) function to separate the individuals.

### Half-siblings and merged families
Some “common” non-conventional family setups include situations, for example, where two children each have different mothers, but the same father. The same could be said for two children that have the same mother, but each has a different father. There are a thousand ways that these scenarios arise, but one thing remains true: the biological parents should have access to their children. It will vary whether other (non-biological) parents and guardians should have access to the other children.

In situations such as these, communication about the children is best directed to their biological parents, however, ADAM only allows two parents in a household and the family as a whole is linked to a pupil.

When situations like this arise, it is often most useful to separate out the three parents into individual households so that there are three, families, each with a single parent in them. In this way, the pupils can then be connected to the parents that are linked to them. The father, in our example, could be connected to both his children and the mothers could each be connected to their specific children.

You can use the [Split a Family in Two](#splitting-a-family-in-two) function, described above, to separate any joined parents into two separate families. This will create two profiles for the parent who was in both families. You can remove the duplicate with the [Delete a family](#deleting-a-family) function.

Be careful to check that each parent ends up with a single profile once you’re done. Often this scenario arises when one of the parents has been put as a family member into two households. This causes problems because ADAM won’t then allow that parent to log in because ADAM can’t tell which profile they should be using. As such, this complaint normally presents to the school as the parent not being able to log in.
