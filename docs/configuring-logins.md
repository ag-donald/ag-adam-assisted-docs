---
description: How administrators set up staff, parent and pupil logins in ADAM, including Active Directory, Google and Microsoft Sign-In and login notifications.
---

# Configuring Logins

All login configurations take place in the Site Settings. These can be accessed from the “Administration” tab, under the “Site Administration” heading, by clicking on the “Edit site settings” option. Once in the site settings, click on the “Security” section.

## Login Security

The login security settings are on the **Security** tab of the Site Settings (**Administration → Site Administration → Edit site settings**). The settings on this tab are grouped under headings. The **Login Settings** heading controls how long a login lasts and what happens when somebody repeatedly gets a password wrong.

![The Login Settings section of the Security tab, showing the login time out, remembered machines, login emails, the three Lockout settings and the Remember Me duration, each with help text](assets/screenshots/configuring-logins/configuring-logins-01.png)

-   **Login time out**: the number of minutes that a user can be inactive before ADAM logs them out. Closing the web browser does not log a user out.
-   **Remember logged-in machines for**: how long ADAM remembers that a user has logged in on a computer. This is used for [login notifications](#login-notifications) and for [two-factor authentication](two-factor-authentication.md#two-factor-authentication).
-   **Send login emails for new devices**: turns [login notifications](#login-notifications) on or off.
-   **Lockout: failed attempts allowed**: how many times the wrong password can be entered for one username before ADAM blocks logins for that username.
-   **Lockout: counting window (minutes)**: the period over which ADAM counts the failed attempts. A successful login starts the count again.
-   **Lockout: duration (minutes)**: how long the username stays blocked. Until then, ADAM refuses every login for that username, even with the correct password. The lockout does not affect other users on the same network.
-   **"Remember Me" Duration**: how long ADAM keeps a user logged in on a computer when they tick “Remember my login on this computer” on the login page. The login time out does not apply to these logins.

The other headings on the tab include the settings discussed under [Configuring Active Directory Authentication](#configuring-active-directory-authentication), [Google Sign-In](#google-sign-in-for-staff-and-pupils), [Microsoft Sign-in](#microsoft-sign-in-for-staff-and-pupils), [Parent Logins](#parent-logins) and [Pupil Logins](#pupil-logins).

## Staff Logins

The staff login option is always available from the main login screen. Staff will enter their usernames and passwords here. ADAM will then consider how that staff member is to be authenticated and pass the login credentials to the authentication mechanism.

ADAM can either authenticate staff using its local database and a locally stored password, or by sending the login details to an Active Directory LDAP server.

An internal password asks ADAM to manage a password for the teacher concerned. The other option, “Active Directory LDAP Authentication”, relies on another server being available. If a staff member has this method selected, then ADAM will simply use that server to perform a login using the details that the user provides. If the server accepts the login, then ADAM, in turn, allows the login.

This helps users by reducing the number of passwords that they need to remember. In the case of Active Directory, login policies that block users from after a number of incorrect attempts are also enforced. This increases the security of your data.

The authentication method for each staff member is set in their staff information and the school can have any combination of the different authentication methods. Where to find a staff member’s login name, and how to set up and reset their password, is explained in [Staff Logins and Passwords](staff-passwords.md#staff-passwords).

### Setting an authentication method

Each staff member has their own authentication method: **Internal Password**, **Active Directory Server**, **LDAP Server** or **Suspended**.

> [!WARNING]
> To change a staff member’s authentication method, click on the **Staff** tab and, under the **Staff Administration** heading, click on **Edit a staff member’s details**. Choose the staff member. The **Authentication Method** is in the **ADAM Access** section, near the bottom of the page:

![The ADAM Access section of the Edit Staff Member page, showing the User Name field and the Authentication Method options](assets/screenshots/staff-passwords/staff-passwords-01.png)

### Configuring Active Directory Authentication

When a user logs into ADAM, ADAM attempts to log in to the Active Directory server's **LDAP service** using the user's credentials. If the credentials are accepted, then ADAM allows the login. If the credentials are not accepted, then ADAM denies the login.

In order for ADAM to process Active Directory LDAP authentication, it must be pointed to an Active Directory server with appropriate settings.

In **[Site Settings](changing-site-settings.md)**, under the **Security** tab, scroll down to the **Authentication Provider: Active Directory** section.

-   **AD Account Name Suffix**: This is set to the domain suffix. This is normally a string starting with “@” followed by the domain name. E.g. @myschool.local
-   **AD Domain Controller**: This is the IP addresses of domain servers which should be consulted. Multiple values can be separated with commas.

> [!WARNING]
> Providing multiple IP addresses does not provide a _failover_, but rather a _load balancer_. An IP address is chosen at random from this list. For example, if one of your two servers is down, 50% of logins will fail.

-   **Use Secure LDAP Connection**: Strongly advised to select this, especially if your server is hosted on the wider internet. Otherwise, passwords will be sent over the wire in plain text.
-   **AD Server Has Self-signed Certificate**: Tell ADAM whether it should check for a valid signature or not - if self-signed, ADAM won't check.

To associate an account on ADAM with a user account in Active Directory, the user must have the same username set in ADAM as they would use in Active Directory. The following procedure is followed on login:

1.  ADAM checks that the username entered matches a staff member in the database.
2.  Then ADAM will check that the staff member in question is “current” – that is, their start date is in the past, and their end date is in the future.
3.  Then ADAM takes the username and password that were provided and attempts a login on the Active Directory LDAP server. If the Active Directory LDAP server grants access, the username and password that were supplied must be correct and ADAM will grant the login.

Access is only granted if all three steps can be followed.

> [!NOTE]
> ADAM cannot tell, in this instance, why a user's credentials might have been denied. Common reasons include a) an incorrect password, b) a locked user account or c) a forced password change is pending (because this cannot be done over LDAP, the login is denied).

### Configuring Internal Passwords

Sometimes, especially for temporary staff members, it is easier to create an internal password within ADAM. If your school has an Active Directory server, it is usually better to use [Active Directory authentication](#configuring-active-directory-authentication): staff then have one password to remember, and your network’s own password rules apply to it.

An internal password can be set when the staff member is created. Alternatively, a password can be set and changed using the “**Change another staff member’s password**” option on the “**Staff**” tab, under the “**Security**” heading. See [Resetting a staff member’s password](staff-passwords.md#resetting-a-staff-members-password).

> [!WARNING]
> Note that ADAM irreversibly encrypts the passwords that it stores according to currently recommended guidelines. To this end, we encrypt the passwords and store them as “salted hashes”. This dramatically increases the difficulty of brute-force cracking the passwords. This does mean that it is essentially impossible to tell what the password is. More information here: [Security Administration](security-administration-for-staff.md#security-administration-for-staff) and here [https://en.wikipedia.org/wiki/Salt\_(cryptography)](https://en.wikipedia.org/wiki/Salt_\(cryptography\))

### Allowing staff to change their own passwords

If staff use internal passwords, administrators should ensure that they belong to a permission group that gives them the ability to change their passwords (this is not needed with other login mechanisms, since ADAM never stores those passwords and thus cannot change them). For more information on changing permissions, see the section “[Security Administration](security-administration-for-staff.md#security-administration-for-staff)”.

Staff can change their passwords by clicking on the “**Staff**” tab and then looking under the “**My Account**” heading. An option should appear there to “**Change your password**”.

In the window that appears, the user will have to type in their existing password, and their new password *twice* for confirmation:

![The Change Your Password page, with Current password, New password and Confirm new password fields and a Change password button](assets/screenshots/configuring-logins/configuring-logins-07.png)

The password is finally changed by clicking on the “Change password” button.

## Google Sign-In for Staff and Pupils

Schools that make use of Google’s Workspace for their email, can make use of the “Sign-In With Google” service to authenticate staff and pupils to ADAM. This is a secure login method that makes use of OAuth2 technology to provide secure, passwordless logins that are protected by Google’s security.

### Requirements

8.  Your server must be authorised to conduct logins *before* you enable Google Sign-In. Google will reject all sign-in attempts if the server has not been properly authorised to log in your users. Please contact us at [help@adam.co.za](mailto:help@adam.co.za) to request authorisation and wait for confirmation before continuing with the final step of enabling Google Sign-In.
9.  Your staff and pupils must have their Google Workspace addresses included as their **work or school email addresses**. This email address must match their Google Workspace account. Note that users who have email aliases stored in ADAM may not be able to sign on using Google Sign-In. ADAM also refuses a Google account whose email address Google has not verified.
10.  Enable Google Sign-in for either Staff, Pupils or both. This is done in the Site Settings, on the **Security** tab, under the heading “**Authentication Provider: OAuth**” - don’t forget to save the settings!

![The Authentication Provider: OAuth section of the Security tab, with Enable Google Sign-In for Staff and for Pupils set to Yes and the Microsoft Sign-In and Skip ADAM Two-Factor settings set to No](assets/screenshots/configuring-logins/configuring-logins-08.png)

Once saved, a “Sign-in with Google” link will appear on the login screen:

![The login screen, showing a Sign-in with Google button under Log in with External Services, above the Login Name and Password fields](assets/screenshots/configuring-logins/configuring-logins-09.png)

Click on the logo to begin the login process. If required, Google will ask you for username and passwords to get access to ADAM.

## Microsoft Sign-in for Staff and Pupils

Schools that make use of Microsoft 365 for their email, can make use of the “Sign-In With Microsoft” service to authenticate staff and pupils to ADAM. This is a secure login method that makes use of OAuth2 technology to provide secure, passwordless logins that are protected by Microsoft’s security.

### Requirements {#microsoft-sign-in-for-staff-and-pupils-requirements}

1.  Your server must be authorised to conduct logins *before* you enable Microsoft Sign-In. Microsoft will reject all sign-in attempts if the server has not been properly authorised to log in your users. Please contact us at [help@adam.co.za](mailto:help@adam.co.za) to request authorisation and wait for confirmation before continuing with the final step of enabling Microsoft Sign-In.
2.  Your staff and pupils must have their Microsoft 365 addresses included as their **work or school email addresses**. This email address must match their Microsoft 365 account. Note that users who have email aliases stored in ADAM may not be able to sign on using Microsoft Sign-In.
3.  Your staff and pupils must sign in with an account that your school manages in Microsoft 365. ADAM refuses personal Microsoft accounts, such as an outlook.com or hotmail.com account. This applies even when the personal account uses a school email address, because the school cannot close such an account when the person leaves.
4.  Enable Microsoft Sign-in for either Staff, Pupils or both. This is done in the Site Settings, on the **Security** tab, under the heading “**Authentication Provider: OAuth**” - don’t forget to save the settings!

![The Authentication Provider: OAuth section of the Security tab, with Enable Microsoft Sign-In for Staff and for Pupils set to Yes and the Google Sign-In and Skip ADAM Two-Factor settings set to No](assets/screenshots/configuring-logins/configuring-logins-10.png)

Once saved, a “Sign-in with Microsoft” link will appear on the login screen:

![The login screen, showing a Sign-in with Microsoft button under Log in with External Services, above the Login Name and Password fields](assets/screenshots/configuring-logins/configuring-logins-11.png)

Click on the logo to begin the login process. If required, Microsoft will ask you for username and passwords to get access to ADAM.

If somebody signs in with a personal Microsoft account, ADAM returns them to the login page and shows this message: “You signed in with a personal Microsoft account. Please sign in with the account that your school gave you, or ask your ADAM Administrator for help.” They must sign in with their school’s Microsoft 365 account, or log in to ADAM in another way.

It is possible to enable either or both of Google and Microsoft Sign-in modules.

> [!NOTE]
> A [sandbox](sandbox-sites.md#sandbox-sites) does not offer Google or Microsoft Sign-in, even when your school has turned them on. Staff sign in to a sandbox with their ADAM password or their Active Directory or LDAP account.

## Two-factor authentication with Google or Microsoft Sign-In { #two-factor-authentication-with-google-or-microsoft-sign-in }

By default, a staff member who has set up [two-factor authentication](two-factor-authentication.md#two-factor-authentication) is asked for their six-digit code after signing in with Google or Microsoft, just as they are after signing in with a password.

If your school already requires multi-factor authentication on its Google Workspace or Microsoft 365 accounts, this means staff prove who they are twice: once to Google or Microsoft, and again to ADAM. You can tell ADAM to skip its own code for sign-ins through either service. Each service has its own setting, so you can skip the code for one and keep it for the other:

- **Skip ADAM Two-Factor Authentication for Google Sign-In**
- **Skip ADAM Two-Factor Authentication for Microsoft Sign-In**

![The two Skip ADAM Two-Factor Authentication settings, both set to No, with their help text](assets/screenshots/configuring-logins/configuring-logins-12.png)

Both are found in the Site Settings, on the **Security** tab, under the heading “**Authentication Provider: OAuth**”. Both start on “No”. Set one to “Yes” and save the settings to turn it on.

> [!WARNING]
> Only turn one of these on if your Google Workspace or Microsoft 365 requires multi-factor
> authentication for **every** staff account. ADAM cannot check this for you. If a staff
> member’s Google or Microsoft account is protected by a password alone, turning this on means
> that anyone who learns that password can sign in to ADAM as them.

Skipping the code changes less than it might seem:

- Staff must still set up two-factor authentication when your school requires it. The code is skipped for Google or Microsoft sign-ins only, and a staff member’s ADAM password still works. When someone signs in with a password, ADAM still asks for the code.
- Staff with elevated permissions are always asked for their code, whatever these settings say.
- Pupils are not affected, because ADAM does not ask pupils for a two-factor code.

## Parent Logins

If your ADAM website does not show “Parent Login” on the Login tab, then you will need to adjust the permissions assigned to the group “Logged Out”. These steps are not needed by most servers.

1.  On the “Administration” tab, under the “Staff Groups” heading, click on the option to “Manage staff groups”.
2.  Edit the permissions of the group “Logged Out” by clicking on the “permissions” option.
3.  On the “Login” tab, click on the check-box next to the “Parent Login” option.

Note that simply allowing the menu option to appear will not automatically allow parents to log in.

Parent logins can be enabled on the “Site Settings” page (Administration / Site Administration / Edit site settings), in the “Pupil & Family Access” section of the “Security” tab. Once there, the “Allow family logins?” option should be set to “Yes”.

The ADAM database requires three pieces of information to allow parent logins:

1.  Their ID or passport number
2.  Their cellphone number
3.  A valid email address that they can receive mail on.

The first time that a parent logs into ADAM, they will be required to enter the ID number (or passport number) and their cell numbers. If ADAM finds matching records in the database, it will send the parents an email with a link to reset their passwords.

Subsequent logins will require their ID number and their recently set password.

> [!WARNING]
> We have compiled a separate document with [instructions for parents](https://docs.google.com/document/d/1vHiaDoheupdosNEEv32az8MjiVfSFUNmRiAk3TBZuuo/edit) that you can modify for your needs.

Parents cannot sign in to a [sandbox](sandbox-sites.md#signing-in-to-a-sandbox), whatever these settings say.

Permissions for parents are determined by [pupil login groups](security-administration-for-families-and-pupils.md#security-administration-for-families-and-pupils).

## Pupil Logins

If your ADAM website does not show “Pupil Login” on the Login tab, then you will need to adjust the permissions assigned to the group “Logged Out”. These steps are not needed by most servers.

1.  On the “**Administration**” tab, under the “**Staff Groups**” heading, click on the option to “**Manage staff groups**”.
2.  Edit the permissions of the group “Logged Out” by clicking on the “permissions” option.
3.  On the “Login” tab, click on the check-box next to the “Pupil Login” option.

Note that simply allowing the menu option to appear will not automatically allow pupils to log in.

Pupil logins can be enabled on the “Site Settings” page (Administration / Site Administration / Edit site settings), in the “Pupil & Family Access” section of the “Security” tab. Once there, the “Allow pupil logins?” option should be set to “Yes”. The authentication method given to new pupils is the “Default Pupil Login Method” setting, in the “Pupil Defaults” section of the “Pupils & Families” tab.

> [!WARNING]
> The authentication method used for pupils is a global setting and cannot be controlled individually. They can make use of the Active Directory LDAP Authentication as used and described in the Staff Logins section.

Pupils cannot sign in to a [sandbox](sandbox-sites.md#signing-in-to-a-sandbox), whatever these settings say.

Permissions for pupils are determined by [pupil login groups](security-administration-for-families-and-pupils.md#security-administration-for-families-and-pupils).

## Login Notifications

ADAM can send a login notification to any user (staff, pupil or parent) to notify them of their login to the system. To prevent ADAM from notifying them of every login, ADAM can be configured to send notifications only when they log into a new computer.

To allow this to happen, ADAM stores a cookie on the computer with an expiry date set long into the future. At each login, the cookie is sent with the login request. ADAM can thus tell whether the user has logged onto that machine before or not.

ADAM sends a notification under the following circumstances:

1.  Login notifications must be turned on in the **Site Settings**; and
2.  The user has a valid email address configured; and
3.  Either:

1.  The user logs onto a computer that they have not logged into before; or
2.  It has been a set number of days (configured in **Site Settings**) since the user first logged into that computer.

> [!WARNING]
> Note that if a user clears all their browser cookies, ADAM will interpret this as the user logging on to a new computer. The only affect that this will have is that a notification will be sent warning them.

### Changing Login Notification Settings

In the **Site Settings**, navigate to the **Security** tab and scroll down to the section **Login Settings**. Set **Send login emails for new devices** to “Yes” to turn the notifications on. The setting **Remember logged-in machines for** decides how many days pass before ADAM notifies a user again about a computer that they have used before.

### Login Notification Emails

You can change the wording of this email, and of the emails that ADAM sends once its link has been used, in the [Email Message Templates](email-message-templates.md#email-message-templates) under the **Login** heading.

The login notification email appears as follows:

![A Login Notification email giving the time, date and IP address of a successful login, a link to click to prevent further logins if it was not you, and a note that it is sent on a new computer or after 30 days](assets/screenshots/configuring-logins/configuring-logins-15.png)

The email contains a link for a user who did not log in themselves. What the link does depends on the kind of user.

**Staff and pupils:** the link suspends the account. It logs out all currently logged in instances of the account (throwing a possible intruder out of the system) and prevents any future logins.

> [!WARNING]
> An ADAM Administrator will be required to allow access for a staff member or pupil again. When a user account is blocked in this fashion, their **Authentication Method** in their profile is set to **Suspended**. It would thus need to be changed to reflect their actual authentication method (normally either **Internal Password** or **Active Directory Server**).

**Parents:** the account is not suspended. ADAM logs the family out on that computer, replaces the password and removes the [passkeys](passkey-authentication.md) of each parent of that family who has logged in there, even if they have since logged out. Each of those parents receives an email with a link to choose a new password, and can log in again once they have done so. An administrator does not have to do anything.

If there is nothing for the link to change, for example because it was already used, ADAM says “Nothing was changed”. A user who still thinks that somebody else can get into their account must contact the school straight away.
