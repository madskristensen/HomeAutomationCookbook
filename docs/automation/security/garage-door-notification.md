---
cta_newsletter: "This recipe is one of the 10, along with the fake dog deterrent and the stove left on alert."
layout: automation
date: 2025-11-29
title: Garage door left open alarm and alerts
description: Get a phone alert when the garage door is left open too long, plus a bedtime check. A simple open-door alarm that alerts only; closing stays manual.
keywords: garage door open alert, garage door left open alarm, garage door notification, garage door left open, garage door sensor, garage door automation, garage door alert
last_modified_at: 2026-12-31
image: /assets/img/social/recipes/security/garage-door-notification.png
compact: true
faqs:
  - question: How long should the garage door be open before I get a notification?
    answer: Around 10 to 15 minutes works well for normal daytime use, such as loading a car. A shorter window, such as 5 minutes, makes sense at night or while the home is in Away mode.
  - question: Does this automation close the garage door?
    answer: No. This recipe only alerts. Closing stays with the normal wall control and remote, or with a complete opener and controller system explicitly designed and approved for unattended closing, as described in the paired garage-auto-close recipe.
  - question: What if I have more than one garage door?
    answer: Set up a separate automation per door, since each can have its own sensor, its own typical usage pattern, and its own appropriate delay before alerting.
quick_products:
  - name: "THIRDREALITY Zigbee Smart Garage Door Tilt Sensor"
    note: "Battery Zigbee tilt sensor that mounts on the top garage panel. Needs a Zigbee hub or an Echo with one built in."
    amazon: "B0CZP2CJXF"
  - name: "Ecolink Z-Wave Plus Garage Door Tilt Sensor"
    note: "Battery Z-Wave tilt sensor. Needs a Z-Wave hub (Alexa and Google Home hubs do not speak Z-Wave)."
    amazon: "B01MRZB0NT"
products:
  - job: "Know whether a garage door is open"
    body: "[THIRDREALITY Zigbee Smart Garage Door Tilt Sensor](https://www.amazon.com/dp/B0CZP2CJXF/ref=nosim?tag=madsk0f-20). This is the Zigbee tilt sensor I use on my garage. It reads the door's angle, so it works on the moving panel without lining up a magnet with the frame. That is why a regular contact sensor is a poorer fit. It reports open and closed without replacing the opener. It reports door position only, not whether the doorway is clear. It needs a Zigbee hub. If your hub is Z-Wave only, use the [Ecolink Z-Wave tilt sensor](https://www.amazon.com/dp/B01MRZB0NT/ref=nosim?tag=madsk0f-20)."
tags: [security, garage, notifications]
---

# Garage door left open alarm: get an alert on your phone

{% include content-hero.html src="/assets/img/social/recipes/security/garage-door-notification.svg" alt="An alert reports when the garage door remains open beyond a useful delay" %}

This recipe is the alert-only rule. Get a phone notification when the garage door has been open longer than expected, plus a check at bedtime. Think of it as a garage door open alarm on your phone. It does not cover what sensor to buy, and it does not close the door. For the sensor and mounting, use the [garage door left open sensor guide](/articles/garage-door-left-open-sensor.html). You still close the door yourself. If you want automatic closing later, read [when auto close is safe](/articles/is-it-safe-to-auto-close-a-garage-door.html) first.

**Best for:** A garage door with a sensor or smart controller that reports open and closed status to the platform.

**Not for:** A garage door with no way to report its state; add a [sensor or smart controller](/articles/garage-door-left-open-sensor.html) first. Also not for anyone looking for automatic closing; see [close a garage safely after an open-door alert](/automation/security/garage-auto-close.html) for that, and its required precautions.

## Why this exists

A garage door left open is an easy thing to forget about, whether it was left open while unloading a car or simply overlooked before bed. A notification after it has been open longer than expected catches this before it becomes a security or weather problem, without moving the door on its own.

## Logic

<div class="automation-example">IF the garage door has been open for 10 minutes
THEN send a notification: "Garage door has been open for 10 minutes"

IF the garage door is still open at 10:00 PM
THEN send a high-priority notification: "Garage door still open at bedtime"

DO NOT close the door automatically from this recipe</div>

<picture class="automation-diagram"><source media="(max-width: 600px)" srcset="/assets/img/diagrams/garage-left-open-flow-stacked.svg"><img src="/assets/img/diagrams/garage-left-open-flow.svg" alt="The garage door reports open, remains open through a delay, and triggers an alert without closing automatically." width="960" height="280" loading="lazy"></picture>

