---
cta_newsletter: "Includes lights on with motion and lights off after motion, so your sensors have something to do."
cta_category: lighting
layout: guide
title: Motion sensor placement guide
description: Place motion and presence sensors so lights react the moment you walk in and stop false triggers. Practical tips for mounting, aiming, and testing.
date: 2026-09-09
last_modified_at: 2026-12-31
image: /assets/img/social/guides/motion-sensor-placement.png
---

# How to place motion sensors for reliable automations

{% include content-hero.html src="/assets/img/social/guides/motion-sensor-placement.svg" alt="Motion sensors positioned to detect entry before someone reaches the wall switch" %}

A good motion automation starts with where the sensor can see the useful event. The best device in the wrong place will still turn lights on too late, miss someone who is sitting still, or react to movement in the wrong room.

Use this guide for motion lighting, bathroom ventilation, arrival routines, and any other automation that depends on a sensor reporting a meaningful change.

## Start with the job

Before mounting anything, describe the event the automation needs:

- **Entry:** See someone approaching before they reach the switch.
- **Movement through a room:** Cover the path people normally take.
- **Still occupancy:** Keep detecting someone who is reading, working, or showering.
- **Outdoor arrival:** Detect activity in the intended area without treating passing traffic as an arrival.

A PIR sensor is usually a good fast trigger for movement. A presence or mmWave sensor can be a better hold signal when people remain still. Read [PIR vs mmWave presence sensors](/articles/pir-vs-mmwave-presence.html) when the automation needs more than a recent motion event.

{% include newsletter-early.html %}

## Place PIR sensors across the path

PIR sensors usually detect movement best when a person crosses their detection zones rather than walks directly toward the sensor. For an entry light, aim the sensor across the approach to the doorway so it sees the person before they reach the wall switch.

Choose a height and angle that cover the actual path, not just the center of the room. Corners can provide broad coverage, while a wall near an entry can provide a more deliberate direction of travel. Follow the sensor's installation instructions when they differ from these general patterns.

## Give presence sensors a clear boundary

Presence sensors can be useful in offices, bathrooms, and reading areas where a PIR may lose someone who is still. They also need more careful tuning. A sensor aimed through an open doorway, thin wall, or toward a nearby room can keep the wrong area occupied.

Start with the smallest range that covers the room. Test the places where someone sits or showers, then test the spaces that should not count, such as a hallway, neighboring room, fan, curtain, or nearby traffic.

## Avoid common false triggers

Keep the sensing area away from:

- Direct sunlight and strong reflections.
- Heating or cooling vents and rapid temperature changes.
- Ceiling fans, curtains, and other moving objects.
- Pet paths when the sensor is not pet-immune.
- Steam and water unless the sensor is specifically rated and approved for that location.
- Outdoor traffic, trees, and street activity when the sensor covers an exterior area.

Do not use motion or presence as proof that a home is empty, a doorway is safe, or a person has been identified. Those decisions need stronger signals and separate safety controls.

## Outdoor motion sensing

Outdoor placement adds weather, temperature, and moving-background problems. Use a sensor specifically rated for the exposure it will face, such as an outdoor-rated model with an appropriate IP rating. Do not assume an indoor sensor becomes outdoor-safe just because it is placed under an eave or inside a weatherproof enclosure. Follow the sensor and enclosure manufacturer's instructions.

Mount the sensor under an eave or other approved shelter when that still gives it the required view. Aim it away from passing cars, sidewalks, blowing branches, and reflective surfaces. Test it during daylight, darkness, rain, wind, and normal delivery or driveway activity before using it to trigger lights or notifications.

## Test before permanent mounting

Mount the sensor temporarily with tape or another reversible method. Watch its raw states before connecting it to lights, fans, locks, or other actions.

1. Walk every normal entry path.
2. Stand or sit in every area that should remain detected.
3. Walk past the room and use nearby doors to check for unwanted triggers.
4. Test normal conditions such as daylight, darkness, pets, fans, curtains, and steam.
5. Check how quickly the sensor reports motion and how long it takes to clear.
6. Adjust the position, angle, range, or zones and repeat the test.
7. Permanently mount it only after the coverage matches the job.

Start the automation with a notification or observation mode when a false action would be disruptive. Use a forgiving timeout until normal household behavior proves the placement reliable.

