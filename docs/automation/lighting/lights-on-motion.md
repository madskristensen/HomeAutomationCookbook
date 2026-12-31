---
cta_newsletter: "This recipe is one of the 10, along with lights off after motion and wake-up lights."
layout: automation
redirect_from:
  - /automation/motion/lights-on-motion.html
date: 2025-11-28
title: Turn lights on with motion sensors
description: Walk into a lit room without reaching for the switch. Turn lights on with motion while the wall switch keeps working for everyone in the house.
keywords: motion sensor lights, automatic lights, smart home lighting, motion detection, home automation, smart lights
last_modified_at: 2026-12-31
image: /assets/img/social/recipes/lighting/lights-on-motion.png
compact: true
faqs:
  - question: Why do motion lights turn on too slowly?
    answer: Put the sensor where it sees someone before they reach the switch, and keep the automation local where the platform supports it.
  - question: Should motion lights turn on during the day?
    answer: Usually no. Add a light-level condition or restrict the recipe to the times when the room is normally dark.
  - question: What happens when the internet is down?
    answer: A local hub and compatible devices can keep the automation running, but the physical wall switch must work either way.
quick_products:
  - name: "Aeotec SmartThings Motion Sensor"
    note: "Fast-responding Zigbee motion sensor. Needs a Zigbee hub or an Echo with one built in."
    amazon: "B095TZTGNB"
  - name: "Leviton DG15S Zigbee switch"
    note: "In-wall Zigbee switch so the wall control keeps working (needs a neutral wire and a Zigbee hub)."
    amazon: "B000U39QL6"
  - name: "UltraPro Z-Wave Long Range Dimmer"
    note: "In-wall Z-Wave dimmer for night dimming (needs a neutral wire and a Z-Wave hub)."
    amazon: "B0FX36Z8VN"
products:
  - job: "Detect fast entry motion"
    body: "[Aeotec SmartThings Motion Sensor](https://www.amazon.com/dp/B095TZTGNB/ref=nosim?tag=madsk0f-20). Mount it where it sees the approach to the doorway."
  - job: "Dim a fixed light"
    body: "[UltraPro Z-Wave Long Range Dimmer](https://www.amazon.com/dp/B0FX36Z8VN/ref=nosim?tag=madsk0f-20). Verify hub compatibility. Keep the physical paddle usable."
  - job: "Switch a fixed light on or off"
    body: "[Leviton DG15S Zigbee switch](https://www.amazon.com/dp/B000U39QL6/ref=nosim?tag=madsk0f-20). Keep the physical paddle usable."
tags: [lighting, motion]
---

# Turn lights on when you walk in

{% include content-hero.html src="/assets/img/social/recipes/lighting/lights-on-motion.svg" alt="Motion turns on a room light when needed while the wall switch remains available" %}

Walk in, lights on. If that fails at 2am, the wall switch still works.

**Best for:** Hallways, closets, entryways, laundry rooms, and bathrooms with a sensor that sees the door.

**Not for:** A room where people sit still for long periods, or a bathroom with a short PIR timer. A PIR is best for detecting entry motion. Use a longer timeout and the [PIR vs mmWave presence article](/articles/pir-vs-mmwave-presence.html) where the automation must know that someone is still in the room.

## Why this exists

Nobody should have to fumble for a switch with a basket of laundry or explain the light system to a guest. The first detection needs to happen before a hand reaches the wall control. Keep the switch useful so the room remains ordinary when the hub, sensor, or internet is not.

## Logic

<div class="automation-example">IF entry motion is detected AND the room is dark
THEN turn on the light</div>

<picture class="automation-diagram"><source media="(max-width: 600px)" srcset="/assets/img/diagrams/motion-lighting-flow-stacked.svg"><img src="/assets/img/diagrams/motion-lighting-flow.svg" alt="Motion is detected, darkness is checked, and the light turns on while the wall switch remains available." width="960" height="280" loading="lazy"></picture>



- **Trigger:** The entry sensor changes from clear to motion detected.
- **Conditions:** The room is dark enough, or it is within the hours you want automatic light.
- **Action:** Turn on the light. Use a dim level at night if the light supports it.
- **Wait / timeout:** None for turn-on. The paired [turn lights off after motion stops](/automation/lighting/lights-off-after-motion.html) recipe owns the timeout.
- **Stop condition:** A manual wall-switch change should prevent the off recipe from undoing the person's choice.
- **Manual override:** The wall switch still wins.

## What I used

{% include product-list.html %}

