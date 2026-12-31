---
layout: automation
date: 2025-11-28
title: Get notified when the dryer finishes
description: Get one alert when the dryer finishes so clothes do not sit and wrinkle. A vibration sensor spots the end of the cycle without touching dryer power.
keywords: dryer finished alert, dryer vibration sensor, laundry notification, dryer automation, dryer done notification
last_modified_at: 2026-12-31
image: /assets/img/social/recipes/appliances/dryer-done-notification.png
compact: true
faqs:
  - question: Why use vibration instead of a smart plug for a dryer?
    answer: Many electric dryers use a 240-volt high-current circuit that a normal smart plug cannot safely monitor. A battery vibration sensor is non-invasive when mounted away from hot and moving parts.
  - question: How long should vibration be absent before the dryer counts as finished?
    answer: Measure the dryer's longest normal pause and cooldown behavior, then use a delay comfortably longer than that observation.
  - question: What if the washer makes the dryer sensor vibrate?
    answer: Reposition the sensor, require sustained vibration before marking the dryer as running, and test washer-only cycles before trusting the alert.
quick_products:
  - name: "THIRDREALITY Zigbee Smart Vibration Sensor"
    note: "Battery Zigbee vibration sensor that sticks to the side of any gas or electric dryer. Needs a Zigbee hub or Echo with one built in."
    amazon: "B0C9DP249C"
products:
  - job: "Detect dryer vibration"
    body: "A battery vibration sensor feels shaking and reports it to your hub. Mount it on a cool, fixed exterior panel.\n\nOn Zigbee, [THIRDREALITY Zigbee Smart Vibration Sensor](https://www.amazon.com/dp/B0C9DP249C/ref=nosim?tag=madsk0f-20). The listing says it has adjustable sensitivity and needs a Zigbee hub. Echo models with a Zigbee hub built in also work.\n\nOn Z-Wave, [Zooz ZSE43 Tilt & Shock XS Sensor](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-tilt-shock-sensor-zse43?sca_ref=12757918.GPRWSTNoUrpgR). Sold by Zooz, not on Amazon. Z-Wave needs a Z-Wave hub, and Alexa and Google Home hubs do not speak Z-Wave. See [vibration sensing gear](/getting-started/device-guide.html#vibration-sensing) for more."
  - job: "Clear the waiting-laundry state"
    body: "A manual dashboard or phone action. Do not assume one sensor can reliably detect both vibration and door position."
tags: [appliances, laundry, notifications]
---

# Get notified when the dryer finishes

{% include content-hero.html src="/assets/img/social/recipes/appliances/dryer-done-notification.svg" alt="A dryer completion alert after sustained low power confirms the cycle has ended" %}

Detect a real drying cycle, wait through normal pauses, and send one alert when sustained vibration stops.

**Best for:** A dryer with a safe exterior mounting point and a vibration pattern that can be distinguished from nearby appliances.

**Not for:** A sensor mounted near heat, vents, belts, drums, controls, or other moving parts, or an ordinary smart plug connected to a 240-volt dryer circuit.

## Why this exists

Dryers can pause, reverse, tumble intermittently, or run a cooldown phase. Nearby washers can shake the same floor. A useful completion alert must prove the dryer was running and wait longer than its normal quiet periods.

Vibration sensing is imperfect, but it is non-invasive and does not put an unverified relay in the dryer's power path.

## Logic

<div class="automation-example">IF dryer vibration remains active for the calibrated start delay
THEN mark the dryer as running

IF vibration remains inactive for the calibrated finish delay
AND the dryer is marked as running
AND the sensor is available
THEN send one "Dryer finished" notification
AND mark laundry as waiting
AND clear the running marker</div>

- **Trigger:** Vibration remains active long enough to prove the dryer started.
- **Conditions:** The sensor is available and the dryer was not already marked as running.
- **Action:** Mark the dryer as running and clear any previous waiting-laundry state.
- **Wait / timeout:** Wait until vibration remains inactive longer than the dryer's longest observed pause or cooldown gap.
- **Stop condition:** Mark the cycle finished, send one notification, and set a waiting-laundry state.
- **Manual override:** A person can clear the waiting state without changing power to the dryer.



