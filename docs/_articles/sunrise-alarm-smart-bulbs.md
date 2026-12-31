---
cta_category: lighting
layout: guide
title: "Sunrise alarm with smart bulbs: set up gradual wake lights"
description: Turn a smart bulb into a sunrise alarm. Pick a bulb that dims low and fades smoothly, choose the timing, and schedule a gradual wake-up light.
date: 2026-11-01
last_modified_at: 2026-12-31
image: /assets/img/social/guides/sunrise-alarm-smart-bulbs.png
---

# Sunrise alarm with smart bulbs

{% include content-hero.html src="/assets/img/social/guides/sunrise-alarm-smart-bulbs.svg" alt="A bedside lamp brightening slowly before a morning alarm time" %}

Yes, you can schedule smart lights to wake you. Start a bedroom light very dim about 30 minutes before your wake time, then raise it slowly to full brightness. You need a bulb or dimmer that dims low and fades smoothly. The [gradual wake-up lighting recipe](/automation/lighting/wake-up-lights.html) has the full rule.

## The short answer

| Choice | Good starting point |
|---|---|
| Light | A bedside lamp or ceiling light you can dim smoothly |
| Start | About 30 minutes before you want to be up |
| Length | 15 to 30 minutes. Longer for deep sleepers |
| Color | Warm at first, then cooler, if the bulb supports it |
| Skip | A simple toggle for days off |

{% include newsletter-early.html %}

## Pick a light that can do it

- **Dims low.** Some bulbs cannot start dim enough. Test the lowest level at night.
- **Fades smoothly.** Some setups jump in steps. Check that your platform and device support a gradual transition.
- **Color temperature (optional).** A bulb that goes from warm to cool looks more like a sunrise.
- **Smart bulb or smart dimmer.** Either works. A dimmer keeps the wall switch normal. A bulb can change color. See [smart bulbs vs. smart switches](/articles/smart-bulbs-vs-smart-switches-power-outages.html) for the tradeoffs.

Gear that fits, all on the [device guide](/getting-started/device-guide.html#bulb):

- **No rewiring, Zigbee:** the [THIRDREALITY Zigbee Smart Color Bulb ZL1 (4-pack)](https://www.amazon.com/dp/B0DHFSDV46/ref=nosim?tag=madsk0f-20) goes warm to cool, or the [Sengled Zigbee Smart Bulbs, soft white, dimmable (4-pack)](https://www.amazon.com/dp/B072M5RT6L/ref=nosim?tag=madsk0f-20) for plain white. Both need a Zigbee hub, or an Echo model with one built in.
- **Wall dimmer, Zigbee:** the [Enbrighten Zigbee In-Wall Smart Dimmer](https://www.amazon.com/dp/B08428GDS8/ref=nosim?tag=madsk0f-20). It needs a neutral wire.
- **Z-Wave:** use the [UltraPro Z-Wave Long Range Dimmer](https://www.amazon.com/dp/B0FX36Z8VN/ref=nosim?tag=madsk0f-20) instead of a bulb. Z-Wave needs a Z-Wave hub, and Alexa and Google Home hubs do not speak Z-Wave.

Amazon product links on this page are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Set the timing

Subtract the fade length from your wake time. For a 6:30 AM wake time and a 30 minute fade, start at 6:00 AM. Use a day-of-week condition if weekends differ.

## Keep it kind to the household

- Use one lamp facing away from a partner who sleeps later.
- Cap the top brightness below full.
- Make sure the wall switch or app can always turn it off.

## If your platform has a built-in wake light

Bulb apps often have a sunrise or wake-up option. It is the quickest way to start.

The wake-up lights recipe is in the [free 10 starter recipes PDF](#newsletter-signup-heading), one printable page you can keep by the bed.

## Failure modes

- **Too bright at the start:** Lower the starting level, or turn the lamp away from the bed.
- **Jumps in steps:** Use a transition command, or try a different bulb or dimmer.
- **Runs on a day off:** Check the day condition and the skip toggle.

## FAQ

### Can I schedule smart lights to wake me up?

Yes. Schedule the light to start dim before your wake time and brighten over 15 to 30 minutes.

### Do I need a special sunrise alarm clock?

No. A smart bulb or dimmer with a scheduled fade does the same job, and you can use lights you already own.

### Does a sunrise light help light sleepers?

It replaces a sudden alarm with slow light. Keep it to one lamp and lower brightness if others in the room should stay asleep.

## Related guides and recipes

- [Set up gradual wake-up lighting](/automation/lighting/wake-up-lights.html)
- [Smart home morning routine and scenes](/automation/daily-routines/morning-routine.html)
- [Automate blinds at sunrise and sunset](/automation/climate/blinds-sunset-sunrise.html)
- [Smart bulbs vs. smart switches after a power outage](/articles/smart-bulbs-vs-smart-switches-power-outages.html)
