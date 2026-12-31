---
cta_category: security
layout: guide
title: "Garage door left open sensor: what to buy and where to mount it"
description: Pick a garage door left open sensor that fits your door and hub, mount it where it reads open and closed reliably, and get an alert when it stays open.
date: 2026-11-01
last_modified_at: 2026-12-31
image: /assets/img/social/guides/garage-door-left-open-sensor.png
---

# Garage door left open sensor: what to buy and where to mount it

{% include content-hero.html src="/assets/img/social/guides/garage-door-left-open-sensor.svg" alt="A garage door with a tilt sensor on the top panel and a phone alert that the door is still open" %}

Use this page to pick a garage door sensor and mount it so it reports open and closed reliably. A tilt sensor on the top door panel is the easiest choice for most sectional doors. Once that reading is trustworthy, set an alert with the [garage door left open alert recipe](/automation/security/garage-door-notification.html). Closing the door automatically is a separate, stricter job. See [when auto close is safe](/articles/is-it-safe-to-auto-close-a-garage-door.html) before you add that.

## The short answer

| Your setup | Good fit | Mount it |
|---|---|---|
| Sectional door that rolls up | Tilt sensor | On the inside of the door, top panel or lower |
| Door that swings up in one piece | Tilt sensor | On the door, where it tips past level when open |
| You want app control too | Smart garage controller | Wired to the opener, as its instructions say |
| Side door or other hinged door | Contact sensor | On the frame, magnet on the door |

Pick one that works with your hub or app. Check the listing for the radio type your hub supports, such as Zigbee, Z-Wave, Matter, or Wi-Fi.

{% include newsletter-early.html %}

## What I'd buy

This is the Zigbee tilt sensor I use on my garage: the [THIRDREALITY Zigbee Smart Garage Door Tilt Sensor](https://www.amazon.com/dp/B0CZP2CJXF/ref=nosim?tag=madsk0f-20). It reads the door's angle, so it works on the moving panel without lining up a magnet with the frame. That is why a regular contact sensor is a poorer fit. If your hub is Z-Wave only, use the [Ecolink Z-Wave tilt sensor](https://www.amazon.com/dp/B01MRZB0NT/ref=nosim?tag=madsk0f-20).

Amazon product links on this page are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Three kinds of sensor

### Tilt sensor

A tilt sensor reports open when it tips past a set angle. It works anywhere on the door, on the top panel or halfway down. Height only changes how far the door opens before it reports open. Mounted higher, it reports sooner. Mounted lower, the door must be nearly fully open. It does not touch the opener. It runs on a battery.

### Contact sensor

A contact sensor has two parts. It reports open when the magnet moves away from the sensor. It suits hinged doors well. On a garage door, the gap and the movement can be hard to line up, so a tilt sensor is usually simpler.

### Smart garage controller

A controller connects to the opener. It reports the door state and can also open or close it from an app. If you only want an alert, you do not need one. If you do want remote closing, read [close a garage safely after an open-door alert](/automation/security/garage-auto-close.html) first.

## Where to mount it

- **Tilt sensor:** anywhere on the inside of the door, from the top panel to halfway down. Higher reports open sooner. Lower reports open only when the door is nearly fully open. Follow the arrow or orientation mark on the sensor.
- **Away from the rails and rollers:** nothing should hit it as the door moves.
- **Within range of the hub:** a detached or far garage may need a repeater, such as a plugged-in device on the same radio type.
- **Easy to reach:** you will change the battery someday.

## Test it before you trust it

1. Open the door all the way and check the state in your app.
2. Close it and check again.
3. Stop the door partway. Note when it starts to report open. That point depends on how high you mounted the sensor.
4. Repeat a few times over a day, including in cold weather if you can.

## Then set the alert

Once the sensor reports reliably, add the rule. Send an alert when the door has been open for about 10 to 15 minutes, plus a check at bedtime. Keep it alert-only. The [garage door left open alert recipe](/automation/security/garage-door-notification.html) walks through it.

The alert recipe is in the [free 10 starter recipes PDF](#newsletter-signup-heading), so you can keep it next to the opener while you test.

## Failure modes

- **Wrong state:** Recheck the mounting angle or the magnet gap, then the battery.
- **Sensor drops offline:** Move it, or add a repeater between the hub and the garage.
- **Alert after the door closed:** The sensor reported late. Make the rule check that the door is still open before it alerts.
- **Unknown state:** Treat it as not closed, and alert anyway.

## FAQ

### Do I need a smart garage door opener to get an alert?

No. A battery tilt sensor on the door is enough for an open-door alert. A smart controller is only needed if you also want to open or close the door from an app.

### Where should a garage door tilt sensor go?

Anywhere on the inside of the door, from the top panel to halfway down. Height only changes how far the door opens before it reports open. Higher reports sooner. Lower needs the door nearly fully open.

### Can the sensor close the door for me?

No. A sensor only reports. Closing needs a controller and opener built and approved for unattended closing. See the auto-close recipe for the precautions.

## Related guides and recipes

- [Garage door left open alarm and alerts](/automation/security/garage-door-notification.html)
- [Auto close a garage door safely after an alert](/automation/security/garage-auto-close.html)
- [Garage lights that follow doors, motion, and the TV](/automation/lighting/garage-lights-doors-motion-tv.html)
- [Why smart devices go offline](/articles/why-smart-devices-go-offline.html)