## What I used

{% include product-list.html %}

See the full [gear guide](/getting-started/device-guide.html#products-i-have-used) for the job-first checklist. Amazon and The Smartest House product links on this page are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## Setup notes

1. Find a fixed exterior panel that remains cool and does not block vents, labels, controls, or service access.
2. Attach the sensor securely with removable mounting material suitable for the surface.
3. Observe at least three full cycles, including cooldown and wrinkle-prevention behavior.
4. Record the shortest sustained vibration that proves a start and the longest quiet period during a cycle.
5. Run the washer by itself and confirm it does not mark the dryer as running.
6. Create separate running and waiting-laundry states.
7. Test with silent logging before enabling notifications.
8. Add one completion notification, not repeated announcements.

On Hubitat? I wrote an app for this: Appliance Cycle Monitor. It works with a vibration sensor and handles the running and finished states.

## Calibrate from evidence

The sensor's location matters as much as its sensitivity:

| Test | Expected result |
|---|---|
| Dryer off, washer running | Dryer remains idle |
| Door closes firmly | A bump does not prove a cycle started |
| Full dryer cycle | Sustained vibration marks running |
| Normal pause or cooldown | Dryer remains marked running |
| Cycle completed | One alert after the calibrated quiet delay |
| Sensor unavailable | State becomes unknown, not finished |

If the washer and dryer cannot be distinguished reliably, move the sensor or use professionally installed circuit-level energy monitoring.

## Advanced features

### Add one restrained reminder

Set a waiting-laundry state after completion. Send one later reminder if it remains set, then let the household clear it manually or through a separately verified door sensor.

### Respect wrinkle-prevention modes

Some dryers tumble again after the main cycle. Decide whether the household wants the alert at the main-cycle end or after all intermittent tumbling, then calibrate against that selected mode.

### Monitor sensor health

Alert on a low battery or stale sensor before laundry day. Never interpret unavailable as no vibration.

## Failure modes

- **Washer activity marks the dryer as running:** Reposition the sensor and require a longer sustained-start period.
- **A door slam starts the cycle marker:** Increase the start delay so a single bump cannot qualify.
- **Alert arrives during cooldown:** Lengthen the finish delay beyond the longest observed quiet period.
- **No alert arrives:** Confirm the sensor stayed attached, remained available, and set the running marker.
- **Duplicate alerts arrive:** Clear the running marker with the first completion event.
- **The sensor falls or gets hot:** Stop using that mounting point and inspect the sensor and adhesive.
- **Someone tries to add a normal smart plug:** Do not connect an ordinary inline plug to a high-voltage or high-current dryer circuit.

## FAQ

### Why use vibration instead of a smart plug for a dryer?

Many electric dryers use a 240-volt high-current circuit that a normal smart plug cannot safely monitor. A battery vibration sensor is non-invasive when mounted away from hot and moving parts.

### How long should vibration be absent before the dryer counts as finished?

Measure the dryer's longest normal pause and cooldown behavior, then use a delay comfortably longer than that observation.

### What if the washer makes the dryer sensor vibrate?

Reposition the sensor, require sustained vibration before marking the dryer as running, and test washer-only cycles before trusting the alert.

## Related recipes

- [Best power-monitoring plugs for washer, dishwasher, and TV alerts](/articles/best-power-monitoring-plugs-appliance-alerts.html)
- [Get notified when the washer finishes](/automation/appliances/washer-done-notification.html)
- [Appliance automations](/automation/appliances/)
- [Set away mode when everyone leaves](/automation/daily-routines/away-mode.html)

{% include page-navigation.html
  left_url="/automation/appliances/"
  left_label="Back to appliance automations"
  right_url="/automation/"
  right_label="View all automations"
%}
