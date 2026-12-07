---
layout: automation
date: 2026-12-07
title: Medication reminder automation
description: Remember medication times. A light, chime, or speaker reminds at set times and clears when the pill box is opened or moved.
keywords: medication reminder automation, pill reminder smart home, pill box sensor reminder, caregiver medication alert
last_modified_at: 2026-12-07
image: /assets/img/social/recipes/notifications/medication-reminder.png
compact: true
faqs:
  - question: Does opening the pill box prove the medication was taken?
    answer: No. A contact, tilt, or vibration sensor only shows that the box, drawer, or organizer was opened or moved. It is a helpful sign, not proof. Follow the schedule from a doctor or pharmacist.
  - question: Can this remind about more than one dose a day?
    answer: Yes. Give each dose time its own reminder and its own "done" value, so the morning dose does not clear the evening one.
  - question: Does this replace advice from a doctor or pharmacist?
    answer: No. It is a reminder. Always follow the schedule and instructions from a doctor or pharmacist.
products:
  - job: "Know the pill box, drawer, or cabinet was opened"
    body: "A door sensor (also called a contact sensor). It has two parts, a sensor and a small magnet, and reports open when they move apart. On Zigbee, the [SONOFF SenseGuard Gen2 Zigbee contact sensor](https://www.amazon.com/dp/B0GKFB3XCL/ref=nosim?tag=madsk0f-20). On Z-Wave, the [Zooz ZSE41 800LR Open/Close XS Sensor](https://www.amazon.com/dp/B09JKKLRLW/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-open-close-sensor-zse41?sca_ref=12757918.GPRWSTNoUrpgR)."
  - job: "Know a hinged lid was tipped fully open, or the organizer was moved"
    body: "A vibration sensor feels bumps and movement, and some also report tilt. On Zigbee, the [THIRDREALITY Zigbee Smart Vibration Sensor](https://www.amazon.com/dp/B0C9DP249C/ref=nosim?tag=madsk0f-20). On Z-Wave, the [Zooz ZSE43 Tilt & Shock XS Sensor](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-tilt-shock-sensor-zse43?sca_ref=12757918.GPRWSTNoUrpgR), which reports tilt and shock. Sold by Zooz, not on Amazon. Z-Wave needs a Z-Wave hub, and Alexa and Google Home hubs do not speak Z-Wave, so pick the Zigbee sensor there."
  - job: "Press to confirm"
    body: "A smart button, a small battery remote. On Zigbee, the [SONOFF SNZB-01P Zigbee Wireless Button](https://www.amazon.com/dp/B0CL9JTMWF/ref=nosim?tag=madsk0f-20). On Z-Wave, the [Zooz ZEN34 800LR Z-Wave Remote Switch](https://www.amazon.com/dp/B08TMWLY74/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-remote-switch-zen34-battery-powered?sca_ref=12757918.GPRWSTNoUrpgR)."
  - job: "Show the reminder with a light"
    body: "A smart bulb in a lamp near where the medication is kept, such as the [Sengled Zigbee Smart Bulbs, soft white, dimmable (4-pack)](https://www.amazon.com/dp/B072M5RT6L/ref=nosim?tag=madsk0f-20). Leave the lamp's wall switch on. For Z-Wave, use a [Z-Wave dimmer switch](/getting-started/device-guide.html#lighting-control) on a fixed light, since there is no Z-Wave bulb listed."
tags: [notifications, reminders]
---

# Set up a medication reminder that clears when confirmed

{% include content-hero.html src="/assets/img/social/recipes/notifications/medication-reminder.svg" alt="A medication reminder light turns on at dose time and turns off when the pill box is opened or a button is pressed" %}

A medication reminder helps someone remember dose times without anyone having to nag. At each set time, a light turns on, a chime plays, or a speaker says a short reminder. It clears when a sensor shows the pill box, drawer, or organizer was opened or moved, or when a button is pressed. If it is not cleared after a while, one follow-up nudge is sent, and a caregiver can get an optional alert if the dose is still not confirmed.

