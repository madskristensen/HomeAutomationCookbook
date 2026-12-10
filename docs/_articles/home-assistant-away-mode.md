---
cta_category: daily-routines
layout: guide
title: "Home Assistant away mode: set it when everyone leaves"
description: Set up away mode in Home Assistant. Count the people in the home zone, wait 15 minutes, check a guest toggle, then change lights and heat and tell everyone.
date: 2026-12-10
last_modified_at: 2026-12-10
image: /assets/img/social/platform-home-assistant.png
---

# Home Assistant away mode: set it when everyone leaves

{% include content-hero.html src="/assets/img/social/platform-home-assistant.svg" alt="Home Assistant connecting people, sensors, and devices for an away mode automation" %}

To set up away mode in Home Assistant, add each person with their phone, then start an automation when nobody is left in the home zone for about 15 minutes. Check a guest toggle and recent motion first. Then turn off lights, set back the heat, and send one short summary. A second automation switches back to Home when the first person returns.

The plan behind this, in plain words for any platform, is in the [away mode recipe](/automation/daily-routines/away-mode.html). This page is the Home Assistant version of it.

A quick honesty note: I run Hubitat at home, not Home Assistant. Everything here comes from Home Assistant's own documentation, linked as we go. The logic is the same one I trust on my own hub.

## The short answer

| Step | What to use in Home Assistant |
|---|---|
| Know who is home | A Person for each resident, with their phone from the Companion app |
| Know when the house is empty | The home zone. Its state is the number of people inside it |
| Do not trip on guests | A Toggle helper called Guest mode |
| Share the result | A Dropdown helper called House mode with Home, Away, and Guest |
| Act on it | One automation for leaving, one for coming back |

## Step 1: Add each person and their phone