Once the sensors are placed, the [free 10 starter recipes PDF](#newsletter-signup-heading) has lights on with motion and lights off after motion ready to print.

## Sensors to start with

Pick by job. A PIR sensor (passive infrared, which notices body heat moving across it) is the fast trigger. A presence sensor uses mmWave, a small radar that can notice a person who is sitting still.

<div class="product-list" markdown="1">
<div class="product-item" markdown="1">
**Fast motion trigger (PIR)**

On Zigbee, [Aeotec SmartThings Motion Sensor](https://www.amazon.com/dp/B095TZTGNB/ref=nosim?tag=madsk0f-20). My favorite for fast reactions. Needs a Zigbee hub.

On Z-Wave, [Zooz ZSE70 Outdoor/Indoor Motion Sensor](https://www.amazon.com/dp/B0DCL43CS2/ref=nosim?tag=madsk0f-20) (also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-800-series-z-wave-long-range-outdoor-motion-sensor-zse70-800lr-motion-temp-lux?sca_ref=12757918.GPRWSTNoUrpgR)). It has a Long Range Z-Wave radio, so it can reach a garage or driveway.
</div>
<div class="product-item" markdown="1">
**Still presence (mmWave)**

On Zigbee, [Besisglas Zigbee Human Presence Sensor](https://www.amazon.com/dp/B0GYJ3LQ5W/ref=nosim?tag=madsk0f-20). It sees a person who is still, like at a desk. Or the [Aqara Presence Sensor FP300](https://www.amazon.com/dp/B0FG2MD3YP/ref=nosim?tag=madsk0f-20), which runs on Zigbee or Thread. Pick Zigbee mode when you pair it.

There is no Z-Wave presence sensor on my list yet. On Z-Wave, use the ZSE70 motion sensor and a longer off delay.
</div>
</div>

Z-Wave sensors need a Z-Wave hub, like Hubitat or SmartThings. Alexa and Google Home hubs do not speak Z-Wave. See the [device guide](/getting-started/device-guide.html#motion) for the full list. Amazon and The Smartest House product links on this page are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Failure modes

- **The light turns on after someone reaches the switch:** Aim a PIR across the approach and move it closer to the entry path.
- **A person disappears while sitting still:** Use a longer timeout, add a second sensor, or use presence sensing for the occupied area.
- **A neighboring room keeps the automation active:** Reduce presence range, narrow detection zones, or change the sensor angle.
- **Outdoor motion triggers too often:** Move the sensor away from traffic and moving vegetation, then retest in normal weather.
- **Steam or temperature changes cause unreliable results:** Move the sensor to a dry location and verify that its rating permits the environment.
- **The sensor becomes unavailable:** Keep the physical control usable and make missing data fail safely rather than look like an empty room.

## FAQ

### Should a motion sensor face the door?

Usually, aim a PIR so a person crosses its detection zones while approaching the door. A sensor pointed directly at someone walking toward it may detect them later than one placed across the path.

### Is a higher mounting position always better?

No. Use the height and field of view that cover the job without seeing unwanted areas. Follow the device instructions and test the actual room rather than relying on a general measurement.

### Can one sensor cover multiple rooms?

Sometimes, but wider coverage often creates false triggers or unclear room boundaries. Use one sensor per meaningful area when the automation needs reliable room-specific behavior.

### Should I use motion to turn lights off?

Use a delay after the last motion event, not an immediate off action. A PIR reports movement, not certainty that nobody remains. Presence sensing can help where people often sit still.

## Related recipes

- [Why motion lights turn off while you are still there](/articles/why-motion-lights-turn-off.html)
- [Turn lights on when you walk in](/automation/lighting/lights-on-motion.html)
- [Turn lights off after motion stops](/automation/lighting/lights-off-after-motion.html)
- [Turn on a dim bathroom light at night](/automation/lighting/bathroom-night-light.html)
- [Turn on the bathroom fan when a shower starts](/automation/climate/fan-shower.html)
- [PIR vs mmWave presence sensors](/articles/pir-vs-mmwave-presence.html)
- [Turn lights on when a door opens](/automation/lighting/toggle-lights-door.html)
- [Dog-bark intrusion deterrent](/automation/security/fake-dog-deterrent.html)
