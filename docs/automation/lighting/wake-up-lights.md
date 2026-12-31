---
cta_newsletter: "This recipe is one of the 10, along with the morning routine and lights on with motion."
layout: automation
date: 2025-11-30
title: Set up gradual wake-up lighting
description: Wake up gently with a sunrise effect. Slowly brighten a bedroom light before your set wake time so mornings feel easier than a jarring alarm.
keywords: wake up lights, sunrise alarm, gradual lighting, morning light automation, gentle wake up
last_modified_at: 2026-12-31
image: /assets/img/social/recipes/lighting/wake-up-lights.png
compact: true
faqs:
  - question: How long should the wake-up transition last?
    answer: Fifteen to thirty minutes is a reasonable starting range. A longer transition, up to 45 or 60 minutes, feels more gradual for deep sleepers, but takes more advance planning around the actual wake time.
  - question: What if my bulb does not dim low enough to start comfortably dim?
    answer: Some bulbs have a higher minimum brightness than others. If the starting level is already too bright, consider pointing the light away from the bed for the first part of the transition, or choosing a bulb with a lower documented minimum.
  - question: Can this wake one person without disturbing a partner?
    answer: Yes, using a single bedside lamp facing away from the partner's side of the bed, and keeping the maximum brightness lower, reduces the effect on someone who is not meant to wake up yet.
quick_products:
  - name: "THIRDREALITY Zigbee Smart Color Bulb ZL1 (4-pack)"
    note: "Color and warm-to-cool white bulb (1% to 100% dimming). Needs a Zigbee hub or an Echo with one built in."
    amazon: "B0DHFSDV46"
  - name: "Enbrighten Zigbee In-Wall Smart Dimmer"
    note: "In-wall Zigbee dimmer that keeps normal wall control (needs a neutral wire and a Zigbee hub)."
    amazon: "B08428GDS8"
  - name: "UltraPro Z-Wave Long Range Dimmer"
    note: "In-wall Z-Wave dimmer (needs a neutral wire and a Z-Wave hub; Alexa and Google Home hubs do not speak Z-Wave)."
    amazon: "B0FX36Z8VN"
products:
  - job: "Gradually brighten the light"
    body: "No rewiring: a smart bulb in a bedside lamp. On Zigbee, the [THIRDREALITY Zigbee Smart Color Bulb ZL1 (4-pack)](https://www.amazon.com/dp/B0DHFSDV46/ref=nosim?tag=madsk0f-20) does color and warm-to-cool white, and its listing says brightness runs from 1% to 100%. For plain white, the [Sengled Zigbee Smart Bulbs, soft white, dimmable (4-pack)](https://www.amazon.com/dp/B072M5RT6L/ref=nosim?tag=madsk0f-20) list the same 1% to 100% range. Both need a Zigbee hub, or an Echo model with one built in.\n\nWall switch: the [Enbrighten Zigbee In-Wall Smart Dimmer](https://www.amazon.com/dp/B08428GDS8/ref=nosim?tag=madsk0f-20) on Zigbee. It replaces the wall switch and needs a neutral wire. On Z-Wave, use the [UltraPro Z-Wave Long Range Dimmer](https://www.amazon.com/dp/B0FX36Z8VN/ref=nosim?tag=madsk0f-20) instead of a bulb. Z-Wave needs a Z-Wave hub, and Alexa and Google Home hubs do not speak Z-Wave.\n\nConfirm the bulb or dimmer starts low enough and fades smoothly, not in steps."
tags: [lighting, morning]
---

# Set up gradual wake-up lighting

{% include content-hero.html src="/assets/img/social/recipes/lighting/wake-up-lights.svg" alt="Bedroom lights brighten gradually before the household wake-up time" %}

Gradually brighten a bedroom light before a set wake time, so the room fills with light like a sunrise instead of relying on a jarring alarm alone.

**Pairs well with:** [Adjust blinds at sunset and sunrise](/automation/climate/blinds-sunset-sunrise.html)

**Best for:** A bedroom with a smart bulb or light strip that supports a wide dimming range and a fixed wake time worth planning around.

**Not for:** A room where the light cannot be dimmed low enough to start comfortably, or a household with an unpredictable wake schedule where the transition would rarely line up.

## Why this exists

Waking to a sudden bright light or a loud alarm in a dark room can feel abrupt. Gradually brightening a light over a set period gives a more natural transition into the morning and does not require anything beyond a light that is already in the room.

