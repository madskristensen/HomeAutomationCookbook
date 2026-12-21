---
cta_category: lighting
layout: guide
title: "Google Home wake light effect: set up Gentle Wake"
description: Set up the Google Home wake light effect with Gentle Sleep and Wake. Start it by voice, link it to your morning alarm, or run it daily with an automation.
date: 2026-12-21
last_modified_at: 2026-12-21
image: /assets/img/social/guides/google-home-wake-light-effect.png
---

# Google Home wake light effect: set up Gentle Wake

{% include content-hero.html src="/assets/img/social/guides/google-home-wake-light-effect.svg" alt="A bedside lamp brightening slowly under a rising sun, next to a smart speaker, for a guide to the Google Home wake light effect" %}

The Google Home wake light effect is part of Google's Gentle Sleep and Wake feature. It slowly brightens your smart lights over 30 minutes to imitate a sunrise. You can start it by voice ("Hey Google, wake my lights"), link it to a morning alarm on a Google speaker or display, or run it every day on a schedule with a Google Home automation. Google documents it in [Use Gentle Sleep and Wake with your smart lights](https://support.google.com/googlehome/answer/9304145?hl=en).

The general plan, for any platform, is in the [gradual wake-up lighting recipe](/automation/lighting/wake-up-lights.html). This page is the Google Home version.

A quick honesty note: I run Hubitat at home, not Google Home. Everything here comes from Google's own help pages and developer documentation, linked as we go.

## The short answer

| What you want | How to do it in Google Home |
|---|---|
| Start the wake light effect now | Say "Hey Google, wake my lights" |
| Wake one light only | Say "Hey Google, wake" followed by the light's name |
| Start it later today or tomorrow | Say "Hey Google, wake my lights at 6 AM" (up to 24 hours ahead) |
| Match it to your alarm | Say "Hey Google, turn on Gentle Wake Up" once, then set morning alarms on that speaker or display |
| Run it every weekday | Use a Google Home automation with the wake light effect action |
| Wind down at night | Say "Hey Google, sleep my lights" for the Gentle Sleep fade |

## Step 1: Check that your lights count as lights

Google says Gentle Sleep and Wake works with smart lights, switches, and plugs that are set up under the device type **Light** in the Google Home app. If a plug or switch shows up as something else, the wake effect will not reach it. Google's help page links to its instructions for changing a device's type.

A few more things to know before you start:

- **The feature is in English only,** according to Google's help page.
- **Color is optional.** If your light does not support color, it will still brighten and dim.
- **Dimming is what makes it a fade.** A smart plug that only switches on and off cannot slowly brighten a lamp. Use a bulb or dimmer that can dim.
- **Leave the lamp's own switch on.** A smart bulb with no power cannot hear Google Home.

Why this matters: most "it didn't work" problems start here. If Google Home does not treat the device as a light, no voice command or automation will start the effect.

## Step 2: Start the wake light effect by voice

These are the commands from Google's help page. Say "Hey Google" first.

- **All lights in the room you are in:** "Wake my lights"
- **All lights in another room:** "Wake the lights in bedroom"
- **One light:** "Wake" followed by the light's name, such as "Wake bedside lamp"

For bedtime, the matching commands are "Sleep my lights", "Sleep the lights in bedroom", and "Sleep" plus the light's name. Gentle Sleep sets the lights to a warm white, then slowly dims them over 30 minutes.

Try this once in the evening, while you are awake, so you can see how dim the light starts and how fast it rises.

## Step 3: Schedule it once, or link it to your alarm

**For one morning,** say "Hey Google, wake my lights at 6 AM". Google says you can say this up to 24 hours before the start time. Treat it as a one-time schedule, not a daily one.

**For your alarm,** say "Hey Google, turn on Gentle Wake Up" while you are in the same room as the lights, or "Hey Google, turn on Gentle Wake Up in bedroom" from another room. Google says you only need to say this once. After that, the lights in the same room as that speaker or display follow any morning alarm you set on it.

Linking to the alarm is handy if your wake time changes, because the lights move with the alarm. If you want the same time every weekday, the automation in the next step is more predictable.

## Step 4: Run it every day with a Google Home automation

For a wake light that repeats on chosen days, use a Google Home automation. Google's [Automations Script Editor](https://developers.home.google.com/automations/starters-conditions-and-actions) lists a wake light effect action, `device.command.LightEffectWake`. It gradually increases the light's brightness and, if the light supports it, changes the color temperature. Its duration can be 5 minutes to 1 hour.

Google's [scripted automation guide](https://developers.home.google.com/codelabs/create-a-scripted-automation) shows where to put it:

