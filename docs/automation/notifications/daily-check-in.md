---
layout: automation
date: 2026-12-07
title: Daily check-in automation for older adults
description: Get a gentle morning sign that a parent is up. Motion or a button press confirms it, and family hears only if it is missed.
keywords: daily check-in automation, morning check-in smart home, aging in place check-in, caregiver notification, I'm OK button
last_modified_at: 2026-12-07
image: /assets/img/social/recipes/notifications/daily-check-in.png
compact: true
faqs:
  - question: Does no motion mean something is wrong?
    answer: No. A motion sensor can miss someone who is sitting still, and people sleep in or change their routine. Treat a missed check-in as a reason to call and say hello, not as proof that something is wrong.
  - question: Can the person press the button at any time to say they are OK?
    answer: Yes. That is the "I'm OK" option. A double press, a long press, or a press on a second button sends a short note to the family member, so the person can say "I'm OK" whenever they like.
  - question: Does this replace a medical alert system?
    answer: No. It is a friendly daily check-in. It does not replace a medical alert system, regular phone calls, or visits.
products:
  - job: "Notice morning activity"
    body: "A motion sensor, a small battery device that notices movement. On Zigbee, the [Aeotec SmartThings Motion Sensor](https://www.amazon.com/dp/B095TZTGNB/ref=nosim?tag=madsk0f-20). On Z-Wave, the [Zooz ZSE70 Outdoor/Indoor Motion Sensor](https://www.amazon.com/dp/B0DCL43CS2/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-800-series-z-wave-long-range-outdoor-motion-sensor-zse70-800lr-motion-temp-lux?sca_ref=12757918.GPRWSTNoUrpgR). Z-Wave needs a Z-Wave hub, and Alexa and Google Home hubs do not speak Z-Wave, so pick the Zigbee sensor there."
  - job: "Press to say I'm up or I'm OK"
    body: "A smart button, a small battery remote with one or more buttons. On Zigbee, the [SONOFF SNZB-01P Zigbee Wireless Button](https://www.amazon.com/dp/B0CL9JTMWF/ref=nosim?tag=madsk0f-20). On Z-Wave, the [Zooz ZEN34 800LR Z-Wave Remote Switch](https://www.amazon.com/dp/B08TMWLY74/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-remote-switch-zen34-battery-powered?sca_ref=12757918.GPRWSTNoUrpgR)."
tags: [notifications, reminders]
---

# Set up a daily check-in for a parent

{% include content-hero.html src="/assets/img/social/recipes/notifications/daily-check-in.svg" alt="A motion sensor and a smart button confirm a morning check-in, and a family member gets a note only if it is missed" %}

A daily check-in gives family a gentle morning sign that a parent is up and about, without a camera or a phone call every day. The first motion in the kitchen or bathroom, or a press of a smart button, marks the morning check-in as done. If neither happens by an agreed time, one family member gets a quiet note to call and say hello. A double press on the same button, or a second button, can send a short "I'm OK" note at any time.

**Best for:** Families who want a light daily check-in with an older adult who lives alone, agreed on together by everyone involved.

**Not for:** Replacing a medical alert system, emergency calls, or regular contact. A missed check-in is a prompt to call, not an emergency signal.

## Why this exists

Many adult children call a parent every morning just to know the day has started. That call is lovely, but it can feel like a routine check. A simple signal from the house lets the parent keep their morning private, and it only asks family to step in when the usual sign is missing.

The best version is one the parent helped choose. Talk about the time, who gets the note, and whether they want a button at all before you set anything up.

## Logic

<div class="automation-example">IF the first kitchen or bathroom motion of the morning is detected
OR the check-in button is pressed
THEN mark today's check-in as done

IF the agreed check-in time arrives
AND today's check-in is not done
THEN send one gentle note to the chosen family member: "No morning check-in yet. Maybe give a call."

IF the check-in button is double-pressed, or pressed outside the morning window
THEN send a short note to the family member: "I'm OK."

EVERY night
THEN clear the done mark for the next morning</div>

- **Trigger:** Morning motion in the kitchen or bathroom, the check-in button, or the agreed check-in time.
- **Conditions:** Motion only counts inside the morning window, for example 5 AM to noon. A single button press in that window confirms the check-in. A double press, a long press, or a press outside the morning window sends "I'm OK."
- **Action:** Mark the check-in done, or send one note to the family member if the time passes with no check-in.
- **Wait / timeout:** One missed check-in note per day. Do not repeat it every few minutes. An "I'm OK" note is separate and only goes out when the button is pressed for it.
- **Stop condition:** A later motion or button press still marks the day as done and can send a short "Checked in now" note.
- **Manual override:** The family member can always call, and the parent can always press the button.

