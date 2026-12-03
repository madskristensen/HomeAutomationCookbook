---
cta_category: appliances
layout: guide
title: "Fridge door sensor: what to use and where to mount it"
description: Put a door sensor on the fridge or freezer, mount it where a door left ajar still reads open, and get one alert before food warms up.
date: 2026-12-03
last_modified_at: 2026-12-03
image: /assets/img/social/guides/fridge-door-sensor.png
---

# Fridge door sensor: what to use and where to mount it

{% include content-hero.html src="/assets/img/social/guides/fridge-door-sensor.svg" alt="Two door sensors sending a signal, for a guide to choosing and mounting a fridge door sensor" %}

To get an alarm when the fridge door is left open, put a door sensor (also called a contact sensor) on the outside of the fridge, on the handle side. Your hub then sends one alert when the door stays open longer than a normal trip to the fridge. Test it with the door resting slightly open, because that is how fridges usually get left. The [fridge door left open alarm recipe](/automation/appliances/fridge-door-alert.html) has the full rule.

## The short answer

| Your fridge | What to use | Mount it |
|---|---|---|
| Single door | One door sensor | Sensor on the cabinet, magnet on the door, handle side |
| French doors | One door sensor per door | Top edge of each door, near the handles in the middle |
| Freezer drawer | One door sensor | Sensor on the cabinet, magnet on the drawer front |
| Chest or garage freezer | A temperature sensor, plus a door sensor if you like | Temperature sensor inside, door sensor on the lid edge |
| No hub and no smart home | A plain battery door alarm that beeps | On the door, as its instructions say |

A door sensor tells you the door is open. It does not tell you the food is warm. For a freezer nobody sees every day, add a temperature alert too.

## What you need

- **A door sensor.** It has two parts: the sensor and a small magnet. It reports open when the magnet moves away. On a Zigbee hub, the [SONOFF SenseGuard Gen2 Zigbee contact sensor](https://www.amazon.com/dp/B0GKFB3XCL/ref=nosim?tag=madsk0f-20) works. On a Z-Wave hub, use the [Zooz ZSE41 Open/Close XS Sensor](https://www.amazon.com/dp/B09JKKLRLW/ref=nosim?tag=madsk0f-20) (also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-open-close-sensor-zse41?sca_ref=12757918.GPRWSTNoUrpgR)).
- **A hub or app that can run the rule.** Each radio needs a hub that speaks it. Amazon Echo models with a built-in Zigbee hub can talk to Zigbee sensors, but not Z-Wave. Google Home and Apple Home need a hub or bridge in between for both. See the [device guide](/getting-started/device-guide.html#contact) for which hubs support which radio.
- **Optional, for a freezer: a temperature sensor.** The [freezer temperature recipe](/automation/notifications/freezer-temperature-power-loss.html) covers which one and how to set the threshold.

Amazon and The Smartest House product links are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Where to mount it

- **On the outside, not inside.** Cold and damp are hard on small batteries and electronics. Outside, the sensor stays at room temperature and is easy to reach.
- **On the handle side.** That edge moves the most when the door swings open, so a small gap still reads open. The hinge side barely moves when the door is ajar.
- **Sensor on the cabinet, magnet on the door.** Keep the two parts as close as the instructions say when the door is shut. A wide gap can read open all the time.
- **Clear of the gasket and hinges.** Nothing should catch or pinch it when the door closes.
- **Inside a freezer only if the label allows it.** Check the sensor's rated operating temperature first. If it does not cover freezer temperatures, keep it outside.

## Test it before you trust it

1. Open the door all the way and check the state in your app.
2. Close it firmly and check again.
3. Now rest the door so it looks shut but did not latch. This is the case that spoils food. If the sensor still says closed, move the magnet closer to the handle edge and test again.
4. Repeat a few times. Then time a normal grocery unload.

If a door that did not latch still reads closed, add a temperature alert as a backup. It catches what the door sensor misses.

## Then set the alert

Set the fridge delay a bit longer than your grocery unload, so normal use never sets it off. Give the freezer a shorter delay, because frozen food tolerates less warm air. Send one alert per open door, and reset only when the door closes. The [fridge door left open alarm recipe](/automation/appliances/fridge-door-alert.html) walks through it step by step.

The [free 10 starter recipes PDF](#newsletter-signup-heading) has more alert recipes like this one, one printable page each.

## Failure modes

- **Alerts during grocery loading:** Lengthen the delay a little. Do not remove the alert.
- **Door left ajar, no alert:** The gap was too small for the sensor. Move the magnet toward the handle edge, or add a temperature alert.
- **Says open when it is shut:** The two parts are too far apart. Realign them, then check the battery.
- **Sensor drops offline:** Fridges are big metal boxes. A plugged-in device on the same radio nearby can help the signal reach the hub.
- **Unknown state:** Treat it as not closed, and say so in the alert.

## FAQ

### Can I put a door sensor inside the fridge?

You can, but outside is easier. Inside, the cold and damp can shorten battery life, and the signal has to get through the fridge walls. If you do mount it inside, check the sensor's rated operating temperature first.

### Do I need a hub for a fridge door alarm?

For a phone alert, yes, or an app that supports the sensor. If you only want a beep in the kitchen, a plain battery door alarm does that without any hub.

### Will this work with Alexa or Google Home?

With Alexa, a Zigbee sensor can pair to an Echo that has a built-in Zigbee hub, and a routine can use the door opening as a trigger. Check that your sensor shows up as a trigger before you buy. Z-Wave sensors do not work with Alexa or Google Home on their own. Google Home and Apple Home need a hub that supports the sensor's radio. The [Start an Alexa smart home guide](/articles/start-an-alexa-smart-home.html) covers the basics.

## Related guides and recipes

- [Fridge door left open alarm with a door sensor](/automation/appliances/fridge-door-alert.html)
- [Monitor freezer temperature and outbuilding power](/automation/notifications/freezer-temperature-power-loss.html)
- [Low battery alerts](/automation/notifications/low-battery-alerts.html)
- [Garage door left open sensor: what to buy and where to mount it](/articles/garage-door-left-open-sensor.html)