For a bathroom that needs humidity, temperature, and light readings too, use the [Zooz ZSE11 800LR Q Sensor](https://www.amazon.com/dp/B09GDL6BGY/ref=nosim?tag=madsk0f-20) (also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-q-sensor-zse11-motion-temp-humidity-light?sca_ref=12757918.GPRWSTNoUrpgR)) instead. It is not my first choice when the fastest motion response is the job.

See [recommended gear](/getting-started/device-guide.html#products-i-have-used) for the job-first checklist. Amazon and The Smartest House product links on this page are affiliate links, and I earn from qualifying purchases. Product recommendations and the affiliate relationship are explained in the [disclosure](/disclosure.html).

## Setup notes

Start with only the trigger and light action. Once that is reliable, add the daylight condition and any night brightness adjustment.

- **Daytime:** Leave the light off when daylight is sufficient.
- **Evening:** Use the brightness that makes the room useful.
- **Deep night:** Start at 10 to 20 percent and raise it only enough for safe navigation.

Want this on your fridge? This recipe is in the [free 10 starter recipes PDF](#newsletter-signup-heading), one printable page with a QR code back here.

## Platform notes

I have used Alexa, SmartThings, and Hubitat, but the exact sensor and light still have to expose the required trigger and command to that platform. See the [platform guides](/platforms/) for the broader fit and maintenance tradeoffs.

### Amazon Alexa

Build an Alexa motion-light routine only when the sensor appears as a motion trigger under **When** and the light appears as an action under **Alexa Will**. That path normally depends on the device integrations reporting state changes through Alexa's cloud, so keep the wall switch available and test internet loss. Amazon documents the underlying [motion-sensor state model](https://developer.amazon.com/docs/alexaplus/device-apis/alexa-motionsensor.html), but available routine options still vary by device and region.

### SmartThings

Use an automatic SmartThings Routine with motion as the IF condition and the light as the THEN action. Add time, illuminance, mode, or switch-state conditions only when the devices expose those capabilities. SmartThings explains the [IF and THEN routine model](https://support.smartthings.com/hc/en-us/articles/360051931952-Routines-in-SmartThings); local execution still depends on every device feature and service in the rule supporting it.

### Hubitat

Hubitat's [Room Lighting app](https://docs2.hubitat.com/en/apps/room-lighting) is the natural starting point for motion activation, delayed turn-off, conditions, and overrides. A Basic Rule also works for a simple motion-on action. Keep the turn-off behavior separate until entry detection is reliable.

### Home Assistant

Home Assistant is a technical fit for this pattern, but I have not personally run it. Use the platform-neutral trigger, darkness condition, action, and override described here, then verify the current implementation in official Home Assistant documentation rather than treating this as a tested walkthrough.

## How I do it in webCoRE

This is a real piston I run on Hubitat for a closet.

1. The piston only acts when the closet light is off, so it never overrides a level someone picked.
2. When the closet motion sensor detects motion, it picks a brightness. If the mode is Home, or any bathroom light is on, or the room's light level is above 80 lux, the light goes to 60%.
3. Otherwise it is night, and the light goes to 10% so it does not wake anyone.
4. After 5 minutes with no motion, the light turns off.

The "any bathroom light is on" check matters at night. If someone already turned on the bathroom light, a dim closet would just be annoying.

## Advanced features

Add one brightness adjustment only when normal use shows that a single level is uncomfortable. Use a light-level condition when fixed hours turn the light on unnecessarily during bright days. In a larger room, add another sensor only to cover a measured blind spot rather than trying to track people between zones.

## Failure modes

- **The light turns on after someone reaches the switch:** Move the sensor to see the entry path earlier and keep the path local.
- **It turns on in daylight:** Add a light-level condition, then test it on a bright overcast day as well as at night.
- **A guest stands still after the light turns on:** This recipe should be paired with a conservative off timeout. Use presence sensing where stillness is normal.
- **The sensor is hidden or affected by steam:** Keep it clear of towels, furniture, vents, and the shower plume.
- **The hub or internet is down:** The physical switch remains the fallback. Verify any Level 2 automation is local before depending on it.

## FAQ

### Why do motion lights turn on too slowly?

Put the sensor where it sees someone before they reach the switch, and keep the automation local where the platform supports it.

### Should motion lights turn on during the day?

Usually no. Add a light-level condition or restrict the recipe to the times when the room is normally dark.

### What happens when the internet is down?

A local hub and compatible devices can keep the automation running, but the physical wall switch must work either way.

## Related recipes

- [Lighting automation for beginners: 5 rules to start with](/articles/lighting-automation-for-beginners.html)
- [Starter house setup guide](/getting-started/starter-house-setup.html)
- [Why motion lights turn off while you are still there](/articles/why-motion-lights-turn-off.html)
- [Lights turning on by themselves](/articles/lights-turning-on-by-themselves.html)
- [Control several lights from one physical button or switch](/automation/lighting/wireless-button-linked-lights.html)
- [Turn lights off after motion stops](/automation/lighting/lights-off-after-motion.html)
- [Bathroom night light](/automation/lighting/bathroom-night-light.html)
- [Lighting automations](/automation/lighting/)
- [Turn lights on when a door opens](/automation/lighting/toggle-lights-door.html)
- [Motion sensor placement guide](/articles/motion-sensor-placement.html)
- [Smart bulbs vs. smart switches after a power outage](/articles/smart-bulbs-vs-smart-switches-power-outages.html)
- [Set up gradual wake-up lighting](/automation/lighting/wake-up-lights.html)

{% include page-navigation.html
  left_url="/automation/lighting/"
  left_label="Back to lighting automations"
  right_url="/automation/"
  right_label="View all automations"
%}
