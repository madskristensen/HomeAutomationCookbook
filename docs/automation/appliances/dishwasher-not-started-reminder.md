---
layout: automation
date: 2026-12-23
last_modified_at: 2026-12-23
image: /assets/img/social/recipes/appliances/dishwasher-not-started-reminder.png
title: Bedtime reminder if the dishwasher was not started
description: Stop finding dirty dishes in the morning. Track whether the dishwasher ran today, and get a gentle reminder at bedtime if it was never started.
keywords: dishwasher reminder, dishwasher not started, bedtime dishwasher check, dishwasher power monitoring, kitchen reminder automation
compact: true
tags: [appliances, kitchen, reminders, power-monitoring]
faqs:
  - question: How does the house know the dishwasher ran?
    answer: A power-monitoring plug or a vibration sensor sees the dishwasher run. Once it has been running for a few minutes, the automation marks it as run for today.
  - question: Can I put any smart plug on a dishwasher?
    answer: No. Only use a plug rated for the dishwasher's load, and check the appliance manual. If the dishwasher is wired in, or you are not sure about the plug, use a vibration sensor on a cool outer panel instead.
  - question: What if we skip the dishwasher on purpose?
    answer: Add a "skip today" switch or button, or only send the reminder on days when the dishwasher is usually run. The reminder is a nudge, not a rule.
products:
  - job: "See when the dishwasher is running (heavy loads)"
    body: "A power-monitoring plug that reports how much power a device draws. For big appliances, the [Zooz ZEN15 Power Switch](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-power-switch-for-heavy-duty-appliances-zen15?sca_ref=12757918.GPRWSTNoUrpgR) is a Z-Wave plug rated for one device up to 15 A (1800 W). Only use it if the dishwasher plugs into an outlet and the manual allows it. Z-Wave needs a Z-Wave hub, and Alexa and Google Home hubs do not speak Z-Wave."
  - job: "See when the dishwasher is running, without touching power"
    body: "A vibration sensor on a cool outer panel of the dishwasher reports when it runs. On Zigbee, the [THIRDREALITY Zigbee Smart Vibration Sensor](https://www.amazon.com/dp/B0C9DP249C/ref=nosim?tag=madsk0f-20). On Z-Wave, the [Zooz ZSE43 Tilt & Shock XS Sensor](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-tilt-shock-sensor-zse43?sca_ref=12757918.GPRWSTNoUrpgR), sold by Zooz, not on Amazon. Alexa and Google Home hubs do not speak Z-Wave."
  - job: "Show the reminder with a light"
    body: "A smart bulb in a kitchen lamp, such as the [Sengled Zigbee Smart Bulbs, soft white, dimmable (4-pack)](https://www.amazon.com/dp/B072M5RT6L/ref=nosim?tag=madsk0f-20). Leave the lamp's wall switch on."
---

# Get a bedtime reminder if the dishwasher was not started


{% include content-hero.html src="/assets/img/social/recipes/appliances/dishwasher-not-started-reminder.svg" alt="A dishwasher with a reminder light at bedtime, for a check on whether the dishwasher was started" %}

If the dishwasher was never started today, this recipe gives you a gentle reminder at bedtime. A power-monitoring plug or a vibration sensor notices when the dishwasher runs and marks it as done for the day. At bedtime, if it never ran, a phone notification arrives or a kitchen light blinks once or twice. In the morning, you are not surprised by a sink full of dirty dishes.

**Best for:** Households that load the dishwasher during the day and forget to start it, and a dishwasher whose running state can be observed safely.

**Not for:** Turning the dishwasher on or off remotely, or a dishwasher whose running state cannot be seen reliably.

## Why this exists

A loaded dishwasher that never got started is easy to miss. Everyone assumes someone else pressed the button. A quick check at bedtime is the last easy moment to fix it, before everyone goes to bed.

This recipe only watches. It never cuts power to the dishwasher or tries to start it.

## Logic

<div class="automation-example">IF the dishwasher has been running for a few minutes
THEN mark the dishwasher as run today