## Two ways to confirm

- **Motion, no effort needed.** Put a motion sensor where the morning routine happens, like the kitchen or the bathroom by the bedroom. The first motion of the morning counts.
- **Button, a deliberate "I'm up."** Put a smart button by the coffee maker, kettle, or bed. The parent presses it once each morning.

You can use one or both. Motion is easy because nobody has to remember anything. A button is clearer because the person chose to press it.

## The "I'm OK" button

Some people like to send a quick sign during the day, not just in the morning. Use a double press or long press on the same button, or a second button in the living room. That sends a short "I'm OK" note to the family member. It is a friendly hello, not a request for help. If the person needs a way to call for help in an emergency, use a medical alert system for that.

## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html#products-i-have-used) for the job-first checklist. Product recommendations and any future affiliate relationships are explained in the [disclosure](/disclosure.html).

## Setup notes

1. Agree on the plan with the parent first: the check-in time, who gets the note, and whether to use motion, a button, or both.
2. Place the motion sensor where the morning routine happens, facing the path into the kitchen or bathroom.
3. Put the button somewhere it is easy to reach and hard to knock off, like a shelf by the coffee maker.
4. Create a "checked in today" on and off value, such as a virtual switch or a helper.
5. Turn it on at the first morning motion or a button press.
6. At the agreed time, send one note to the family member only if it is still off.
7. Clear it every night.
8. Test it for a few days and adjust the time if the note arrives before the parent's usual morning.

## Platform notes

The pattern is the same everywhere: a value that says whether today's check-in happened, a morning trigger that sets it, a scheduled check at the agreed time, and a nightly reset. Pick the tools your platform already uses.

### Amazon Alexa

An Alexa routine can send a notification when a motion sensor or button reports activity, if the sensor shows up in Alexa. Only some Echo models have a Zigbee hub built in, and Alexa does not speak Z-Wave. Check that Alexa can also run the scheduled "if not done by this time" check before relying on it.

### SmartThings

Use motion or a button press as the IF condition to set a virtual switch for "checked in today." A scheduled routine at the agreed time can check that switch and notify the family member if it is off.

### Hubitat

Hubitat [Basic Rules](https://docs2.hubitat.com/en/apps/basic-rules) or Rule Machine can set a virtual switch on motion or a button press, run the scheduled check, and reset it at night. The Notifications app sends the note to the family member's phone.

### Home Assistant

Use a helper for "checked in today," automations for the motion or button trigger and the scheduled check, and a notify action for the family member. Use devices that your Home Assistant setup supports.

## Advanced features

### A later second check

If the first note is easy to miss, add one more check later in the morning, only if the check-in is still not done. Keep it to one extra note.

### Skip days away from home

If the parent travels or stays with family, pause the check-in with a virtual switch or an away mode, so nobody gets a note for a day when the house is empty.

## Failure modes

- **Note arrives on a normal morning:** The check-in time is too early for the parent's routine, or the motion sensor does not see the path. Move the time later or move the sensor.
- **Motion counts from a pet or a visitor:** Choose a spot the person uses every morning, or use the button instead.
- **Button pressed but nothing happens:** Check the button battery and its connection to the hub.
- **Sensor or button went offline:** Treat it as unknown, not as a missed check-in. See [low battery alerts](/automation/notifications/low-battery-alerts.html).
- **Notes feel like monitoring:** Talk again about the plan. The goal is a friendly sign, and the parent should feel comfortable with it.

## FAQ

### Does no motion mean something is wrong?

No. A motion sensor can miss someone who is sitting still, and people sleep in or change their routine. Treat a missed check-in as a reason to call and say hello, not as proof that something is wrong.

### Can the person press the button at any time to say they are OK?

Yes. That is the "I'm OK" option. A double press, a long press, or a press on a second button sends a short note to the family member, so the person can say "I'm OK" whenever they like.

### Does this replace a medical alert system?

No. It is a friendly daily check-in. It does not replace a medical alert system, regular phone calls, or visits.

## Related recipes

- [House status check on demand](/automation/notifications/house-status-on-demand.html)
- [Medication reminder automation](/automation/notifications/medication-reminder.html)
- [Get low battery alerts for smart home devices](/automation/notifications/low-battery-alerts.html)
- [Aging-in-place smart home checklist](/articles/aging-in-place-smart-home-checklist.html)

{% include page-navigation.html
  left_url="/automation/notifications/"
  left_label="Back to notifications"
  right_url="/automation/"
  right_label="View all automations"
%}
