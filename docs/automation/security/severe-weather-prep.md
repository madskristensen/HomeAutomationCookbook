---
layout: automation
date: 2026-12-23
last_modified_at: 2026-12-23
image: /assets/img/social/recipes/security/severe-weather-prep.png
title: Prepare the house when a severe weather alert arrives
description: Get ready before a storm hits. When a severe weather alert arrives, close smart blinds, check doors and windows, top up backup power if supported, and get a prep checklist.
keywords: severe weather automation, storm alert smart home, close blinds high wind, backup battery weather alert, weather alert checklist
compact: true
tags: [security, notifications, blinds]
faqs:
  - question: Where does the severe weather alert come from?
    answer: From a weather or alert service your platform can read, such as official weather alerts for your area. Check which alert types your platform supports, and test it with a real or sample alert.
  - question: Can it charge a backup battery or power station?
    answer: Only if the backup unit can be controlled or scheduled by your platform. Many cannot. If yours cannot, keep it charged as usual and add "check backup power" to the checklist.
  - question: Does this replace weather warnings?
    answer: No. Always follow official weather warnings and local emergency instructions. This recipe only helps with a few household steps.
products:
  - job: "Know whether doors and windows are closed"
    body: "Door and window sensors. On Zigbee, the [SONOFF SenseGuard Gen2 Zigbee contact sensor](https://www.amazon.com/dp/B0GKFB3XCL/ref=nosim?tag=madsk0f-20). On Z-Wave, the [Zooz ZSE41 800LR Open/Close XS Sensor](https://www.amazon.com/dp/B09JKKLRLW/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-open-close-sensor-zse41?sca_ref=12757918.GPRWSTNoUrpgR). Z-Wave needs a Z-Wave hub, and Alexa and Google Home hubs do not speak Z-Wave."
  - job: "Close blinds or shades"
    body: "Motorized blinds or shades that your hub supports. I do not have automated blinds installed yet, so this is not a hands-on recommendation. Confirm the physical remote, wand, or wall control still works."
  - job: "Keep backup power ready"
    body: "A backup battery or power station, if yours can be controlled or scheduled by your platform. Otherwise, keep it charged and check it by hand."
---

# Prepare the house when a severe weather alert arrives


{% include content-hero.html src="/assets/img/social/recipes/security/severe-weather-prep.svg" alt="A storm cloud over a house with closed blinds and a checklist, for preparing when a severe weather alert arrives" %}

When a severe weather alert arrives, like a high wind, storm, or freeze warning, this recipe helps the house get ready. It closes smart blinds or shades, checks whether doors and windows are closed, tops up backup batteries or a power station if your platform can control them, and sends you a short prep checklist. You still follow official warnings. The house just takes care of a few steps for you.

**Best for:** Homes that get severe weather alerts and have smart blinds, door and window sensors, or backup power.

**Not for:** Replacing official weather warnings, or controlling equipment that is not meant to be automated.

## Why this exists

Severe weather often arrives while you are busy or away. A few small steps, like closing blinds before high wind or checking that a window is shut before a storm, are easy to forget.

An alert is a good moment to do those steps and to remind you of the rest. A short checklist on your phone is easier than trying to remember everything.

## Logic

<div class="automation-example">IF a severe weather alert arrives for your area
AND the alert type is one you chose (high wind, storm, freeze)
THEN close smart blinds or shades
AND check door and window sensors, and list any that are open
AND top up backup batteries or the power station, if supported
AND send a prep checklist with anything that needs attention</div>

- **Trigger:** A severe weather alert for your area.
- **Conditions:** The alert type is one you want to act on.
- **Action:** Close blinds, check openings, top up backup power if supported, and send the checklist.
- **Wait / timeout:** None. Act when the alert arrives.
- **Stop condition:** One run per alert. Ignore repeated updates for the same alert.
- **Manual override:** Open blinds, doors, and windows by hand as usual, and follow official instructions.

## Setup notes

1. Find out which weather alerts your platform can read, and which alert types are available.
2. Choose the alert types to act on, such as high wind, storm, or freeze warnings.
3. If you have smart blinds, add an action to close them.
4. If you have door and window sensors, check them and list any that are open.
5. If your backup power can be controlled, top it up. If not, add it to the checklist.
6. Write a short checklist, like "bring in outdoor items, check backup power, charge phones."
7. Send one message with the checklist and anything that needs attention.
8. Test it with a sample alert if your platform allows it.

## Platform notes

Every platform needs a source of weather alerts, the actions you want, and a way to send the checklist. Alert support varies, so check it first.

### Amazon Alexa

Alexa routines can send announcements or notifications. Whether a routine can start from a severe weather alert depends on what Alexa offers in your region. If it cannot, act on the phone alert by hand and use the checklist.

### SmartThings

Weather alert support depends on available integrations. Door and window sensors and smart blinds can be checked and controlled if they are connected.

### Hubitat

Weather alert support depends on an integration. [Rule Machine](https://docs2.hubitat.com/en/apps/rule-machine/rule-5-1) can check contact sensors, close blinds, and send a notification once an alert is available as a trigger.

### Home Assistant

Some weather and alert integrations provide alerts for your area. An automation can use them as a trigger, check sensors, and send a notification.

## Optional extras

### Freeze warning

For a freeze warning, add "protect outdoor faucets and plants" to the checklist. Do not rely on automation alone for pipes.

### Away from home

If nobody is home, send the checklist to everyone in the household, and include which doors or windows are open.

## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html) for more. Amazon and The Smartest House product links on this page are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Failure modes

- **No action when an alert arrives:** The alert type is not supported, or the filter does not match its name.
- **Repeated messages:** Updates to the same alert trigger it again. Run once per alert.
- **Blinds do not close:** The blinds are offline, or they do not support close from automation.
- **Open window not listed:** The sensor battery is dead or the sensor is offline. Check sensors regularly.
- **Backup power not topped up:** The unit cannot be controlled. Check it by hand.

## FAQ

### Where does the severe weather alert come from?

From a weather or alert service your platform can read, such as official weather alerts for your area. Check which alert types your platform supports, and test it with a real or sample alert.

### Can it charge a backup battery or power station?

Only if the backup unit can be controlled or scheduled by your platform. Many cannot. If yours cannot, keep it charged as usual and add "check backup power" to the checklist.

### Does this replace weather warnings?

No. Always follow official weather warnings and local emergency instructions. This recipe only helps with a few household steps.

## Related recipes

- [Automate blinds at sunrise and sunset](/automation/climate/blinds-sunset-sunrise.html)
- [Window ventilation notifications](/automation/climate/window-notifications.html)
- [Monitor freezer temperature and outbuilding power](/automation/notifications/freezer-temperature-power-loss.html)
- [Water leak detection alerts](/automation/security/water-leak-response.html)

{% include page-navigation.html
  left_url="/automation/security/"
  left_label="Back to safety and security automations"
  right_url="/automation/"
  right_label="View all automations"
%}
