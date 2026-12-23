---
layout: automation
date: 2026-12-23
last_modified_at: 2026-12-23
image: /assets/img/social/recipes/notifications/bedtime-low-battery-reminder.png
title: Bedtime reminder to charge a low phone or watch
description: Avoid waking up to a dead phone or watch. An hour before bedtime, if the battery is under 30% and not charging, a speaker or phone reminds you to plug it in.
keywords: phone battery reminder bedtime, smartwatch charge reminder, low battery phone notification, bedtime charging reminder, smart speaker reminder
compact: true
tags: [notifications, bedtime, reminders]
faqs:
  - question: Do I need any extra hardware?
    answer: No extra smart home device is needed. You need your phone or watch to share its battery level and charging state with your platform, and a speaker or notification to deliver the reminder.
  - question: How does the house know my phone or watch battery level?
    answer: Some platforms have a companion app that reports the phone's battery level and charging state. Watch battery levels are less commonly shared. Check what your platform can see before setting this up.
  - question: What if I go to bed at different times?
    answer: Use a set time that is about an hour before your usual bedtime, or start the check from your bedtime routine if you have one.
products:
  - job: "Report the phone or watch battery level"
    body: "Your phone or smartwatch, through your platform's companion app or an integration that reports battery level and charging state. No extra smart home device is needed."
  - job: "Say the reminder"
    body: "A smart speaker your platform can announce on, or a notification on your phone."
---

# Get a bedtime reminder to charge a low phone or watch


{% include content-hero.html src="/assets/img/social/recipes/notifications/bedtime-low-battery-reminder.svg" alt="A phone and smartwatch with low batteries beside a smart speaker giving a bedtime charging reminder" %}

An hour before bedtime, this recipe checks your phone or smartwatch. If the battery is under 30% and it is not charging, the nearest smart speaker says a short reminder, or your phone gets a nudge. You plug it in before bed, and you do not wake up to a dead device or a silent alarm.

**Best for:** People who forget to charge a phone or watch at night, and a platform that can see the device's battery level and charging state.

**Not for:** Devices that do not share their battery level with your platform, or reminders that should wake someone who is already asleep.

## Why this exists

A phone or watch that dies overnight can mean a missed alarm, or no way to reach someone in the morning. By the time you notice, it is too late to charge.

A reminder an hour before bed comes while you are still up and can do something about it. It only speaks up when the battery is actually low and not already charging.

## Logic

<div class="automation-example">IF the time is one hour before bedtime
AND the phone or watch battery is below 30%
AND the phone or watch is not charging
THEN announce a reminder on the nearest speaker, or send a phone notification

OPTIONAL: check again at bedtime if it is still not charging</div>

- **Trigger:** One hour before bedtime.
- **Conditions:** Battery below 30%, and not charging.
- **Action:** Announce a short reminder on a speaker, or send a phone notification.
- **Wait / timeout:** None.
- **Stop condition:** One reminder. Optionally one more check at bedtime.
- **Manual override:** Plug the device in, or turn the reminder off in the app.

## Setup notes

1. Check that your platform can see the battery level and charging state of the phone or watch.
2. Pick a check time about an hour before your usual bedtime.
3. Set the low battery level, such as 30%.
4. If the battery is below that level and not charging, send the reminder.
5. Choose a speaker near where you usually are in the evening, or a phone notification.
6. Keep the message short, like "Your phone is at 25%. Plug it in before bed."
7. Test it once with the battery low and once while charging.

## Platform notes

Every platform needs the battery level, the charging state, and a way to deliver the reminder. What is available depends on the companion app for your phone.

### Amazon Alexa

Alexa can announce on Echo speakers. Whether a routine can check a phone or watch battery level depends on what is shared with Alexa. If it is not available, use a scheduled phone reminder instead.

### SmartThings

The SmartThings app on a phone may report some phone details. Check whether battery level and charging state are available before building the rule.

### Hubitat

Hubitat can use a phone through its mobile app if the app reports battery level. Check the device page for the phone to see which values are there.

### Home Assistant

The Home Assistant companion app reports battery level and charging state for many phones. A time trigger can check them an hour before bedtime.

## Optional extras

### A second check at bedtime

If the device is still low and not charging at bedtime, send one more quiet reminder.

### Watch and phone separately

If both report their battery, give each its own check and name the device in the reminder.

## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html) for more.

## Failure modes

- **No reminder when the battery is low:** The battery level is not shared with the platform, or it updates slowly.
- **Reminder while charging:** The charging state is not reported correctly. Check it while the device is plugged in.
- **Reminder when you are asleep:** The check time is too late. Move it earlier.
- **Speaker is in another room:** Pick the speaker where you usually are in the evening, or use a phone notification.

## FAQ

### Do I need any extra hardware?

No extra smart home device is needed. You need your phone or watch to share its battery level and charging state with your platform, and a speaker or notification to deliver the reminder.

### How does the house know my phone or watch battery level?

Some platforms have a companion app that reports the phone's battery level and charging state. Watch battery levels are less commonly shared. Check what your platform can see before setting this up.

### What if I go to bed at different times?

Use a set time that is about an hour before your usual bedtime, or start the check from your bedtime routine if you have one.

## Related recipes

- [Build a family-safe bedtime routine](/automation/daily-routines/bedtime-routine.html)
- [Alert when a door is left unlocked](/automation/security/door-unlocked-bedtime-check.html)
- [Low battery alert: replace batteries before automations stop](/automation/notifications/low-battery-alerts.html)
- [Bedtime reminder if the dishwasher was not started](/automation/appliances/dishwasher-not-started-reminder.html)

{% include page-navigation.html
  left_url="/automation/notifications/"
  left_label="Back to notifications"
  right_url="/automation/"
  right_label="View all automations"
%}
