---
layout: automation
redirect_from:
  - /automation/presence/morning-routine.html
date: 2025-11-28
title: Smart home morning routine and scenes
description: Start the day with lights only where you need them. A morning routine begins when you choose and leaves everyone still sleeping undisturbed.
keywords: good morning routine, morning lighting automation, quiet wake-up automation, smart home morning, family morning routine
last_modified_at: 2026-12-01
image: /assets/img/social/recipes/daily-routines/morning-routine.png
compact: true
faqs:
  - question: Why not trigger the whole routine from bedroom motion?
    answer: One person may get up briefly or wake earlier than everyone else. Use an intentional button, phrase, or alarm dismissal as the main trigger and keep motion limited to local path lighting.
  - question: How should the routine handle different wake times?
    answer: Give each person or schedule its own trigger and room scope. Shared actions should wait until the household agrees the day has started.
  - question: Should the routine start a coffee maker automatically?
    answer: Only if the appliance is designed to resume safely when power is applied and I have verified that exact use. Otherwise leave brewing manual.
products:
  - job: "Start the routine"
    body: "A \"Good morning\" voice phrase or manual scene control. The trigger should be intentional and easy to cancel."
  - job: "Light the morning path"
    body: "[UltraPro Z-Wave Long Range Dimmer](https://www.amazon.com/dp/B0FX36Z8VN/ref=nosim?tag=madsk0f-20) on Z-Wave, or the [Enbrighten Zigbee In-Wall Smart Dimmer](https://www.amazon.com/dp/B08428GDS8/ref=nosim?tag=madsk0f-20) on Zigbee (it needs a neutral wire). Verify hub compatibility. Keep every wall paddle working normally."
  - job: "Restore approved comfort"
    body: "[ecobee Smart Thermostat Enhanced](https://www.amazon.com/dp/B09XXTQPXC/ref=nosim?tag=madsk0f-20). Someone can always change the temperature at the thermostat."
tags: [morning, lighting]
---

# Start a quiet good-morning routine

{% include content-hero.html src="/assets/img/social/recipes/daily-routines/morning-routine.svg" alt="A quiet morning routine gradually coordinates lighting, comfort, and reminders" %}

A good smart home morning routine starts from one deliberate signal. It leaves Night mode, lights the path someone needs, and readies comfort settings without waking everyone else.

**Best for:** Households that want a repeatable morning start but have different schedules, children, guests, or occasional early wake-ups.

**Not for:** Turning on every light from the first bedroom motion, unlocking doors, disabling security, or powering an unattended appliance that was not designed for automation.

## Why this exists

Morning is a transition, not a fixed time. A schedule cannot know whether the household is awake, someone is sick, school is delayed, or a guest is sleeping. Motion cannot tell a real wake-up from a quick bathroom trip.

An intentional trigger gives the first awake person control. Local motion lighting can still make the path safe without declaring that the whole home is ready for daytime behavior.

## Logic

<div class="automation-example">IF a person intentionally starts Good morning
AND the home is in Night mode
AND no Guest or safety override is active
THEN change Night mode to Home
AND light that person's morning path gently
AND restore approved comfort settings

IF a shared room is still unoccupied
THEN leave its lights, blinds, and audio unchanged</div>

- **Trigger:** A person intentionally presses the morning button, uses the morning phrase, or dismisses a verified wake alarm.
- **Conditions:** The home is in Night mode, no Guest, Vacation, Away, or safety override is active, and the routine is enabled for that person or schedule.
- **Action:** Change Night to Home, light only the needed route at a gentle level, and restore previously approved morning comfort settings.
- **Wait / timeout:** Delay shared-room actions until someone enters that room or explicitly starts the shared routine.
- **Stop condition:** The routine finishes after its one-time actions and cannot run again until the next Night-mode cycle.
- **Manual override:** Any light, thermostat, blind, or media control remains independently usable.



## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html#products-i-have-used) for the job-first checklist. Amazon product links on this page are affiliate links, and I earn from qualifying purchases. Product recommendations and the affiliate relationship are explained in the [disclosure](/disclosure.html).

## Setup notes

1. Choose an intentional trigger that works without opening an app.
2. Define the smallest useful path, such as bedroom to bathroom to kitchen.
3. Pick brightness levels by testing them in the dark, not by copying percentages.
4. Keep bedroom lights, speakers, and blinds out of the shared routine unless every sleeper agrees.
5. Restore Home mode only from Night mode. Do not override Away, Vacation, Guest, or a safety mode.
6. Add thermostat changes only after the household approves the target and timing.
7. Test the routine while another person pretends to remain asleep.
8. Provide a one-action cancel that stops delayed actions without turning off lights someone already chose manually.

## Stage shared actions

Run personal actions immediately and shared actions only when the room is actually needed:

| Stage | Example behavior |
|---|---|
| Personal start | Gentle path lighting and Night-to-Home transition |
| Bathroom entry | Normal bathroom motion recipe takes over |
| Kitchen entry | Kitchen task lighting becomes available |
| Household awake | Optional blinds or quiet audio after explicit confirmation |

This prevents an early riser from lighting bedrooms, opening privacy blinds, or starting audio throughout the home.

## Advanced features

### Use separate weekday and weekend triggers

Let schedules suggest which routine is available, but keep the final start intentional. A calendar can change the suggested scene without forcing it to run.

### Hand control back to room recipes

The morning routine can turn on initial path lighting, then stop. Existing occupancy or switch behavior should control each room afterward rather than a long routine fighting local choices.

### Add a useful briefing on request

Weather, calendar, or travel information can be a separate spoken request. Do not broadcast personal information automatically when guests or sleeping family may hear it.

## Failure modes

- **A bathroom trip starts the day:** Remove broad motion as the main trigger and use an intentional action.
- **The routine wakes other people:** Reduce its room scope and delay shared lights, blinds, and audio.
- **It runs twice:** Lock the routine after the first successful start until Night mode is set again.
- **Away mode changes to Home unexpectedly:** Require the current mode to be Night, not merely "not Home."
- **The thermostat fights another recipe:** Do not restore comfort while a window pause, safety limit, or manual hold owns climate control.
- **A delayed action overrides a manual choice:** Cancel pending actions when the affected device is changed manually.
- **The hub is unavailable:** Wall switches and the thermostat still provide normal morning control.

## FAQ

### Why not trigger the whole routine from bedroom motion?

One person may get up briefly or wake earlier than everyone else. Use an intentional button, phrase, or alarm dismissal as the main trigger and keep motion limited to local path lighting.

### How should the routine handle different wake times?

Give each person or schedule its own trigger and room scope. Shared actions should wait until the household agrees the day has started.

### Should the routine start a coffee maker automatically?

Only if the appliance is designed to resume safely when power is applied and I have verified that exact use. Otherwise leave brewing manual.

## Related recipes

- [Run the bedtime routine](/automation/daily-routines/bedtime-routine.html)
- [Bathroom night lighting](/automation/lighting/bathroom-night-light.html)
- [Daily routines](/automation/daily-routines/)

{% include page-navigation.html
  left_url="/automation/daily-routines/"
  left_label="Back to daily routines"
  right_url="/automation/"
  right_label="View all automations"
%}