Home Assistant decides who is home with the [Person integration](https://www.home-assistant.io/integrations/person/). Go to **Settings > People**, add each resident, and attach the device trackers that belong to them. The Home Assistant Companion app on each phone is the usual tracker.

You can attach more than one tracker to a person. If you also add a tracker that sees the phone on your home network, such as one from your router, Home Assistant trusts it over GPS while that person is home. That helps with the classic problem of GPS saying someone left while they are still in the backyard.

The home zone is created during setup with a 100 meter radius. You can change it under **Settings > Areas, labels & zones**. The [Zone documentation](https://www.home-assistant.io/integrations/zone/) explains how Home Assistant decides who is inside it.

Why this matters: the home zone's state is simply a count of people inside it. When the count reaches 0, the house is empty, as far as the phones know.

## Step 2: Create a Guest mode toggle and a House mode dropdown

Kids without phones, guests, and a sitter do not show up in the person count. A simple switch fixes that.

1. Go to **Settings > Devices & services > Helpers** and select **Create helper**.
2. Pick **Toggle** and name it Guest mode. Its entity becomes `input_boolean.guest_mode` ([Toggle helper docs](https://www.home-assistant.io/integrations/input_boolean/)).
3. Create one more helper. Pick **Dropdown**, name it House mode, and add the options Home, Away, and Guest. Its entity becomes `input_select.house_mode` ([Dropdown helper docs](https://www.home-assistant.io/integrations/input_select/)).

Put both on your main dashboard where the whole family can see them. Other automations, like [away lighting](/automation/security/away-lights.html), can then just check House mode instead of repeating the presence logic.

## Step 3: The away automation

Go to **Settings > Automations & scenes**, create a new automation, and switch to YAML, or paste this into the visual editor. Change the entity names to match yours.

```yaml
alias: "Away mode when everyone leaves"
triggers:
  - trigger: numeric_state
    entity_id: zone.home
    below: 1
    for: "00:15:00"
conditions:
  - condition: state
    entity_id: input_boolean.guest_mode
    state: "off"
  - condition: state
    entity_id: binary_sensor.hallway_motion
    state: "off"
    for: "00:15:00"
actions:
  - action: input_select.select_option
    target:
      entity_id: input_select.house_mode
    data:
      option: Away
  - action: light.turn_off
    target:
      area_id: living_room
  - action: climate.set_preset_mode
    target:
      entity_id: climate.thermostat
    data:
      preset_mode: away
  - action: notify.mobile_app_your_phone
    data:
      message: "Away mode is on. Living room lights are off and the thermostat is set to away."
```

What each part does:

- **Trigger:** the count of people in the home zone drops below 1 and stays there for 15 minutes. The wait is what stops a quick trip to the mailbox or a phone that dropped off Wi-Fi from flipping the house. The [trigger documentation](https://www.home-assistant.io/docs/automation/trigger/) covers this numeric state trigger. Newer versions also offer a Zone occupancy cleared trigger in the visual editor.
- **Conditions:** Guest mode is off, and the hallway motion sensor has seen nothing for 15 minutes. Motion is a reason to wait, not proof the house is empty.
- **Actions:** set House mode to Away, turn off one area's lights, set the thermostat's away preset, and send one notification that says what changed.

About the thermostat: use the away preset only if your thermostat lists one. Pick it from the list in the action editor, because preset names vary. On an ecobee, Home Assistant's [ecobee documentation](https://www.home-assistant.io/integrations/ecobee/) says the away preset holds until something changes it, so the coming home automation below has to set it back. If your thermostat has no preset, use a small setback with **Set target temperature** and keep safe limits on the thermostat itself.

For the notification, the Companion app creates a notify action for each phone, named like `notify.mobile_app_` plus your phone's name ([notification docs](https://companion.home-assistant.io/docs/notifications/notifications-basic/)).

## Step 4: The coming home automation

```yaml
alias: "Home mode when someone arrives"
triggers:
  - trigger: numeric_state
    entity_id: zone.home
    above: 0
conditions:
  - condition: state
    entity_id: input_select.house_mode
    state: Away
actions:
  - action: input_select.select_option
    target:
      entity_id: input_select.house_mode
    data:
      option: Home
  - action: climate.set_preset_mode
    target:
      entity_id: climate.thermostat
    data:
      preset_mode: home
  - action: notify.mobile_app_your_phone
    data:
      message: "Someone is home. House mode is back to Home."
```

This one has no wait on purpose. Coming home should feel instant. It also does not unlock the door. Phone location is a hint, not a key, so keep unlocking a deliberate action. The [arrival recipe](/automation/daily-routines/unlock-door-arrival.html) explains why.

## Step 5: Test it before it changes anything

1. For the first week, keep only the House mode change and the notification. Leave the lights and thermostat actions out.
2. Leave the house with each phone, one at a time, and check that the notification arrives after about 15 minutes.
3. Turn on Guest mode and leave again. Nothing should happen.
4. Come home and check that House mode returns to Home right away.
5. Open the automation's trace in Home Assistant to see which step ran and why.

Once a week goes by with no false Away, add the lights. Then add the thermostat. Locks, alarms, and the garage door deserve their own separate automations and tests.

## What you need

- **Home Assistant** with the Companion app on each resident's phone.
- **A motion sensor in a main walkway.** On Zigbee, the [Aeotec SmartThings Motion Sensor](https://www.amazon.com/dp/B095TZTGNB/ref=nosim?tag=madsk0f-20) is my favorite for fast reactions. On Z-Wave, the [Zooz ZSE70 Outdoor/Indoor Motion Sensor](https://www.amazon.com/dp/B0DCL43CS2/ref=nosim?tag=madsk0f-20) works. Home Assistant needs a radio for each: a USB stick like Connect ZBT-2 for Zigbee or ZWA-2 for Z-Wave. Home Assistant Yellow has Zigbee built in.
- **A thermostat Home Assistant can control.** The [ecobee Smart Thermostat Enhanced](https://www.amazon.com/dp/B09XXTQPXC/ref=nosim?tag=madsk0f-20) works over Wi-Fi. The [Honeywell Home T6 Pro Z-Wave thermostat](https://www.amazon.com/dp/B0BHTQF8NL/ref=nosim?tag=madsk0f-20) needs the Z-Wave stick. Check that it shows up as a climate entity before you build the automation.

Not on Home Assistant? Z-Wave sensors will not pair with an Amazon Echo or Google Home on their own, so pick the Zigbee sensor or check the [device guide](/getting-started/device-guide.html#motion) for what works with your hub. The [away mode recipe](/automation/daily-routines/away-mode.html) has notes for Alexa, SmartThings, and Hubitat.

Amazon product links are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Failure modes

- **Away turns on while someone is home:** someone without a tracked phone is inside. Use Guest mode, add a motion sensor where people actually walk, or lengthen the wait.
- **Away never turns on:** one person still shows as home. Open **Settings > People** and check which tracker is stuck.
- **A phone battery dies:** that person's state may not update. Treat it as uncertain, and keep the 15 minute wait.
- **The thermostat stays on away after you get home:** the coming home automation did not set it back. Check its trace and the preset name.
- **Home Assistant restarts while you are out:** check House mode when it comes back, and keep physical switches and the thermostat's own controls working.

## FAQ

### How does Home Assistant know when everyone has left?

The home zone counts the people inside it. Each person's state comes from the trackers attached to them, usually the Companion app on their phone. When the count is 0, nobody tracked is home.

### How long should Home Assistant wait before setting away mode?

Start with 15 minutes. It is far less annoying than lights going off on someone who is still in the house. Shorten it only after a few weeks without a false Away.

### Can Home Assistant lock the doors in away mode?

It can, but add that only after presence has proven reliable, and as its own automation. A wrong Away that turns off a lamp is a small problem. A wrong Away that locks someone out, or arms an alarm on a sleeping teenager, is not.

### What about kids or guests without a phone?

They do not count toward the home zone, so use the Guest mode toggle. Motion in a main walkway is a good second check.

## Related guides and recipes

- [Away mode automation for security and energy savings](/automation/daily-routines/away-mode.html)
- [Why arrive and leave triggers fail](/articles/why-arrive-leave-triggers-fail.html)
- [Away lighting](/automation/security/away-lights.html)
- [Safe thermostat auto-away for pets and pipes](/automation/climate/safe-thermostat-away.html)
- [Prepare the house when someone arrives](/automation/daily-routines/unlock-door-arrival.html)
- [Home Assistant technical-fit guide](/platforms/home-assistant.html)