**Best for:** People who want a gentle reminder at regular dose times, and families who want an optional heads-up if a reminder is missed.

**Not for:** Replacing advice from a doctor or pharmacist, pill dispensers with their own alarms, or confirming that a pill was actually taken.

## Why this exists

Phone alarms are easy to swipe away, and a reminder from a family member can feel like nagging. A light near the pill box is a quiet cue in the room where the medication lives. Clearing it by opening the box or pressing a button keeps it simple, and the follow-up only happens if nothing was confirmed.

## Ways to confirm a dose

Pick the one that fits where the medication is kept. Each one shows that the box was opened or moved, or that the person pressed a button. None of them proves the pill was taken.

1. **Contact sensor on the lid, drawer, or cabinet.** A door sensor on a pill box lid, a drawer, or the medicine cabinet reports when it opens. This is the clearest signal, because it only changes when the lid or door moves.
2. **Tilt sensor on a hinged lid.** A tilt sensor on a hinged pill box or cabinet lid reports when the lid is tipped. Set it so it only counts once the lid is tipped fully open, which cuts false "taken" signals from a bump. On Z-Wave, the [Zooz ZSE43 Tilt & Shock XS Sensor](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-tilt-shock-sensor-zse43?sca_ref=12757918.GPRWSTNoUrpgR) reports tilt. Z-Wave needs a Z-Wave hub, and Alexa and Google Home hubs do not speak Z-Wave. On Zigbee, use the contact sensor above on the lid instead.
3. **Vibration sensor on the organizer.** A vibration sensor stuck to the pill organizer or bottle reports when it is picked up or moved. On Zigbee, the [THIRDREALITY Zigbee Smart Vibration Sensor](https://www.amazon.com/dp/B0C9DP249C/ref=nosim?tag=madsk0f-20). On Z-Wave, the [Zooz ZSE43 Tilt & Shock XS Sensor](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-tilt-shock-sensor-zse43?sca_ref=12757918.GPRWSTNoUrpgR). Tune the sensitivity so small bumps nearby do not count.
4. **Button press.** A smart button next to the medication is pressed to say "done." This is the simplest option and needs no sensor on the box.

## Logic

<div class="automation-example">IF a dose time arrives
AND that dose is not marked done
THEN start the reminder: turn on the reminder light, play a chime, or announce it on a speaker

IF the pill box, drawer, or cabinet opens
OR the hinged lid is tipped fully open
OR the organizer is moved
OR the confirm button is pressed
THEN mark that dose as done
AND turn off the reminder light and stop any repeats

IF the reminder has been on for the follow-up delay
AND the dose is still not done
THEN send one follow-up nudge

IF the dose is still not done after the caregiver delay
AND caregiver alerts are turned on
THEN send one alert to the caregiver

AFTER the dose window ends
THEN clear the done mark for the next dose</div>

- **Trigger:** A dose time, a sensor on the pill box or organizer, or the confirm button.
- **Conditions:** Only count a confirmation during the dose window, so opening the box at another time does not clear the next dose early.
- **Action:** Start the reminder, clear it when confirmed, send one follow-up nudge, and optionally alert a caregiver.
- **Wait / timeout:** A follow-up nudge after a delay you choose, such as 30 minutes. A caregiver alert later, if enabled.
- **Stop condition:** A confirmation turns off the reminder and cancels pending nudges.
- **Manual override:** Anyone can mark the dose done by hand in the app, and the person can always take medication without the reminder.

## Pick the reminder

- **A light.** A lamp near the pill box turns on at the dose time and turns off when confirmed. It is quiet and easy to see.
- **A chime or phone notification.** A notification on the person's phone, or a chime if your platform has one.
- **A speaker announcement.** A short spoken reminder, like "Time for your morning medication," on a speaker your platform can talk to.

Use one or two. Too many reminders at once get tuned out.

## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html#products-i-have-used) for the job-first checklist. Product recommendations and any future affiliate relationships are explained in the [disclosure](/disclosure.html).

## Setup notes

1. Write down the dose times from the doctor or pharmacist.
2. Choose how to confirm: contact sensor, tilt sensor, vibration sensor, or button.
3. Mount the sensor and test it. Open and close the lid, or pick up the organizer, and check that the hub sees it. For a tilt sensor, tip the lid fully open and check that a small bump does not count.
4. Choose the reminder: a light, a notification, or a speaker.
5. Create a "dose done" on and off value for each dose time, such as a virtual switch or a helper.
6. At each dose time, start the reminder if that dose is not done.
7. When confirmed, mark it done and turn off the reminder.
8. Add one follow-up nudge, and a caregiver alert only if the person is happy with that.
9. Test each dose time once before relying on it.

## Platform notes

Every platform needs the same pieces: scheduled dose times, a "dose done" value, a confirmation trigger, and a way to send the reminder. Use the tools your platform already has.

### Amazon Alexa

An Alexa routine can announce a reminder at a set time on an Echo. A contact sensor, vibration sensor, or button can be a routine trigger if it shows up in Alexa. Only some Echo models have a Zigbee hub built in, and Alexa does not speak Z-Wave. Check that Alexa can track a "done" state before relying on it to skip a reminder.

### SmartThings

Use a scheduled routine for each dose time, a virtual switch for "dose done," and the sensor or button as the confirmation. A delayed check can send the follow-up nudge if the switch is still off.

### Hubitat

Hubitat [Basic Rules](https://docs2.hubitat.com/en/apps/basic-rules) or Rule Machine can schedule the dose times, set a virtual switch when the sensor or button confirms, and use a delayed action for the follow-up. The Notifications app can send the caregiver alert.

### Home Assistant

Use helpers for each "dose done" value, time triggers for dose times, and the sensor or button as the confirmation trigger. A wait with a timeout can handle the follow-up nudge.

## Advanced features

### More than one dose a day

Give each dose its own time, reminder, and "dose done" value. A confirmation only clears the dose window it falls in.

### Weekly pill organizers

If the organizer has one lid for the whole week, a sensor on that lid still only shows the organizer was opened. It still shows only that the organizer was opened, not that a pill was taken, so use the doctor's or pharmacist's schedule as the source of truth.

## Failure modes

- **Reminder never clears:** The sensor did not report, or the confirmation is outside the dose window. Check the sensor battery and the window.
- **Dose marked done by a bump:** The vibration sensor is too sensitive, or the tilt sensor counts a small tilt. Lower the sensitivity or require the lid to be fully open.
- **Reminder starts when nobody is home:** Add an away mode condition so reminders pause when the person is out.
- **Too many nudges:** Keep one follow-up and one caregiver alert. More than that gets ignored.
- **Caregiver alert feels intrusive:** Talk about it with the person first. It should be their choice.

## FAQ

### Does opening the pill box prove the medication was taken?

No. A contact, tilt, or vibration sensor only shows that the box, drawer, or organizer was opened or moved. It is a helpful sign, not proof. Follow the schedule from a doctor or pharmacist.

### Can this remind about more than one dose a day?

Yes. Give each dose time its own reminder and its own "done" value, so the morning dose does not clear the evening one.

### Does this replace advice from a doctor or pharmacist?

No. It is a reminder. Always follow the schedule and instructions from a doctor or pharmacist.

## Related recipes

- [Use status tiles instead of notifications](/automation/notifications/status-tiles.html)
- [Daily check-in automation for older adults](/automation/notifications/daily-check-in.html)
- [Spoken school morning reminders](/automation/notifications/school-morning-reminders.html)
- [Aging-in-place smart home checklist](/articles/aging-in-place-smart-home-checklist.html)

{% include page-navigation.html
  left_url="/automation/notifications/"
  left_label="Back to notifications"
  right_url="/automation/"
  right_label="View all automations"
%}
