---
layout: automation
date: 2025-11-30
title: Fridge door left open alarm with a door sensor
description: Add a fridge door sensor and get an alarm when the fridge or freezer door is left open. A short delay avoids false alerts, with a quicker one for the freezer.
keywords: fridge door alert, freezer door notification, refrigerator door left open, food spoilage prevention, door sensor fridge
last_modified_at: 2026-12-31
image: /assets/img/social/recipes/appliances/fridge-door-alert.png
compact: true
faqs:
  - question: Why does the freezer need a shorter delay than the fridge?
    answer: Frozen food starts to soften sooner than refrigerated food tolerates a temperature swing, so a shorter open-door delay is safer for the freezer.
  - question: Will normal grocery loading trigger a false alert?
    answer: A door open for a minute or two while unloading groceries should not reach the delay. If it does, lengthen the delay slightly rather than removing it.
  - question: Can the same contact sensor go in both the fridge and the freezer?
    answer: Only if its documented operating temperature range covers the freezer. Check the manufacturer's rating before relying on it below freezing.
quick_products:
  - name: "SONOFF SenseGuard Gen2 Zigbee contact sensor"
    note: "Small battery Zigbee open/close sensor for the top edge of the fridge door. Needs a Zigbee hub or Echo with one built in."
    amazon: "B0GKFB3XCL"
  - name: "Zooz ZSE41 800LR Open/Close XS Sensor"
    note: "Slim Z-Wave contact sensor. Needs a Z-Wave hub (Alexa and Google Home hubs do not speak Z-Wave)."
    amazon: "B09JKKLRLW"
    tsh: "https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-open-close-sensor-zse41?sca_ref=12757918.GPRWSTNoUrpgR"
products:
  - job: "Detect an open refrigerator or freezer door"
    body: "[SONOFF SenseGuard Gen2 Zigbee contact sensor](https://www.amazon.com/dp/B0GKFB3XCL/ref=nosim?tag=madsk0f-20). Confirm the manufacturer's operating temperature range before using one inside a freezer rather than a refrigerator."
tags: [appliances, kitchen, notifications, door-sensors]
---

# Get an alert when the fridge or freezer door is left open

{% include content-hero.html src="/assets/img/social/recipes/appliances/fridge-door-alert.svg" alt="A fridge or freezer door left open long enough to trigger an alert" %}

Send one alert when a refrigerator or freezer door has stayed open past a safe delay, with a shorter delay for the freezer.

**Best for:** Households that want a simple reminder before food spoils, energy is wasted, or the compressor runs longer than necessary.

**Not for:** Treating a missing or low-battery sensor reading as a closed door, or as the sole safeguard against a failing appliance.

## Why this exists

A door left open a few seconds while grabbing something is normal. A door left open for several minutes is a problem, and freezer contents tolerate far less warm-up time than refrigerator contents. Two separate delays, one per appliance, keep the alert useful without nagging over routine use.

## Logic

<div class="automation-example">IF fridge door sensor reports open
AND remains open for the fridge delay
THEN send one "Fridge door left open" notification

IF freezer door sensor reports open
AND remains open for the shorter freezer delay
THEN send one "Freezer door left open" notification

IF either sensor closes before its delay elapses
THEN cancel that pending alert</div>

- **Trigger:** The fridge or freezer door sensor reports open.
- **Conditions:** The sensor is available and reporting current data.
- **Action:** Start a timer specific to that appliance.
- **Wait / timeout:** The freezer uses a shorter delay than the fridge because frozen food tolerates less warm-up time.
- **Stop condition:** The door closes before the delay elapses, which cancels the alert.
- **Manual override:** Anyone can close the door at any time. The automation only observes.



## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html#products-i-have-used) for the job-first checklist. Amazon product links on this page are affiliate links, and I earn from qualifying purchases. Product recommendations and the affiliate relationship are explained in the [disclosure](/disclosure.html).

## Setup notes

1. Mount the sensor body on the door frame and the magnet on the door edge, where the gap stays smallest when closed.
2. Confirm the sensor's rated operating temperature before placing it in a freezer.
3. Time a normal grocery-unloading session and set the fridge delay comfortably longer than that.
4. Set a shorter delay for the freezer to reflect its lower tolerance for warming.
5. Send exactly one alert per open event, and reset it only when the door closes.
6. Test with the door propped open on purpose before trusting the alert during real use.

## Failure modes

- **Alert fires during normal grocery loading:** Lengthen the fridge delay slightly rather than removing the alert.
- **No alert arrives:** Confirm the sensor is paired, has a working battery, and is reporting current data.
- **The sensor stops reporting in cold temperatures:** Replace it with one rated for the freezer's operating range, or move it to the door frame where it may run slightly warmer.
- **Sensor reports the wrong state:** Check the magnet-to-sensor gap and realign it; a gap larger than the manufacturer's spec will misreport.
- **Repeated alerts for one open event:** Reset the pending alert only on a confirmed close, not on every sensor report.
- **A stale or unavailable sensor:** Treat unavailable as unknown, not closed, and mention it in the notification rather than staying silent.

## FAQ

### Why does the freezer need a shorter delay than the fridge?

Frozen food starts to soften sooner than refrigerated food tolerates a temperature swing, so a shorter open-door delay is safer for the freezer.

### Will normal grocery loading trigger a false alert?

A door open for a minute or two while unloading groceries should not reach the delay. If it does, lengthen the delay slightly rather than removing it.

### Can the same contact sensor go in both the fridge and the freezer?

Only if its documented operating temperature range covers the freezer. Check the manufacturer's rating before relying on it below freezing.

## Related recipes

- [Fridge door sensor: what to use and where to mount it](/articles/fridge-door-sensor.html)
- [Monitor freezer temperature and outbuilding power](/automation/notifications/freezer-temperature-power-loss.html)
- [Low battery alerts](/automation/notifications/low-battery-alerts.html)
- [Detect a water leak before it spreads](/automation/security/water-leak-response.html)
- [Get notified when the washer finishes](/automation/appliances/washer-done-notification.html)

{% include page-navigation.html
  left_url="/automation/appliances/"
  left_label="Back to appliance automations"
  right_url="/automation/"
  right_label="View all automations"
%}