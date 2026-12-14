---
layout: automation
redirect_from:
  - /automation/contact/toggle-lights-door.html
date: 2025-11-28
title: How to make interior lights turn on when a door opens
description: Light closets, pantries, and utility rooms the moment the door opens, using a door sensor, while the regular wall switch still works.
keywords: door sensor automation, contact sensor lights, automatic closet lights, door activated lighting, smart door sensor
last_modified_at: 2026-12-14
image: /assets/img/social/recipes/lighting/toggle-lights-door.png
compact: true
faqs:
  - question: Should the light turn off as soon as the door closes?
    answer: Only for a small closet where the light is visible from outside. For a pantry or room, use a short delay and keep the wall switch as the immediate fallback.
  - question: Why does the light turn on when nobody is using the closet?
    answer: Check magnet alignment and make sure the sensor reports closed reliably. A loose sensor or a door that flexes can create false open events.
  - question: Can this work when the internet is down?
    answer: It can when the hub and devices support local automation. Regardless, the physical wall switch should always work normally.
products:
  - job: "Detect an open door"
    body: "[SONOFF SenseGuard Gen2 Zigbee contact sensor](https://www.amazon.com/dp/B0GKFB3XCL/ref=nosim?tag=madsk0f-20). Test the closed state before relying on it."
  - job: "Dim a fixed light"
    body: "[UltraPro Z-Wave Long Range Dimmer](https://www.amazon.com/dp/B0FX36Z8VN/ref=nosim?tag=madsk0f-20). Verify hub compatibility. Keep the physical paddle usable."
  - job: "Switch a fixed light on or off"
    body: "[Leviton DG15S Zigbee switch](https://www.amazon.com/dp/B000U39QL6/ref=nosim?tag=madsk0f-20). Keep the physical paddle usable."
tags: [lighting, door-sensors]
---

# How to make interior lights turn on when a door opens

{% include content-hero.html src="/assets/img/social/recipes/lighting/toggle-lights-door.svg" alt="Opening a door turns on the nearby light while manual control remains available" %}

To make the interior lights in a closet or pantry turn on when the door opens, use a door sensor and let your hub switch the light on. If the automation is unavailable, the familiar wall switch still works.

**Best for:** Closets, pantries, linen cupboards, and utility spaces where opening one door clearly means someone needs light.

**Not for:** A shared room or exterior door where normal door traffic would make the light surprising. Use a motion or presence recipe when the door does not reliably mean someone entered the lit space.

## Why this exists

The pantry or utility-room light should be on before anyone has to reach for the switch. A contact sensor sees the action that starts the task - opening the door - more decisively than a motion sensor in a small enclosed space. The physical switch remains the Level 1 fallback for guests, maintenance, and every failure mode. For more on the sensor, the switch, and a safe off delay, see the guide to [closet and pantry lights that turn on when the door opens](/articles/closet-light-turns-on-when-door-opens.html).

## Logic

<div class="automation-example">IF the closet door opens AND the closet is dark
THEN turn on the closet light</div>

<picture class="automation-diagram"><source media="(max-width: 600px)" srcset="/assets/img/diagrams/door-lighting-flow-stacked.svg"><img src="/assets/img/diagrams/door-lighting-flow.svg" alt="The door opens, the lighting condition is checked, and the closet light turns on while manual control remains available." width="960" height="280" loading="lazy"></picture>

- **Trigger:** The contact sensor changes from closed to open.
- **Conditions:** The space is dark enough, or it is within the hours when automatic light makes sense.
- **Action:** Turn on the light at the desired brightness.
- **Wait / timeout:** None for turn-on. A separate close or timeout rule may turn it off later.
- **Stop condition:** A manual wall-switch change is an explicit choice and should not be immediately reversed.
- **Manual override:** The wall switch still wins.



## What I used

{% include product-list.html %}

