---
cta_category: security
layout: guide
title: "Package detection sensor: get an alert when a delivery arrives"
description: Which sensor gives a useful package alert, from a motion sensor at the door to a sensor on a parcel box lid, and what each one can and cannot tell you.
date: 2026-12-17
last_modified_at: 2026-12-17
image: /assets/img/social/guides/package-detection-sensor.png
---

# Package detection sensor: get an alert when a delivery arrives

{% include content-hero.html src="/assets/img/social/guides/package-detection-sensor.svg" alt="A parcel box with a sensor on its lid sending a signal to a phone, for a guide to package detection sensors" %}

A smart sensor cannot see a package, but it can tell you a delivery probably just happened. For a heads up when someone comes to the door, use a motion sensor at the front door. For a much surer "a package went in" alert, put a door sensor on the lid of a parcel box or deck box, because the lid only opens when something goes in or comes out. Only a camera with package detection can confirm it is really a package. The [front door package delivery alert recipe](/automation/notifications/package-delivery-alert.html) has the full rule for the motion sensor version.

## The short answer

| What you want | What to use | What it tells you |
|---|---|---|
| A heads up when anyone comes to the door | A motion sensor near the front door | Someone was at the door. It could be a courier, a neighbor, or the cat. |
| Know a package went into a box | A door sensor on the lid of a parcel box | The lid opened. That is almost always a delivery or you. |
| Catch a box dropped into a bin | A vibration sensor inside the box | Something bumped the box. Tune it so wind and rain do not count. |
| Proof it is a package | A video doorbell or camera with package detection | A picture, plus a package label from the camera's own app |
| Know the doorbell rang | Your existing wired doorbell | See the [doorbell phone notification recipe](/automation/notifications/doorbell-notification.html) |

Small packages and flat envelopes are the hard part. A motion sensor still catches the person who drops them off, and a lid sensor still catches the lid opening, so both work no matter how small the package is.

## What you need