1. Open Google Home for web and select the automations tab (the icon with three stars).
2. Click **+ Add new** and delete the template in the script editor.
3. Paste the script below. Change `Bedside lamp - Bedroom` to your light's name and room, which the editor can autocomplete.
4. Click **Validate**, fix anything it underlines, then click **Save**.
5. Make sure the **Activate** switch under the script is on.

```yaml
metadata:
  name: Weekday wake light
  description: Slowly brighten the bedside lamp before the weekday alarm
automations:
  - starters:
      - type: time.schedule
        at: 6:00 am
        weekdays:
          - MON
          - TUE
          - WED
          - THU
          - FRI
    actions:
      - type: device.command.LightEffectWake
        devices: Bedside lamp - Bedroom
        duration: 30min
```

What each part does:

- **Starter:** `time.schedule` starts the automation at 6:00 AM. The `weekdays` list limits it to Monday through Friday. Leave `weekdays` out to run it every day ([schedule starter docs](https://developers.home.google.com/automations/schema/reference/standard/time_schedule_event)).
- **Action:** the wake light effect starts at 6:00 AM and reaches full brightness 30 minutes later, around 6:30 AM. Set the start time by subtracting the duration from your wake time.

Google notes that all household members can see when these automations run, and that routines are for convenience, not safety-critical use. Keep a normal alarm as your backup.

## What you need

- **A Google Home or Nest speaker or display,** for the voice commands and for alarm-linked Gentle Wake Up. The scheduled automation runs from your Google Home account.
- **A smart light that Google Home can dim,** set up as a Light in the Google Home app.
- **A bedside lamp is a good start.** Point it away from anyone who should keep sleeping.

The [device guide](/getting-started/device-guide.html#bulb) lists the smart bulbs I recommend: the THIRDREALITY Zigbee Smart Color Bulb ZL1, which goes from warm to cool white, and the Sengled Zigbee Smart Bulbs for plain white. Both need a Zigbee hub. Google Home and Nest speakers do not have Zigbee or Z-Wave built in, so those bulbs would reach Google Home through a separate hub. On Google Home, first check that any light you already own shows up as a dimmable Light in the app.

## Troubleshooting

- **Nothing happens when you say "wake my lights":** Check that the device is online and set up as a Light in the Google Home app. Try "turn on" and "dim" first to see if Google Home can control it at all.
- **The light jumps straight to full brightness:** The device may only switch on and off, like a basic smart plug. Use a bulb or dimmer that dims.
- **It ran once, then never again:** A spoken "at 6 AM" schedule is one time only. Link it to your alarm, or use the daily automation in Step 4.
- **The lights follow the wrong room:** Alarm-linked Gentle Wake Up uses the lights in the same room as the speaker or display. Check the room each device is assigned to.
- **The start is too bright:** Test the lowest level the bulb can reach. If it is still too bright, turn the lamp away from the bed.
- **It runs on a day off:** Check the `weekdays` list, or turn off the Activate switch for a vacation.

## FAQ

### What is the Google Home wake light effect?

It is Google's Gentle Wake Up. It slowly brightens your smart lights over 30 minutes to imitate a sunrise, so the room gets lighter before you get up.

### How do I start the wake light effect?

Say "Hey Google, wake my lights" to start it now. To start it later, say "Hey Google, wake my lights at 6 AM", link it to your morning alarm with "Hey Google, turn on Gentle Wake Up", or schedule it with an automation.

### Can I change how long the fade lasts?

By voice, Google describes a 30 minute fade. In an automation, the wake light effect action takes a duration from 5 minutes to 1 hour.

### Does it work with any smart bulb?

It works with smart lights, switches, and plugs set up as a Light in the Google Home app. For a real fade, the device needs to be able to dim.

### Can Google Home dim the lights slowly at bedtime too?

Yes. Gentle Sleep sets the lights to a warm white and slowly dims them over 30 minutes. Say "Hey Google, sleep my lights" to start it.

## Related guides and recipes

- [Set up gradual wake-up lighting](/automation/lighting/wake-up-lights.html)
- [Sunrise alarm with smart bulbs](/articles/sunrise-alarm-smart-bulbs.html)
- [Smart home tips for light sleepers](/articles/smart-home-tips-for-light-sleepers.html)
- [Start a quiet good-morning routine](/automation/daily-routines/morning-routine.html)
- [Start a wind-down bedtime routine](/automation/daily-routines/bedtime-routine.html)
- [Smart bulbs vs. smart switches after a power outage](/articles/smart-bulbs-vs-smart-switches-power-outages.html)