IF it is bedtime
AND the dishwasher is not marked as run today
AND today is not skipped
THEN send a reminder, or blink the kitchen light

AFTER midnight
THEN clear the run mark and the skip for the new day</div>

- **Trigger:** Bedtime, from a set time or your bedtime routine.
- **Conditions:** The dishwasher has not been marked as run today, and today is not skipped.
- **Action:** Send one phone notification, or blink a kitchen light a couple of times.
- **Wait / timeout:** Only count a run after the dishwasher has been running for a few minutes, so a short test or a rinse does not count.
- **Stop condition:** One reminder only. It does not repeat.
- **Manual override:** A "skip today" switch, or start the dishwasher by hand as usual.

## Setup notes

1. Choose how to see the dishwasher run: a power-monitoring plug, if it is rated for the load and the dishwasher plugs in, or a vibration sensor on a cool outer panel.
2. Watch a full cycle and note what "running" looks like in the power or vibration readings.
3. Create a "dishwasher ran today" on and off value, such as a virtual switch or a helper.
4. When the dishwasher has been running for a few minutes, turn that value on.
5. Pick a bedtime trigger, like a set time or the start of your bedtime routine.
6. At bedtime, if the value is still off, send the reminder or blink the light.
7. Clear the value after midnight.
8. Test it on a night when the dishwasher did not run, and on a night when it did.

## Platform notes

Every platform needs a running signal, a "ran today" value, and a bedtime trigger. Use the tools your platform already has.

### Amazon Alexa

Alexa routines can run at a set time and send a notification. Whether Alexa can track a "ran today" value and check a sensor's power or vibration depends on the device and skill. If it cannot, use the dishwasher's own delayed start instead.

### SmartThings

Use the plug's power reading or the vibration sensor as the running signal, a virtual switch for "ran today," and a scheduled routine at bedtime to check it.

### Hubitat

[Rule Machine](https://docs2.hubitat.com/en/apps/rule-machine/rule-5-1) can set a virtual switch when power or vibration shows the dishwasher running, and check it at a set time. The Notifications app can send the reminder.

### Home Assistant

Use a helper for "ran today," the plug or vibration sensor as the running signal, and a time trigger at bedtime.

## Optional extras

### Remind only on dishwasher days

If some days never have a dishwasher load, limit the reminder to the days it is usually run.

### A light instead of a phone

If phones are put away at night, blink a kitchen light when the bedtime routine starts. Keep it to a couple of blinks so it stays gentle.

## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html) for more. Amazon and The Smartest House product links on this page are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Failure modes

- **Reminder when the dishwasher did run:** The running signal was missed. Check the plug or sensor, and lower the "running" threshold if needed.
- **No reminder when it did not run:** A short rinse or a bumped sensor counted as a run. Require a few minutes of running.
- **Reminder every night:** The "ran today" value is not being set, or it is cleared too early.
- **Plug not suitable:** Do not use a plug that is not rated for the dishwasher. Switch to a vibration sensor.

## FAQ

### How does the house know the dishwasher ran?

A power-monitoring plug or a vibration sensor sees the dishwasher run. Once it has been running for a few minutes, the automation marks it as run for today.

### Can I put any smart plug on a dishwasher?

No. Only use a plug rated for the dishwasher's load, and check the appliance manual. If the dishwasher is wired in, or you are not sure about the plug, use a vibration sensor on a cool outer panel instead.

### What if we skip the dishwasher on purpose?

Add a "skip today" switch or button, or only send the reminder on days when the dishwasher is usually run. The reminder is a nudge, not a rule.

## Related recipes

- [Get notified when the dishwasher finishes](/automation/appliances/dishwasher-done-notification.html)
- [Family-safe bedtime routine](/automation/daily-routines/bedtime-routine.html)
- [Alert when a door is left unlocked](/automation/security/door-unlocked-bedtime-check.html)
- [Best power-monitoring plugs for appliance alerts](/articles/best-power-monitoring-plugs-appliance-alerts.html)

{% include page-navigation.html
  left_url="/automation/appliances/"
  left_label="Back to appliance automations"
  right_url="/automation/"
  right_label="View all automations"
%}