- **A motion sensor for the door.** On a Z-Wave hub, the [Zooz ZSE70 Outdoor/Indoor Motion Sensor](https://www.amazon.com/dp/B0DCL43CS2/ref=nosim?tag=madsk0f-20) (also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-800-series-z-wave-long-range-outdoor-motion-sensor-zse70-800lr-motion-temp-lux?sca_ref=12757918.GPRWSTNoUrpgR)) is built for outdoor use, and its Long Range radio helps when the porch is far from the hub. On a Zigbee hub, the device guide pick is the [Aeotec SmartThings Motion Sensor](https://www.amazon.com/dp/B095TZTGNB/ref=nosim?tag=madsk0f-20). It is an indoor sensor, so only use it where rain cannot reach it.
- **Or a door sensor for a parcel box lid.** This is a small sensor plus a magnet that reports open when the two move apart. On Zigbee, use the [SONOFF SenseGuard Gen2 Zigbee contact sensor](https://www.amazon.com/dp/B0GKFB3XCL/ref=nosim?tag=madsk0f-20). On Z-Wave, use the [Zooz ZSE41 Open/Close XS Sensor](https://www.amazon.com/dp/B09JKKLRLW/ref=nosim?tag=madsk0f-20) (also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-open-close-sensor-zse41?sca_ref=12757918.GPRWSTNoUrpgR)).
- **Or a vibration sensor for a bin without a hinged lid.** On Zigbee, the [THIRDREALITY Zigbee Smart Vibration Sensor](https://www.amazon.com/dp/B0C9DP249C/ref=nosim?tag=madsk0f-20). On Z-Wave, the [Zooz ZSE43 Tilt &amp; Shock XS Sensor](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-tilt-shock-sensor-zse43?sca_ref=12757918.GPRWSTNoUrpgR), which also works as a tilt sensor on a lid.
- **A hub or app that can send a phone alert.** Each radio needs a hub that speaks it. Amazon Echo models with a built-in Zigbee hub can use Zigbee sensors, but not Z-Wave ones. Google Home and Apple Home need a hub or bridge for both. The [device guide](/getting-started/device-guide.html#motion) shows which hubs support which radio.

Amazon and The Smartest House product links are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Where to put it

- **Motion sensor: aim it at the step, not the street.** Mount it under the porch roof, pointed down at the spot where packages land. Facing the sidewalk means an alert for every dog walker. The [motion sensor placement guide](/articles/motion-sensor-placement.html) covers height and angle.
- **Lid sensor: magnet on the lid, sensor on the box.** Put them on the side opposite the hinge, where the lid moves the most. Inside the box keeps rain off, but not winter cold, so check the sensor's rated operating temperature.
- **Vibration sensor: stuck to the inside wall of the bin.** Then tap the bin and drop a soft package in to tune the sensitivity, so a gust of wind does not count.
- **Check the signal from the spot itself.** A box at the curb or the end of a long driveway can be out of range. A plugged-in device on the same radio between the box and the hub helps, and so does a Z-Wave Long Range sensor if your hub supports Long Range.

## Then set the alert

Keep the alert honest. Say "Motion at the front door" or "Parcel box opened", not "Package delivered", so nobody runs to the door for the wind. Add a short cooldown, about 5 minutes, so one visit sends one alert. If you also have a door sensor on the front door and it opened in the last minute, skip the alert, because that was probably someone in the house.

Any hub that can send a phone notification can run this. Alexa routines, Google Home automations, SmartThings routines, Hubitat rules, and Home Assistant automations all work. The [front door package delivery alert recipe](/automation/notifications/package-delivery-alert.html) walks through the logic step by step.

Away for the holidays? A package sitting on the step is a sign nobody is home. Pair this alert with [lights that make the house look lived in](/automation/security/away-lights.html), and see [leaving home for the holidays](/articles/leaving-home-for-the-holidays.html) for the rest of the checklist.

The [free 10 starter recipes PDF](#newsletter-signup-heading) has more alert recipes like this one, one printable page each.

## Test it before you trust it

1. Walk up to the door the way a courier would, and check that one alert arrives.
2. Walk past on the sidewalk. You should get no alert.
3. Open and close the parcel box lid. Then open it just a little, the way a rushed courier might.
4. Wait out the cooldown and try again, to confirm the second visit also alerts.

## Failure modes

- **Alerts all day:** The motion sensor sees the street or a tree. Aim it lower, or narrow its view.
- **No alert for a small package:** The courier stayed out of the sensor's view. Point it at where packages actually get left.
- **Lid alert missing:** The magnet sits too far from the sensor when the lid is shut, or the lid barely opened. Move them toward the side that moves most.
- **Sensor drops offline:** It is out of range, or the battery is cold. Add a plugged-in device on the same radio nearby, and set up [low battery alerts](/automation/notifications/low-battery-alerts.html).
- **Unknown state:** Treat it as "check the door", and say so in the alert.

## FAQ

### Can a smart sensor tell a package from a person?

No. A motion sensor sees movement, and a lid sensor sees a lid open. Only a camera with package detection can tell you it is a package. The sensors are still useful, because they are cheap, private, and keep working without a cloud video plan.

### What is the best sensor for small packages?

A door sensor on a parcel box lid. It does not care how small the package is, only that the lid opened. A motion sensor also works if it points at the spot where the courier stands.

### Will this work with Alexa or Google Home?

With Alexa, a Zigbee sensor can pair to an Echo that has a built-in Zigbee hub, and a routine can use it as a trigger. Z-Wave sensors, like the Zooz picks above, do not work with Alexa or Google Home on their own, so use the Zigbee picks there or add a hub that speaks Z-Wave. Google Home and Apple Home need a hub that supports the sensor's radio. The [Start an Alexa smart home guide](/articles/start-an-alexa-smart-home.html) covers the basics.

## Related guides and recipes

- [Front door package delivery alert](/automation/notifications/package-delivery-alert.html)
- [Doorbell phone notification](/automation/notifications/doorbell-notification.html)
- [Motion sensor placement](/articles/motion-sensor-placement.html)
- [Away lights that make the house look lived in](/automation/security/away-lights.html)
- [Leaving home for the holidays](/articles/leaving-home-for-the-holidays.html)