- **Trigger:** The garage door sensor reports "open" and stays in that state for a set duration, such as 10 minutes.
- **Conditions:** The door is still open at the time the duration elapses.
- **Action:** Send a notification stating how long the door has been open.
- **Wait / timeout:** None beyond the initial delay; this recipe does not attempt to close the door.
- **Stop condition:** The door being closed manually clears the alert.
- **Manual override:** The garage door opener's physical button and any app-based control remain available at all times and are the only way this recipe expects the door to close.



## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html#products-i-have-used) for the job-first checklist. Product recommendations and any future affiliate relationships are explained in the [disclosure](/disclosure.html).

## Setup notes

1. Install a tilt sensor on the garage door, or confirm an existing smart garage controller already reports open and closed state to the platform.
2. Set a delay before the first notification, such as 10 to 15 minutes, to allow for normal use like loading or unloading a car.
3. Add a separate, shorter-delay check tied to a fixed nighttime cutoff, such as 10:00 PM, so an open door at bedtime gets flagged even if it was opened well before the standard delay.
4. Test both automations by leaving the door open deliberately and confirming the timing and notification content are correct.
5. If closing the door automatically is wanted, do not build it into this recipe; use [close a garage safely after an open-door alert](/automation/security/garage-auto-close.html) instead, which covers the required entrapment protection and warnings.

Want this on your fridge? This recipe is in the [free 10 starter recipes PDF](#newsletter-signup-heading), one printable page with a QR code back here.

## Platform notes

Keep this as an alert-only rule on every platform. An open-state notification does not prove the doorway is clear or make unattended closing safe. See the [platform guides](/platforms/) for the broader fit and maintenance tradeoffs.

### Amazon Alexa

Some garage integrations report open and closed state to Alexa, but I could not verify a universal consumer-routine option for "remains open for 10 minutes." Confirm that the exact controller exposes both the state and required timing behavior before depending on Alexa for this alert.

### SmartThings

Use door open as the IF condition. For a dependable left-open alert, an advanced [SmartThings Rule](https://developer.smartthings.com/docs/automations/rules) can wait and then check that the door is still open instead of sending an unconditional delayed notification.

### Hubitat

Hubitat [Basic Rules](https://docs2.hubitat.com/en/apps/basic-rules) and the [Notifications app](https://docs2.hubitat.com/en/apps/notifications) support alerts after a condition remains true for a specified duration. Closing the door before the duration expires should cancel the pending alert.

### Home Assistant

I have not personally run Home Assistant. Adapt the same open-for-duration and recheck pattern only after verifying the exact garage-state integration.

## Advanced features

### Escalating notifications

Send a standard notification at 10 minutes, a stronger reminder at 30 minutes, and a high-priority alert after an hour, so a persistently open door is harder to keep ignoring.

## Failure modes

- **Sensor reports the wrong state:** Recheck a tilt sensor's mounting angle, or a contact sensor's magnet alignment; also check the battery.
- **Notifications do not arrive:** Confirm notification permissions for the platform's app and that the automation itself is enabled.
- **Too many repeat notifications:** Increase the delay before the first alert, or switch to escalating notifications instead of repeating the same message.
- **Sensor reports unavailable:** Treat this as unknown status, not as closed, and still alert if the last known state was open.

## FAQ

### How long should the garage door be open before I get a notification?

Around 10 to 15 minutes works well for normal daytime use, such as loading a car. A shorter window, such as 5 minutes, makes sense at night or while the home is in Away mode.

### Does this automation close the garage door?

No. This recipe only alerts. Closing stays with the normal wall control and remote, or with a complete opener and controller system explicitly designed and approved for unattended closing, as described in the paired garage-auto-close recipe.

### What if I have more than one garage door?

Set up a separate automation per door, since each can have its own sensor, its own typical usage pattern, and its own appropriate delay before alerting.

## Related recipes

- [Garage door left open sensor: what to buy and where to mount it](/articles/garage-door-left-open-sensor.html)
- [Close a garage safely after an open-door alert](/automation/security/garage-auto-close.html)
- [Set up away mode](/automation/daily-routines/away-mode.html)
- [Start a wind-down bedtime routine](/automation/daily-routines/bedtime-routine.html)

{% include page-navigation.html
  left_url="/automation/security/"
  left_label="Back to security"
  right_url="/automation/"
  right_label="View all automations"
%}