See [recommended gear](/getting-started/device-guide.html#products-i-have-used) for the job-first checklist. Amazon product links on this page are affiliate links, and I earn from qualifying purchases. Product recommendations and the affiliate relationship are explained in the [disclosure](/disclosure.html).

## Setup notes

<div class="setup-steps">
  <div class="setup-step">
    <h3>Mount and test</h3>
    <ul>
      <li>Mount the magnet and sensor where the door closes consistently.</li>
      <li>Open and close the door ten times and confirm every state change appears in the hub.</li>
    </ul>
  </div>
  <div class="setup-step">
    <h3>Start simply</h3>
    <ul>
      <li>Turn the light on when the door opens.</li>
      <li>Add a light-level condition only after the basic trigger is reliable.</li>
    </ul>
  </div>
  <div class="setup-step">
    <h3>Choose a safe off rule</h3>
    <ul>
      <li>For a closet, turn off after the door is closed for one minute.</li>
      <li>For a pantry, start with a longer delay so it does not turn off during a quick return trip.</li>
    </ul>
  </div>
</div>

Want this on your fridge? This recipe is in the [free 10 starter recipes PDF](#newsletter-signup-heading), one printable page with a QR code back here.

## Platform notes

The reusable requirement is that the platform receives a reliable open or closed state and can command the light without disabling its physical control. See the [platform guides](/platforms/) for the broader fit and maintenance tradeoffs.

### Amazon Alexa

Use an Alexa routine only when the contact sensor appears as an open-state trigger under **When**. Amazon defines open and closed reporting through its [contact-sensor interface](https://developer.amazon.com/docs/alexaplus/device-apis/alexa-contactsensor.html), but an individual integration still decides whether that state is available to routines.

### SmartThings

Create an automatic SmartThings Routine with contact open as the IF condition and light on as the THEN action. Use a complementary close or delayed-off routine only after the open action is dependable. The available choices come from the device's exposed [SmartThings capabilities](https://developer.smartthings.com/docs/devices/capabilities).

### Hubitat

Use Hubitat [Room Lighting](https://docs2.hubitat.com/en/apps/room-lighting) for contact activation and override-aware off behavior. Basic Rules is sufficient when the job is simply open, turn on; closed for a delay, turn off.

### Home Assistant

I have not personally run Home Assistant. Treat it as a technical-fit option and adapt the same contact-state logic only after checking the current integration for the exact sensor and switch.

## Advanced features

<div class="card-grid">
{% capture card_list %}
<ul>
  <li><strong>Nighttime (10 PM - 6 AM):</strong> 30% brightness, warm white (2200K)</li>
  <li><strong>Daytime:</strong> 100% brightness</li>
</ul>
{% endcapture %}
{% include automation-card.html title="Day vs. night brightness" description="Adjust brightness based on time of day:" body=card_list %}
  
{% capture card_list %}
<ul>
  <li>Prevents lights turning off while door swings closed</li>
  <li>Avoids rapid on/off cycles during multiple trips</li>
  <li>Still energy efficient</li>
</ul>
{% endcapture %}
{% include automation-card.html title="Auto turn-off when door closes" description="Turn off light 2 minutes after door closes:" body=card_list %}
</div>

## Failure modes

- **The light does not turn on:** Check that the contact sensor reports open in the hub, then confirm the automation uses that exact entity.
- **The light turns on at random:** Realign the magnet and sensor. A door that flexes or a loose adhesive mount can briefly report open.
- **The light turns on during the day:** Add a light-level condition or limit the automation to the hours when the space is normally dark.
- **The light turns off while someone is using the space:** Increase the close delay. Do not use an instant off rule for a pantry or a space with more than one door.
- **The hub or internet is down:** The physical wall switch remains the fallback. Verify local behavior before depending on it.

## FAQ

### Should the light turn off as soon as the door closes?

Only for a small closet where the light is visible from outside. For a pantry or room, use a short delay and keep the wall switch as the immediate fallback.

### Why does the light turn on when nobody is using the closet?

Check magnet alignment and make sure the sensor reports closed reliably. A loose sensor or a door that flexes can create false open events.

### Can this work when the internet is down?

It can when the hub and devices support local automation. Regardless, the physical wall switch should always work normally.

## Related recipes

- [Turn lights on when you walk in](/automation/lighting/lights-on-motion.html)
- [Turn lights off after motion stops](/automation/lighting/lights-off-after-motion.html)
- [Disable automations when door is closed](/automation/lighting/disable-on-door-close.html)
- [Closet and pantry lights that turn on when the door opens](/articles/closet-light-turns-on-when-door-opens.html)
- [Lighting automations](/automation/lighting/)
- [Motion sensor placement guide](/articles/motion-sensor-placement.html)
- [PIR vs mmWave presence sensors](/articles/pir-vs-mmwave-presence.html)

{% include page-navigation.html
  left_url="/automation/lighting/"
  left_label="Back to lighting automations"
  right_url="/automation/"
  right_label="View all automations"
%}