## Logic

<div class="automation-example">IF the current time is 30 minutes before the desired wake time
AND today matches the intended schedule
AND the skip-tomorrow setting is off
THEN set the light to a low starting brightness
AND gradually increase it to full brightness over 30 minutes</div>

- **Trigger:** A fixed time before the desired wake time, such as 30 minutes prior.
- **Conditions:** The day matches the intended schedule, such as weekdays only, and any vacation or skip setting is off.
- **Action:** Set the light to a low starting brightness, then gradually raise it toward full brightness over the chosen duration.
- **Wait / timeout:** The transition runs for its full set duration.
- **Stop condition:** The transition ends once it reaches full brightness, or is cancelled by a manual override.
- **Manual override:** The light switch or app always works to change brightness directly, and a skip option can disable the next scheduled run.



## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html#products-i-have-used) for the job-first checklist. Amazon product links on this page are affiliate links, and I earn from qualifying purchases. Product recommendations and the affiliate relationship are explained in the [disclosure](/disclosure.html).

## Setup notes

1. Decide on the wake time and the transition length, then calculate the start time by subtracting the two, for example 6:00 AM start for a 6:30 AM wake time with a 30 minute transition.
2. Confirm the light or switch actually supports a smooth transition to the target brightness, rather than jumping in large steps, since some platforms handle this better than others.
3. Test the lowest brightness the bulb can reach; if it is still too bright to start comfortably, consider pointing the fixture away from the bed for the first part of the cycle.
4. Add a day-of-week condition if the wake-up schedule differs between weekdays and weekends.
5. Add a simple way to skip the next run, such as a virtual switch or dashboard toggle, for days the schedule does not apply.

Want this on your fridge? This recipe is in the [free 10 starter recipes PDF](#newsletter-signup-heading), one printable page with a QR code back here.

## Advanced features

### Color temperature shift

Where the bulb supports it, start with a warmer color temperature and shift toward a cooler, more daylight-like temperature as brightness increases, to more closely resemble an actual sunrise.

### Partner-friendly mode

Use a single bedside lamp facing away from a partner's side of the bed, and cap the maximum brightness lower than a full ceiling fixture would need, to reduce the effect on someone who should stay asleep.

## Failure modes

- **Transition feels too fast or abrupt:** Increase the total transition time or lower the starting brightness.
- **Light does not dim low enough to start:** Check the bulb's documented minimum brightness, or reposition the fixture away from direct line of sight to the bed.
- **Transition jumps in visible steps instead of fading smoothly:** Confirm the platform and device both support a gradual transition command, not just discrete brightness levels.
- **The automation wakes someone who should stay asleep:** Reduce maximum brightness, reposition the light, or restrict it to a single lamp rather than the whole room.
- **The automation runs on a day it should not:** Check the day-of-week condition and confirm any skip setting was applied correctly.

## FAQ

### How long should the wake-up transition last?

Fifteen to thirty minutes is a reasonable starting range. A longer transition, up to 45 or 60 minutes, feels more gradual for deep sleepers, but takes more advance planning around the actual wake time.

### What if my bulb does not dim low enough to start comfortably dim?

Some bulbs have a higher minimum brightness than others. If the starting level is already too bright, consider pointing the light away from the bed for the first part of the transition, or choosing a bulb with a lower documented minimum.

### Can this wake one person without disturbing a partner?

Yes, using a single bedside lamp facing away from the partner's side of the bed, and keeping the maximum brightness lower, reduces the effect on someone who is not meant to wake up yet.

## Related recipes

- [Sunrise alarm with smart bulbs](/articles/sunrise-alarm-smart-bulbs.html)
- [Google Home wake light effect: set up Gentle Wake](/articles/google-home-wake-light-effect.html)
- [Start a quiet good-morning routine](/automation/daily-routines/morning-routine.html)
- [Start a wind-down bedtime routine](/automation/daily-routines/bedtime-routine.html)
- [Adjust blinds at sunset and sunrise](/automation/climate/blinds-sunset-sunrise.html)
- [Turn lights on when you walk in](/automation/lighting/lights-on-motion.html)
- [Smart bulbs vs. smart switches after a power outage](/articles/smart-bulbs-vs-smart-switches-power-outages.html)

{% include page-navigation.html
  left_url="/automation/lighting/"
  left_label="Back to lighting automations"
  right_url="/automation/"
  right_label="View all automations"
%}