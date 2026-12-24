---
description: Which SMS providers ADAM supports, how to connect a ZoomConnect or SMSWeb account to ADAM, and how to check how many numbers can receive SMSs.
---

# SMS Services

ADAM uses three third party service providers to send SMS messages from the [Messaging Centre](messaging-centre.md). These are:

-   SMSWeb: [http://www.smsweb.co.za](http://www.smsweb.co.za)
-   ZoomConnect: [http://www.zoomconnect.com](http://www.zoomconnect.com) 
-   SMSGuys: [http://www.smsguys.co.za](http://www.smsguys.co.za) 

The three service offer different pricing models and it is up to the school which model they wish to use.

Schools must sign up for an account directly with the provider and purchase credits directly from them. ADAM merely passes the messages to your chosen provider at which points your credits are deducted and the messages sent.

## SMSWeb Setup

Please let us know if you are setting up an SMSweb account and we will gladly assist!

### Configuring the SMS Service

On signing up with SMSweb, they will provide you with a username and password. These details should be entered into the site settings (see [Changing Site Settings](changing-site-settings.md#changing-site-settings)).

> [!WARNING]
> Check to see which teachers have the [permissions to send SMS messages](security-administration-for-staff.md) and that they are aware of the school’s policy for communicating with parents.

## ZoomConnect Setup

Part of the process of signing up to ZoomConnect will provide you with a username and password to access the ZoomConnect portal.

Begin your signup process at [https://www.zoomconnect.com/](https://www.zoomconnect.com/) 

### Before you begin

Your ADAM server will need unhindered web access to the internet in order to be able to communicate with the ZoomConnect servers. The message transfer happens using normal HTTP/HTTPS calls and so your firewall needs to be configured to allow that traffic.

> [!WARNING]
> If you host your own ADAM server: Note that ADAM will run on your server as a system service and so any firewalls that require authentication, even if that happens transparently, will generally not allow this traffic through. In these instances, whitelisting the ADAM server’s IP address may be necessary.

### Configuring ZoomConnect

-   Log into the ZoomConnect portal, which you can find at: [https://www.zoomconnect.com/zoom/login](https://www.zoomconnect.com/zoom/login) 
-   Click on the “Company Name” at the top right of the screen. A dropdown list will appear. Select the “Developer settings” from this list:

![The ZoomConnect portal header, with an arrow pointing to the company name drop-down at the top right](assets/screenshots/sms-services/sms-services-03.png)

And then:

![The company name drop-down in the ZoomConnect portal, with Developer settings highlighted among Manage team, Email settings, General settings and Optout management](assets/screenshots/sms-services/sms-services-04.png)

-   You will need to make a note of the API token which will be used later in ADAM. This will be a long text value. It is advisable to copy-and-paste this value directly rather than copy it manually. **If you do not see an API token present**, click on the button to “Regenerate” API token.

> [!WARNING]
> It is important to note that, once you have configured ADAM with this API token, if you choose to regenerate it in future, ADAM will no longer be able to communicate with the ZoomConnect server until such time as you configure ADAM with the new token. This process is discussed in [Configuring ADAM](#configuring-adam).

-   In the “Message Forward URL”, enter the public URL for your ADAM server, followed by the following: **/api/zoomconnect/reply.php**

-   **Example:** https://demo.adam.co.za/api/zoomconnect/reply.php

-   In the “Delivery Report URL”, enter the public URL for your ADAM server, followed by the following: **/api/zoomconnect/delivery.php**

-   **Example:** https://demo.adam.co.za/api/zoomconnect/delivery.php

-   Save the settings.

![The ZoomConnect General Developer Settings, with the Message forward URL ending in /api/zoomconnect/reply.php, the Delivery report URL ending in /api/zoomconnect/delivery.php, Limit sending to and the Save button](assets/screenshots/sms-services/sms-services-06.png)

### Configuring ADAM

-   From the “Administration” tab, open the “Site Settings”, and navigate to the “Communications” tab.
-   Under the “Communications” heading, look for the “Enabled Communications Modules” setting. Ensure that ZoomConnect is selected. You may wish to disable SMSWeb, unless you are using both systems. Hold down “Ctrl” to select additional modules and deselect modules.

![The Enable Communications Modules list in the ADAM site settings, with ZoomConnect SMS and Email selected and SMSweb not selected](assets/screenshots/sms-services/sms-services-07.png)

-   Find the heading “SMS General Settings” lower down on that page and change the “Default SMS Module” to “ZoomConnect”.

![The SMS General Settings in the ADAM site settings, showing the SMS Header field and the Default SMS Module list with ZoomConnect SMS selected](assets/screenshots/sms-services/sms-services-08.png)

-   Scroll to the bottom to the heading “SMS Providers”.
-   In the field “ZoomConnect Email Address”, type in the email address associated with your ZoomConnect account.
-   In the field “ZoomConnect API Key”, paste in the API token that you copied from the ZoomConnect website. Note, again, that if you regenerate the API token in the ZoomConnect website, you will need to paste the new token here before it will work again.

![The SMS Providers settings in ADAM, showing the SMSweb Username and Password fields and the ZoomConnect Email Address, ZoomConnect API Key and ZoomConnect Low Balance Threshold fields filled in](assets/screenshots/sms-services/sms-services-09.png)

-   **Save** the Settings
-   On the “Administration” tab, under the heading “Messaging Administration”, look for the option “**Edit messaging permissions**”.
-   This page allows you to decide which modules each group is allowed to use and to send to which particular set of users.  Ensure that the appropriate groups are given the appropriate permissions under the “ZoomConnect” settings. You may wish to remove any settings from other SMS modules while you are there.

![The Edit Messaging Privileges page, a grid of tick boxes for each security group under SMSweb, ZoomConnect SMS and Email, each split into Staff, Pupils and Families, with the Save changes button](assets/screenshots/sms-services/sms-services-10.png)

-   **Save** the changes.

### Replies to SMS Messages

When somebody replies to an SMS that was sent through ZoomConnect, ADAM emails the reply to the staff member who sent the SMS. This needs the “Message Forward URL” described in [Configuring ZoomConnect](#configuring-zoomconnect).

The email names the person the SMS was sent to. For an SMS to a parent, this is the parent it was addressed to, even if both parents have the same cell number or the number has changed since. For older messages, from before ADAM recorded which parent an SMS was sent to, ADAM looks for the parent by cell number. It then names the primary parent if both have the same number, and “Unknown” if neither parent has that number any more.

The wording of the email is the **SMS Reply Message** template (see [Email Message Templates](email-message-templates.md)).

## SMSguys Setup

@todo - Please lest us know if you are setting up an SMSguys account and we will gladly assist!

## SMS Statistics Report

A statistics report is available to see how many cell numbers on your system are enabled to receive SMS messages from the [messaging centre](messaging-centre.md). To see the report, navigate to “Administration” and under the “Database administration” heading, click on “View SMS statistics”.

![The SMS Data Report, showing the counts of Unique Parent Numbers, Unique Pupil Numbers, Unique Family Numbers and Staff Numbers, with a note that the family total can be less than parents and pupils added together](assets/screenshots/sms-services/sms-services-11.png)

The report lists the total number of *unique* parent numbers and pupil numbers. Note that where numbers have been duplicated (e.g. mum’s cell number entered as the pupil’s cell number), this will be detected by the system and only one SMS sent per batch. It is for this reason that the parent numbers added to the pupil numbers do not necessarily add up to the “Unique family numbers” total.

## Sending SMS Messages

Sending SMS messages is done through the messaging centre. Please see more information about [Messaging Centre](messaging-centre.md).
