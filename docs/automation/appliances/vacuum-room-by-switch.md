---
layout: automation
date: 2026-12-23
last_modified_at: 2026-12-23
image: /assets/img/social/recipes/appliances/vacuum-room-by-switch.png
title: Send the robot vacuum to one room with a switch
description: Clean one room without opening the vacuum app. Long-press a room's smart wall switch, or press a small wireless button, to send the robot vacuum to that room.
keywords: robot vacuum room cleaning, vacuum one room button, smart switch robot vacuum, long press vacuum, wireless button vacuum
compact: true
tags: [appliances, cleaning, buttons]
faqs:
  - question: Why use a long press instead of a double tap?
    answer: A double tap is easy to do by accident, especially for guests or kids turning the light on and off. A long press is deliberate, so the vacuum only starts when someone means it.
  - question: Does my wall switch support a long press?
    answer: Not every smart switch reports a long press or a double tap to the hub. Check the switch manual or the hub's device page. If it does not, a small wireless button in the room works just as well.
  - question: Can the vacuum clean just one room?
    answer: Only if the vacuum supports room or zone cleaning and your hub or platform can start that specific room. Check the vacuum's integration before setting this up.
products:
  - job: "Press to send the vacuum (wireless button)"
    body: "A smart button, a small battery remote. On Zigbee, the [SONOFF SNZB-01P Zigbee Wireless Button](https://www.amazon.com/dp/B0CL9JTMWF/ref=nosim?tag=madsk0f-20), which reports single, double, and long press. On Z-Wave, the [Zooz ZEN34 800LR Z-Wave Remote Switch](https://www.amazon.com/dp/B08TMWLY74/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-remote-switch-zen34-battery-powered?sca_ref=12757918.GPRWSTNoUrpgR). Z-Wave needs a Z-Wave hub, and Alexa and Google Home hubs do not speak Z-Wave."
  - job: "Long-press a room's wall switch"
    body: "A smart wall switch or dimmer that keeps its paddle working and reports a long press or multi-tap to your hub. Not every switch does. See [recommended gear](/getting-started/device-guide.html#lighting-control) and check the switch manual."
  - job: "Clean one room"
    body: "A robot vacuum that supports room or zone cleaning and can be started from your hub or platform. No personally verified recommendation yet. Confirm the vacuum exposes room cleaning to automation before relying on this recipe."
---

# Send the robot vacuum to one room with a switch or button


{% include content-hero.html src="/assets/img/social/recipes/appliances/vacuum-room-by-switch.svg" alt="A wall switch and a small wireless button sending a robot vacuum to clean one room" %}

Long-press a room's smart wall switch, or press a small wireless button in that room, to send the robot vacuum to clean just that room. There is no need to open the vacuum app or find the right room in a list. Use a long press or a dedicated button rather than a double tap, so guests and kids do not start the vacuum by accident.

**Best for:** Robot vacuums that support room cleaning from automation, and homes where one room often needs a quick clean, like the kitchen after dinner.

**Not for:** Vacuums that can only start a full clean, or switches that do not report a long press or multi-tap.

## Why this exists

Sending the vacuum to one room usually means unlocking a phone, opening an app, and picking the room. A press on the wall is faster, and anyone in the house can do it.

The catch is accidental presses. A double tap on a light switch is easy to do without meaning to. A long press, or a separate button, keeps the vacuum from starting when someone just wanted the light.

## Logic

<div class="automation-example">IF the room's wall switch is long-pressed
OR the room's wireless button is pressed
THEN send the robot vacuum to clean that room

IF the same press happens while the vacuum is cleaning that room
THEN send the vacuum back to its dock

OPTIONAL: skip if the vacuum is already cleaning another room</div>

- **Trigger:** A long press on the room's smart wall switch, or a press on the room's wireless button.
- **Conditions:** The vacuum is docked, or not already busy. Optionally skip during quiet hours.
- **Action:** Start the vacuum's room clean for that room.
- **Wait / timeout:** None.
- **Stop condition:** The vacuum finishes the room and docks, or the same press sends it back to the dock.
- **Manual override:** The vacuum's app or buttons still work as usual, and the wall switch still controls the light.

## Setup notes

1. In the vacuum app, set up the map and name each room.
2. Check that your hub or platform can start a clean for one named room.
3. Pick the trigger for each room: a long press on its smart wall switch, if the switch reports it, or a wireless button in the room.
4. Avoid double tap on a light switch. Guests often tap twice by habit.
5. Create one automation per room that sends the vacuum to that room.
6. Optionally make the same press send the vacuum home if it is already cleaning that room.
7. Test each room once, and make sure a normal light press does not start the vacuum.

## Platform notes

Every platform needs a switch or button that reports the press you choose, and a vacuum integration that can start a room clean. Check both before you buy anything.

### Amazon Alexa

Some smart switches and buttons can trigger Alexa routines, and some robot vacuums can be controlled by Alexa. Room cleaning from a routine depends on the vacuum's skill. If it is not available, use the vacuum app.

### SmartThings

Buttons and some switches report held or multi-tap events. Use a routine, or an advanced [SmartThings Rule](https://developer.smartthings.com/docs/automations/rules), to start the vacuum's room clean if the vacuum exposes it.

### Hubitat

[Rule Machine](https://docs2.hubitat.com/en/apps/rule-machine/rule-5-1) can react to a held or multi-tap event from a button or switch. The vacuum needs a driver that exposes room cleaning.

### Home Assistant

Many switches and buttons expose long press or hold events. A vacuum integration that supports sending the vacuum to a room or zone can be used as the action.

## Optional extras

### Skip quiet hours

Add a time condition so a press late at night does not start the vacuum.

### One button, several rooms

A button with single, double, and long press can send the vacuum to a different room for each press. Label it so everyone knows what each press does.

## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html) for more. Amazon and The Smartest House product links on this page are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Failure modes

- **Vacuum starts by accident:** The trigger is a double tap or a normal press. Move it to a long press or a separate button.
- **Long press does nothing:** The switch does not report long press to the hub. Check the device events, or use a wireless button.
- **Vacuum cleans the whole house:** The room clean command is not set up, or the room name changed after a remap.
- **Vacuum starts while busy:** Add a condition that the vacuum is docked.
- **Light stops working normally:** Check that the switch still controls the light locally after setup.

## FAQ

### Why use a long press instead of a double tap?

A double tap is easy to do by accident, especially for guests or kids turning the light on and off. A long press is deliberate, so the vacuum only starts when someone means it.

### Does my wall switch support a long press?

Not every smart switch reports a long press or a double tap to the hub. Check the switch manual or the hub's device page. If it does not, a small wireless button in the room works just as well.

### Can the vacuum clean just one room?

Only if the vacuum supports room or zone cleaning and your hub or platform can start that specific room. Check the vacuum's integration before setting this up.

## Related recipes

- [Start the robot vacuum when everyone leaves](/automation/appliances/robot-vacuum-auto-start.html)
- [Run the vacuum only while the house stays empty](/automation/appliances/vacuum-when-empty.html)
- [Control lights with a wireless button or linked switch](/automation/lighting/wireless-button-linked-lights.html)
- [Clean the pet area after the pet leaves](/automation/appliances/pet-area-spot-clean.html)

{% include page-navigation.html
  left_url="/automation/appliances/"
  left_label="Back to appliance automations"
  right_url="/automation/"
  right_label="View all automations"
%}
