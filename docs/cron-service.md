---
description: How the ADAM cron service runs background tasks, how to set it up on a Linux server, and how to fix cron status and Ping errors.
---

# Cron Service

The Cron service runs every minute to ensure that background process happen in ADAM. Such processes include:

1.  Regular database snapshots
2.  Processing the messaging queue
3.  Recalculating of changed marks

## The Cron Status Warning

It is important that the cron service runs regularly. If it has not run for 10 minutes or more, ADAM shows a **Cron Status** warning on the staff dashboard, the page that staff see when they log in:

![The Cron Status card on the staff dashboard, with an amber warning reading: It appears that the cron service has not run since Wednesday, 25 November 2026, at 15:25 - 3 weeks before.](assets/screenshots/cron-service/cron-service-01.png)

The warning is shown to [site administrators](security-administration-for-staff.md#site-administrator-users), and to staff who have the **See Site Warning Messages** permission (**Site Admin**). It goes away by itself once the cron service runs again.

If the cron service has never run on the server, the card says “It appears that the *cron* service has not run on this server. Has it been set up correctly?” See [Setting up the Cron Service](#setting-up-the-cron-service).

If you see the warning:

1.  Check whether ADAM is in [Maintenance Mode](server-setup-and-configuration.md#maintenance-mode). The cron service does no work during Maintenance Mode.
2.  Open [the cron log](debugging-and-error-logging.md#the-cron-log) to see when the cron service last ran.
3.  If your school looks after its own server, ask the person responsible to check that the server is running the [cron task](#setting-up-the-cron-service).
4.  If the warning stays, contact the ADAM Helpdesk ([help@adam.co.za](mailto:help@adam.co.za)). Say when the cron service last ran.

## Setting up the Cron Service

### Linux Servers

The following commands should be run to set up the crontab server by an authorised sudo user:

```bash
sudo crontab -l -u www-data > ~/tempcron
sudo sed -i "/adam\\/cron\\.php/d" ~/tempcron
echo "* * * * * php /var/www/adam/cron.php > /dev/null" >> ~/tempcron
sudo crontab -u www-data ~/tempcron
rm ~/tempcron
```

In order, these commands will:

1.  Get a list of all existing crontab services for the user www-data, stored in a temporary file called “tempcron”.
2.  Remove any lines with “adam/cron.php” in them.
3.  Add in the command to run ADAM’s cron task every minute. Note that this command assumes that there is only a single school running on the server who’s configuration is located in the “config.ini” file. If this is not the case, please contact us for more information!
4.  Load the modified cron services.
5.  Remove the temporary file.

### Windows Servers

> [!WARNING]
> ADAM is not supported on a Windows server.

## Ping Process

One of the background tasks that cron keeps running is the Ping process. Every so often, ADAM contacts our Ping server to report certain statistics, to check for updates and to validate the current server’s licence to operate.

Mostly, there is nothing to do - the Ping process does not normally require any human intervention!

However, if you see any errors on the login landing page relating to the ping service, administrator intervention may be necessary.

![The ping error on the login page, reading: ADAM has not been able to contact the Ping server for at least 4 hours. This could mean that ADAM does not have the required internet access.](assets/screenshots/cron-service/cron-service-05.png)

This error will show if ADAM is not able to contact the Ping server for at least 4 hours.

### Things that can go wrong with the ping process

#### The ADAM server has no internet access

If the ADAM server is not able to connect to the internet, it cannot contact the Ping server and thus cannot validate the operating licence.

ADAM cannot validate the licence at least once in the preceding 7 day window, ADAM will assume that the licence has expired and block access to the server.

#### The Cron Process is not running

If the cron process is not running, then the Ping process cannot run. Check for [the Cron Status warning](#the-cron-status-warning) on the staff dashboard.

#### The ADAM Server is not able to query DNS

If the ADAM server cannot lookup the IP address of the Ping server, it won’t be able to contact the server. If this is the case, ADAM will often be unable to send email. Check that mail can be sent from the ADAM Messaging Centre.

#### The Ping Server may be down

You can check on the status of the Ping server here: [https://status.adam.co.za/780189792](https://status.adam.co.za/780189792)
