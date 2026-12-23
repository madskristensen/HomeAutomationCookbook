---
layout: automation
date: 2026-12-23
last_modified_at: 2026-12-23
image: /assets/img/social/recipes/climate/calendar-based-heating.png
title: Warm a room ahead of calendar events
description: Keep a bathroom or home office warm when your schedule changes. Start heating before calendar events like shifts or work-from-home days, instead of a fixed weekday schedule.
keywords: calendar thermostat automation, heating by calendar, shift work heating schedule, home office heating automation, smart thermostat schedule
compact: true
tags: [climate, bathroom]
faqs:
  - question: Why use a calendar instead of a weekly schedule?
    answer: A weekly schedule assumes the same days every week. Shift work, rotating schedules, and changing work-from-home days do not follow that pattern. A calendar event can change from week to week, and the heating follows it.
  - question: Which calendars work?
    answer: It depends on your platform. Some hubs and platforms can read events from a calendar account. If yours cannot, a shared calendar reminder will not control the heat, so use a manual switch or a schedule you update instead.
  - question: Can this control a space heater?
    answer: Do not switch a portable heater on or off with a general smart plug. Use the heater's own controls and safety features, or a thermostat or mini-split that is made to be controlled.
products:
  - job: "Heat the room under thermostat control"
    body: "A smart thermostat, such as the Wi-Fi [ecobee Smart Thermostat Enhanced](https://www.amazon.com/dp/B09XXTQPXC/ref=nosim?tag=madsk0f-20) or the [Honeywell Home T6 Pro Z-Wave thermostat](https://www.amazon.com/dp/B0BHTQF8NL/ref=nosim?tag=madsk0f-20). The Z-Wave thermostat needs a Z-Wave hub, and Alexa and Google Home hubs do not speak Z-Wave. Someone can still change the temperature at the wall."
  - job: "Know the room temperature"
    body: "For a room the thermostat does not measure well, a temperature sensor. On Zigbee, the [THIRDREALITY Zigbee Temperature and Humidity Sensor Lite](https://www.amazon.com/dp/B0D2NVJTS3/ref=nosim?tag=madsk0f-20). On Z-Wave, the [Zooz ZSE44 800LR Temperature/Humidity XS Sensor](https://www.amazon.com/dp/B0B3G9Z4LJ/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-temperature-humidity-sensor-zse44?sca_ref=12757918.GPRWSTNoUrpgR)."
---

# Warm a bathroom or home office ahead of calendar events


{% include content-hero.html src="/assets/img/social/recipes/climate/calendar-based-heating.svg" alt="A calendar event starting the heating in a bathroom or home office ahead of time" %}

If your days change from week to week, a fixed Monday to Friday heating schedule does not fit. This recipe warms a bathroom or home office ahead of events on a calendar, like a shift or a work-from-home day. The heat starts early enough that the room is comfortable when you need it, and goes back to the normal setting when the event ends or the room is no longer needed.

**Best for:** Shift workers, people with rotating schedules, and anyone whose work-from-home days change, with a thermostat or room heating your platform can control.

**Not for:** Switching portable space heaters with a smart plug, or a platform that cannot read calendar events.

## Why this exists

A weekly schedule is simple, but it heats the room on days you are not there and leaves it cold on days you are. Updating it by hand every week is easy to forget.

A calendar already holds the real schedule. If shifts or work-from-home days go into a calendar, the heating can follow those events instead of the day of the week.

## Logic

<div class="automation-example">IF a matching calendar event starts in the warm-up time
THEN set the room or thermostat to the comfort temperature

IF the calendar event ends
THEN return to the normal or setback temperature

OPTIONAL: skip if nobody is home
OPTIONAL: skip if a window in the room is open</div>

- **Trigger:** A calendar event starting soon, such as a shift or a work-from-home day.
- **Conditions:** The event title or calendar matches the ones you chose.
- **Action:** Set the comfort temperature for the room or the house.
- **Wait / timeout:** Start the warm-up before the event, based on how long the room takes to warm up.
- **Stop condition:** The event ends, or a setback time arrives.
- **Manual override:** Anyone can change the temperature at the thermostat or in the app.

## Setup notes

1. Put shifts or work-from-home days in a calendar your platform can read. Use a clear title or a separate calendar.
2. Check that your hub or platform can see those events and their start times.
3. Find out how long the room takes to warm up, and use that as the warm-up time.
4. Before the event starts, set the comfort temperature.
5. When the event ends, return to the normal or setback temperature.
6. Keep safe limits at the thermostat itself.
7. Test it with a sample event before relying on it.

## Platform notes

Every platform needs a calendar it can read, a way to act before an event starts, and heating it can control. Calendar support varies a lot, so check it first.

### Amazon Alexa

Alexa routines can use some calendar events as triggers, depending on the linked calendar and region. Check whether your routine can start ahead of an event. If not, a scheduled routine on fixed days may be simpler.

### SmartThings

Calendar support depends on available integrations. If events are not available, a virtual switch set by hand, or a schedule you update, can stand in.

### Hubitat

Hubitat does not read calendars out of the box. Check whether an integration you trust exposes calendar events before building on it.

### Home Assistant

Home Assistant can connect to some calendar services. A calendar trigger with an offset can start the warm-up before the event.

## Optional extras

### Skip when the house is empty

If a shift was cancelled but the event is still on the calendar, a presence condition can skip heating when nobody is home.

### Don't heat with a window open

If the room has a window sensor, skip or pause heating while the window is open. See [pause HVAC when a window stays open](/automation/climate/thermostat-windows-open.html).

## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html) for more. Amazon and The Smartest House product links on this page are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Failure modes

- **Room is cold when the event starts:** The warm-up time is too short. Start earlier.
- **Heating on a day with no event:** The event title or calendar filter matches too much.
- **No heating on an event day:** The calendar did not sync, or the event title changed.
- **Heat stays on after the event:** The end action is missing, or the event has no end time.
- **Thermostat schedule overrides it:** Check how the thermostat's own schedule interacts with changes from the hub.

## FAQ

### Why use a calendar instead of a weekly schedule?

A weekly schedule assumes the same days every week. Shift work, rotating schedules, and changing work-from-home days do not follow that pattern. A calendar event can change from week to week, and the heating follows it.

### Which calendars work?

It depends on your platform. Some hubs and platforms can read events from a calendar account. If yours cannot, a shared calendar reminder will not control the heat, so use a manual switch or a schedule you update instead.

### Can this control a space heater?

Do not switch a portable heater on or off with a general smart plug. Use the heater's own controls and safety features, or a thermostat or mini-split that is made to be controlled.

## Related recipes

- [Safe thermostat auto-away](/automation/climate/safe-thermostat-away.html)
- [Pause HVAC when a window stays open](/automation/climate/thermostat-windows-open.html)
- [Monitor a cold room without smart-plug heater control](/automation/climate/room-heater-maintain-temp.html)
- [Climate automations](/automation/climate/)

{% include page-navigation.html
  left_url="/automation/climate/"
  left_label="Back to climate automations"
  right_url="/automation/"
  right_label="View all automations"
%}
