---
layout: automation
date: 2026-12-23
last_modified_at: 2026-12-23
image: /assets/img/social/recipes/daily-routines/school-morning-screen-pause.png
title: Pause kids' screens before school on weekdays
description: Keep school mornings on track. Pause internet on the kids' TV and tablets an hour before school on weekdays, then turn it back on later in the day.
keywords: pause wifi for kids, screen time before school, kids internet pause morning, school morning routine, parental controls automation
compact: true
tags: [kids, morning, school-morning, daily-routines]
faqs:
  - question: How do I pause internet for just the kids' devices?
    answer: Most routers and mesh Wi-Fi systems have parental controls or device profiles. Put the kids' TV, tablets, and game consoles in one profile, then pause that profile. Pausing only the profile leaves the rest of the house online.
  - question: Will pausing Wi-Fi break their alarms or school apps?
    answer: It can, if a tablet is also their alarm or holds their homework. Give each device a fixed name on the router, and leave any device they need in the morning out of the paused profile.
  - question: What if someone needs the screens on a day off?
    answer: Add a condition that skips school holidays, or keep a simple switch in the app that pauses the rule for the day. A parent can always unpause the profile by hand.
products:
  - job: "Pause and resume internet for the kids' devices"
    body: "Your router or mesh Wi-Fi system, if it has parental controls, device profiles, or a pause feature that your hub or platform can control. No extra smart home device is needed. Check that the pause can be scheduled or triggered by an automation before relying on it."
---

# Pause kids' screens before school on weekdays


{% include content-hero.html src="/assets/img/social/recipes/daily-routines/school-morning-screen-pause.svg" alt="A TV and tablet with a pause symbol on a school morning, showing the kids' screens paused before school" %}

On school days, pause internet access for the kids' TV and tablets about an hour before it is time to leave for school. The screens stop being the thing they reach for, and getting dressed and out the door gets easier. Access comes back on its own later in the day, so nobody has to remember to turn it back on.

**Pairs well with:** [School morning countdown on any smart speaker](/automation/notifications/school-morning-countdown.html)

**Best for:** Families where screens slow down school mornings, and a router that can pause internet for a group of devices.

**Not for:** Households where a paused device is also an alarm, a school device, or shared with someone who needs it in the morning.

## Why this exists

Screens are good at making time disappear. On a school morning, a show or a game can quietly eat the time meant for breakfast, clothes, and shoes. A pause that happens on its own is calmer than a parent asking again and again.

The pause is a cue, not a punishment. It is the same every school day, so the kids know what to expect.

See [all kids and family routines](/articles/smart-home-automations-for-kids.html) for more like this.

## Logic

<div class="automation-example">IF it is a school day
AND the time is one hour before the leave-for-school time
THEN pause internet for the kids' screen profile

IF the time is the resume time later in the day
THEN restore internet for the kids' screen profile

OPTIONAL: at the pause time, announce a short reminder on a speaker</div>

- **Trigger:** The pause time, about an hour before leaving for school.
- **Conditions:** It is a school day. Skip weekends and school holidays.
- **Action:** Pause internet for the profile that holds the kids' TV, tablets, and consoles.
- **Wait / timeout:** None.
- **Stop condition:** The resume time later in the day, such as after school or in the evening.
- **Manual override:** A parent can pause or unpause the profile in the router app at any time.

## Setup notes

1. Open your router app and find parental controls, device profiles, or pause.
2. Give the kids' devices fixed names so you can find them, then put the TV, tablets, and consoles in one profile.
3. Leave out any device they need in the morning, like a tablet used as an alarm.
4. Check whether your hub or platform can control that pause. If it cannot, use the router's own schedule instead.
5. Set the pause for about an hour before you leave for school, on school days only.
6. Set the resume time for later in the day.
7. Test it on a school morning and make sure the rest of the house stays online.

## Platform notes

Every setup needs the same two things: a way to pause a group of devices on the router, and a schedule for school days. If your hub cannot talk to the router, the router's own schedule does the job.

### Router schedules

Many routers and mesh systems can pause a profile on a schedule by day of the week. This works without a hub and keeps running even if the hub is down.

### Hub automations

Some hubs and platforms can control a router's pause feature, either built in or through an add-on. If yours can, a weekday schedule in the hub pauses the profile and a second schedule restores it.

### Voice assistants

Alexa and Google Home routines can run on a schedule, but they can only pause Wi-Fi if the router shows up as a controllable device. If it does not, use the router schedule.

## Optional extras

### A spoken heads-up

A few minutes before the pause, a speaker can say that screens are about to pause. That gives the kids a moment to finish.

### School holidays

If you keep a family calendar, skip the pause on days marked as no school. Otherwise, use the app switch to skip it by hand.

## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html) for more.

## Failure modes

- **The wrong devices get paused:** A device changed its name or joined the wrong profile. Check the profile list in the router app.
- **The pause does not happen:** The router schedule or hub link stopped working. Test it again after a router update.
- **Screens stay paused all day:** The resume schedule is missing or set for the wrong days.
- **A device they need is paused:** Move it out of the profile, or use wired or offline activities in the morning instead.
- **It pauses on a day off:** Add the school holiday condition, or skip it with the manual switch.

## FAQ

### How do I pause internet for just the kids' devices?

Most routers and mesh Wi-Fi systems have parental controls or device profiles. Put the kids' TV, tablets, and game consoles in one profile, then pause that profile. Pausing only the profile leaves the rest of the house online.

### Will pausing Wi-Fi break their alarms or school apps?

It can, if a tablet is also their alarm or holds their homework. Give each device a fixed name on the router, and leave any device they need in the morning out of the paused profile.

### What if someone needs the screens on a day off?

Add a condition that skips school holidays, or keep a simple switch in the app that pauses the rule for the day. A parent can always unpause the profile by hand.

## Related recipes

- [All kids and family routines](/articles/smart-home-automations-for-kids.html)
- [School morning countdown on any smart speaker](/automation/notifications/school-morning-countdown.html)
- [Wake kids up to their own music with a smart speaker](/automation/daily-routines/kids-music-wake-up.html)
- [Smart home morning routine and scenes](/automation/daily-routines/morning-routine.html)

{% include page-navigation.html
  left_url="/automation/daily-routines/"
  left_label="Back to daily routines"
  right_url="/automation/"
  right_label="View all automations"
%}
