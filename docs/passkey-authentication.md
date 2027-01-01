---
description: How staff set up and use passkeys to log in to ADAM with a fingerprint, face or screen lock, and how administrators revoke them.
---

# Passkey Authentication

> [!NOTE]
> If you are a parent or a pupil, see [Passkeys: A Guide for Parents and Pupils](passkeys-a-guide-for-parents-and-pupils.md#passkeys-a-guide-for-parents-and-pupils), which is written for you.

## Introduction

A **passkey** is a safer, easier replacement for your password. Instead of typing in your username and password, you unlock ADAM using the same fingerprint, face recognition, or screen lock that you already use to unlock your phone, tablet, or computer.

Passkeys are stronger than passwords for two reasons:

-   There is nothing to remember, so there is nothing to forget.
-   There is nothing to type, so there is nothing to be phished, guessed, or stolen. A passkey never leaves your device.

ADAM supports passkeys for **staff**, **parents**, and **pupils**. You can continue to use your password as normal - a passkey is an extra way of logging in, not a replacement.

On the ADAM login page you will see a **Log in with a passkey** option. Clicking it will ask your device to confirm it is you (usually by fingerprint or face) and then log you in.

## What you need

To use a passkey, you need one of the following:

-   A **modern phone or tablet** with fingerprint or face unlock (for example, an iPhone with Face ID or Touch ID, or an Android phone with a fingerprint sensor).
-   A **modern laptop or desktop** with a fingerprint reader, Windows Hello, or Mac Touch ID.
-   A **hardware security key** (such as a YubiKey).

Any reasonably up-to-date device will work. You do not need to install any extra app. Passkeys are a standard feature built into iOS, Android, Windows, macOS, and all modern web browsers.

## Setting up a passkey

https://www.youtube.com/watch?v=WLXr5v4xzbQ

You can add as many passkeys to your ADAM account as you like - typically one for each device you use (for example, one on your phone and one on your work laptop).

If you signed in more than ten minutes ago, ADAM first asks you to [confirm who you are](#confirming-who-you-are).

ADAM emails you whenever a passkey is added to your account. See [I received an email about a passkey that I did not add](#i-received-an-email-about-a-passkey-that-i-did-not-add).

### If you are a staff member

Whenever you sign in **without** using a passkey — for example with your username and password — your dashboard shows a card titled “Log in with your fingerprint or face”, with a **Set up a passkey** button. Clicking it opens the Passkeys management page. From there, click **Register a new passkey**, and confirm with the device’s fingerprint, face scan or PIN. The new passkey is then listed on the management page. You will not see the card on sessions where you signed in with a passkey, so once you are logging in with a passkey on a device the prompt stays out of your way — but it will reappear if you later log in with your password (for example on a shared or public computer).

To register additional pass keys you can:

1.  Log in to ADAM as normal, using your username and password.
2.  Click the **Set up a passkey** link that appears on your dashboard. If you do not see that link, go to **Staff → My Account → Manage your passkeys**.
3.  Click **Register a new passkey**.
4.  Your device will prompt you to confirm - for example, by using your fingerprint, face, or PIN.
5.  ADAM does not ask you for a name. It names the new passkey after the device or service that stores it (for example, "Windows Hello"). If ADAM does not recognise it, the passkey is named "Passkey registered on" followed by the date.
6.  You can click on the **rename** option to give your passkey a descriptive name (for example, "My iPhone" or "Work laptop") so that you can recognise it later.

### If you are a parent or pupil

Parents and pupils have their own guide: [Passkeys: A Guide for Parents and Pupils](passkeys-a-guide-for-parents-and-pupils.md#passkeys-a-guide-for-parents-and-pupils). It covers setting up a passkey from the portal, logging in with it, renaming and removing passkeys, and what to do about a lost or new phone. Schools are welcome to send that page to parents and pupils.

In short, a parent or pupil logs in with their password and clicks **Set up a passkey** on the “Log in with your fingerprint or face” card at the top of the portal page. If the card is not shown, they click **Manage your passkeys** under the **Security** heading of the portal menu. On the **Passkeys** page, they click **Register a new passkey** and confirm on their device.

## Logging in with a passkey

1.  Open the ADAM login page on a device where you have set up a passkey.
2.  Click the **Log in with a passkey** button.
3.  Your device will ask you to confirm with your fingerprint, face, PIN, or screen lock.
4.  You will be logged in.

There is no username or password to type in. On a phone, the whole process usually takes a few seconds.

## Managing your passkeys

You can view, rename, and remove your passkeys at any time from the **Passkeys** page (**Staff → My Account → Manage your passkeys**). Each passkey is shown with its name, the date it was created, and the date it was last used.

-   **Rename** a passkey if you change the device it is on or want a clearer label.
-   **Remove** a passkey that is no longer needed - for example, if you have sold or lost the phone it was on, or left a workstation.

Removing a passkey from ADAM does not remove it from your device, and removing it from your device (for example, by resetting your phone) does not remove it from ADAM. If you replace a device, it is a good idea to both add a new passkey for the new device and remove the old passkey from ADAM.

### Confirming who you are

If you signed in more than ten minutes ago, ADAM asks you to confirm who you are before you can add a passkey or remove one of your own. This stops somebody who finds your computer unlocked from adding a passkey of their own to your account.

1.  When you click **Register a new passkey**, or confirm that you want to remove a passkey, the **Confirm your identity** page opens.
2.  Enter your **Password**. If you have set up [two-factor authentication](two-factor-authentication.md#two-factor-authentication), enter the **One Time PIN** as well. Then click **Confirm**. If you already have a passkey, you can click **Confirm with a passkey** instead.
3.  ADAM returns you to the **Passkeys** page. Click **Register a new passkey** or **remove** again. You now have ten minutes before ADAM asks again.

Renaming a passkey does not need this.

> [!TIP]
> If you sign in with Google or Microsoft and do not know your ADAM password, log out and sign in again. You then have ten minutes to add or remove a passkey without being asked for a password.

### After a password reset

Changing or resetting your password does not remove your passkeys. They can still sign in to your account.

If you have a passkey and you [reset a forgotten password](staff-passwords.md#letting-staff-reset-a-forgotten-password-themselves), ADAM opens the **Passkeys** page for you, with a message asking you to remove any passkey that you do not recognise. If you use two-factor authentication, the page opens once you have entered your code.

If you change your password in any other way, open the **Passkeys** page yourself and check the list.

## Frequently Asked Questions

### Does the school or ADAM see my fingerprint or face?

No. Your fingerprint and face recognition data never leave your device. Your phone or laptop simply tells ADAM "yes, this is the right person" - it does not send any biometric information. ADAM never sees, stores, or has access to your fingerprint or face.

### What happens if I lose my phone?

Your account is still protected, because the passkey is locked behind the phone's screen lock. A person who finds your phone cannot use the passkey without your fingerprint, face, or PIN.

If you had a passkey only on the lost phone, log in on another device using your username and password, open the **Passkeys** page, and remove the entry for the lost device. Then add a new passkey on your replacement device.

If you cannot log in at all because your only login method is a passkey on the lost phone, ask your ADAM administrator to remove your passkey so that you can log in with your password.

If you reset your password because you lost the phone, remember that the reset does not remove the passkey. You must still remove it from the **Passkeys** page.

### I received an email about a passkey that I did not add

ADAM emails you when a passkey is added to your account. The email gives the name of the passkey, the date and time, and the IP address it was added from. If you added the passkey yourself, you can ignore the email.

If you did not add it, somebody else may be able to sign in to your account, even after you change your password:

1.  Open the **Passkeys** page and remove the passkey.
2.  Change your password.
3.  Tell your ADAM administrator.

Administrators can change the wording of this email. It is the **Passkey Added** template, under **Login**, on the [Manage Email Messages](email-message-templates.md#email-message-templates) page.

### Can I have more than one passkey?

Yes. We recommend adding a passkey on each device you use to access ADAM. If one device is lost or replaced, the others continue to work.

### How is a passkey different from Two-Factor Authentication?

Two-Factor Authentication adds a one-time code on top of your password. A passkey replaces the password with something stronger.

Passkeys are generally considered more secure than a password with 2FA, because there is no shared secret that can be phished or intercepted. The passkey itself can only be unlocked on your device, by you.

The two are not alternatives, though. Staff are required to set up two-factor authentication whether or not they use a passkey, because the account's password still works and still needs a second factor protecting it. Using a passkey means you are not asked for a one-time PIN when you sign in that way.

### Can I use a passkey on a shared or public computer?

It is usually better not to. Passkeys are tied to a device, so adding a passkey on a shared computer means anyone who can unlock that computer can also log in to your ADAM account.

Use a passkey on devices that only you use. For shared or public computers, log in with your username and password as normal.

### I got a new phone. How do I move my passkey?

If your new phone is set up with the same cloud account (Apple ID, Google account, or Microsoft account) as your old phone, your passkeys may move across automatically. This depends on your cloud account settings.

The simplest approach is to treat the new phone as a new device: log in to ADAM with your username and password, add a fresh passkey for the new phone, and then remove the old passkey from the **Passkeys** page.

### The browser is not offering to save a passkey.

Very old browsers, or browsers in private or incognito mode, may not support passkeys. Check that you are using an up-to-date browser (Chrome, Edge, Safari, or Firefox), and that you are not in private browsing mode.

> [!WARNING]
> On these browsers, the **Log in with a passkey** option should be hidden on the login screen, but the menu options to manage passkey authentication may still be present, and might result in user confusion when passkey registration is not able to take place.

On a desktop computer without a fingerprint reader, the browser may offer to use your phone instead - it will show a QR code that you scan with your phone. Your phone's fingerprint or face unlock is then used to confirm the login.

Passkeys are entirely dependent on the web browser and require a compatible web browser that is able to perform its part in the authentication of users. Luckily, this includes most modern web browsers on both desktop and mobile platforms.

> [!WARNING]
> One area of incompatibility that we have seen involves mobile apps that link through to ADAM. In many instances, these mobile links open ADAM in an internal application web browser and not the device's native browser. Such "in-app browsers" are inherently handicapped by the mobile operating system for security and privacy reasons and do not support passkey authentication.

### Does my passkey work in a sandbox?

No. A passkey belongs to one web address, so a passkey made on your school’s live site does not work in its [sandbox](sandbox-sites.md#sandbox-sites). Sign in to the sandbox with your password. You can then add a new passkey in the sandbox, but it is lost when the sandbox is next refreshed.

## For Administrators

No server-side setup is required to enable passkeys. Passkey login is available to all users out of the box.

ADAM Super-Administrators can view and revoke any staff member’s passkeys via the **Manage Staff Passkeys** page (**Staff → Security → Manage another staff member’s passkeys**). The page lists only those staff who have at least one passkey enrolled. Selecting a staff member shows their passkeys with the date each was enrolled and last used; clicking remove revokes the passkey immediately. ADAM does not ask the administrator to confirm who they are first.

Removing a passkey does not prevent the staff member from continuing to log in with their password.
