---
layout: guide
title: Aging-in-place smart home checklist
description: A free printable checklist for aging in place. Night lights, leak and smoke alerts, door reminders, and daily check-ins.
date: 2026-12-07
last_modified_at: 2026-12-07
keywords: aging in place smart home, aging in place checklist, smart home for seniors, fall prevention night lights, caregiver smart home
image: /assets/img/social/guides/aging-in-place-smart-home-checklist.png
---

# Aging-in-place smart home checklist

{% include content-hero.html src="/assets/img/social/guides/aging-in-place-smart-home-checklist.svg" alt="A printable checklist card titled Aging-in-place smart home checklist, with checked items and a toggle switch" %}

This free checklist helps you set up simple smart home automations that make it easier for an older adult to live safely and comfortably at home. It covers a lit path to the bathroom at night, leak and smoke alerts, door reminders, and gentle daily check-ins. Each item says why it matters, what the automation does, which recipe to follow, and what to buy. It is written for older adults setting things up for themselves and for adult children helping a parent.

<div class="print-actions">
  <button type="button" class="btn btn-secondary print-checklist-btn" id="print-checklist">Print this checklist</button>
</div>
<noscript><p class="print-actions">To print this checklist, use your browser's Print command.</p></noscript>
<script>(function(){var b=document.getElementById("print-checklist");if(!b)return;b.addEventListener("click",function(){window.print();});})();</script>

You do not need to do it all. Pick the one or two items that would help most in your home, get those working, and come back for the next. Every item keeps the normal switches and controls working, so the lights still work if the hub or app does not.

## The checklist

<div class="aging-checklist" markdown="0">
<ul>
<li><label><input type="checkbox"> <a href="#1-night-path-lighting">Night path lighting</a></label></li>
<li><label><input type="checkbox"> <a href="#2-bathroom-night-light">Bathroom night light</a></label></li>
<li><label><input type="checkbox"> <a href="#3-leak-and-freeze-alerts">Leak and freeze alerts</a></label></li>
<li><label><input type="checkbox"> <a href="#4-smoke-and-carbon-monoxide-alerts-with-lights">Smoke and carbon monoxide alerts, with lights</a></label></li>
<li><label><input type="checkbox"> <a href="#5-door-left-open-and-front-door-reminders">Door left open and front door reminders</a></label></li>
<li><label><input type="checkbox"> <a href="#6-a-daily-check-in">A daily check-in</a></label></li>
<li><label><input type="checkbox"> <a href="#7-voice-control-for-lights">Voice control for lights</a></label></li>
<li><label><input type="checkbox"> <a href="#8-stove-and-appliance-reminders">Stove and appliance reminders</a></label></li>
<li><label><input type="checkbox"> <a href="#9-medication-reminders">Medication reminders</a></label></li>
<li><label><input type="checkbox"> <a href="#10-simple-controls-for-caregivers">Simple controls for caregivers</a></label></li>
</ul>
</div>

Print the page and tick the boxes with a pen. You can tick them on screen too, but the page does not save them.

## Before you buy

Most of these automations need three things: a sensor, a way to control a light, and a hub that runs the rule. A hub is a small box (or a speaker with a hub built in) that talks to your sensors and switches.

- **Match the radio.** Sensors and switches use a radio such as Zigbee or Z-Wave. Buy the one your hub speaks.
- **Z-Wave and voice assistants.** Z-Wave devices do not work with Alexa or Google Home hubs on their own. If you use Alexa or Google Home, pick the Zigbee option below, or add a hub that supports Z-Wave. Some Echo models have a Zigbee hub built in. The table on the [device guide](/getting-started/device-guide.html) shows which hubs support which radio.
- **Prefer local rules.** A hub that runs rules locally keeps the core automations working if the internet drops. See [choose the right platform](/getting-started/choose-the-right-platform.html) if you are still picking one.

Every product below is on the [device guide](/getting-started/device-guide.html), with one Zigbee and one Z-Wave pick for each job.

Amazon and The Smartest House product links are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html).

## 1. Night path lighting

**Why it matters:** A dark hallway or bedroom on the way to the bathroom is hard to walk safely, and fumbling for a switch in the dark is no fun.

**The simple automation:** At night, motion in the hallway or bedroom turns on the light there at a low level. A few minutes after motion stops, it turns off. During the day, nothing happens.

**Recipe:** [Turn lights on with motion sensors](/automation/lighting/lights-on-motion.html). For the shutoff, see [turn lights off after motion stops](/automation/lighting/lights-off-after-motion.html).

**What to buy:**
- A motion sensor, a small battery device that notices movement. Zigbee: [Aeotec SmartThings Motion Sensor](https://www.amazon.com/dp/B095TZTGNB/ref=nosim?tag=madsk0f-20). Z-Wave: [Zooz ZSE70 Outdoor/Indoor Motion Sensor](https://www.amazon.com/dp/B0DCL43CS2/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-800-series-z-wave-long-range-outdoor-motion-sensor-zse70-800lr-motion-temp-lux?sca_ref=12757918.GPRWSTNoUrpgR).
- A way to dim or switch the light. A smart dimmer replaces the wall switch and sets how bright the light is: [UltraPro Z-Wave Long Range Dimmer](https://www.amazon.com/dp/B0FX36Z8VN/ref=nosim?tag=madsk0f-20), or the [Enbrighten Zigbee In-Wall Smart Dimmer](https://www.amazon.com/dp/B08428GDS8/ref=nosim?tag=madsk0f-20) on Zigbee (it needs a neutral wire). For a plug-in lamp, a smart bulb such as the [Sengled Zigbee Smart Bulbs, soft white, dimmable (4-pack)](https://www.amazon.com/dp/B072M5RT6L/ref=nosim?tag=madsk0f-20) works without touching wiring. Leave that lamp's wall switch on.

Give the lights a long timeout at night, so they do not turn off while someone is walking slowly. The wall switch still works if the automation does not.

## 2. Bathroom night light

**Why it matters:** A bright bathroom light at 2 AM is hard on sleepy eyes. A dim light is enough to see, and it is kinder to anyone still asleep.

**The simple automation:** At night, motion in the bathroom turns the bathroom light on at about 10 percent. The light turns off a while after motion stops.

**Recipe:** [Bathroom night light automation](/automation/lighting/bathroom-night-light.html).

**What to buy:**
- A bathroom sensor that senses motion and light, so it knows when the room is already dark. Zigbee: [Aqara Presence Sensor FP300](https://www.amazon.com/dp/B0FG2MD3YP/ref=nosim?tag=madsk0f-20) (it runs on Zigbee or Thread, so pick Zigbee mode when you pair it). Z-Wave: [Aeotec TriSensor 8](https://www.amazon.com/dp/B0D47WR1S2/ref=nosim?tag=madsk0f-20).
- A dimmer for the bathroom light, such as the [UltraPro Z-Wave Long Range Dimmer](https://www.amazon.com/dp/B0FX36Z8VN/ref=nosim?tag=madsk0f-20) or the [Enbrighten Zigbee In-Wall Smart Dimmer](https://www.amazon.com/dp/B08428GDS8/ref=nosim?tag=madsk0f-20).

A plain motion sensor can miss someone who is sitting still or behind a shower curtain. Start with a longer timeout so the light stays on through a bathroom visit.

## 3. Leak and freeze alerts

**Why it matters:** A slow leak under a sink or a cold room in winter can go unnoticed for a long time, especially if nobody visits that part of the house every day.

**The simple automation:** When a leak sensor gets wet, it sends a phone alert that names the spot, to more than one person. Separately, a temperature sensor sends an alert if a room or a spot near pipes gets too cold.

**Recipes:** [Water leak detection alerts](/automation/security/water-leak-response.html) and [cold-room temperature alerts](/automation/climate/room-heater-maintain-temp.html).

**What to buy:**
- A leak sensor, a small puck that sits on the floor and notices water touching its contacts. Zigbee: [THIRDREALITY WL2 Zigbee water leak sensor](https://www.amazon.com/dp/B0GK19F6Z2/ref=nosim?tag=madsk0f-20). Z-Wave: [NEO Z-Wave Plus 700 water leak sensor](https://www.amazon.com/dp/B0FSKFCKTB/ref=nosim?tag=madsk0f-20).
- A temperature sensor, for a cold room, basement, or crawlspace. Zigbee: [THIRDREALITY Zigbee Temperature and Humidity Sensor Lite](https://www.amazon.com/dp/B0D2NVJTS3/ref=nosim?tag=madsk0f-20). Z-Wave: [Zooz ZSE44 800LR Temperature/Humidity XS Sensor](https://www.amazon.com/dp/B0B3G9Z4LJ/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-temperature-humidity-sensor-zse44?sca_ref=12757918.GPRWSTNoUrpgR).

Start with the water heater, under the kitchen and bathroom sinks, and the washing machine hoses. These alerts add an early warning. They do not replace proper heat or freeze protection for the house.

## 4. Smoke and carbon monoxide alerts, with lights

**Why it matters:** An alarm is easier to notice when the path lights come on too, and a phone alert can tell family that something happened.

**The simple automation:** When a listed smoke or carbon monoxide alarm sounds and your hub can receive that event, turn on the lights along the way out and send a phone alert naming the alarm. Nothing waits or delays.

**Recipe:** [Supplemental fire evacuation support](/automation/security/fire-safety.html).

**What to buy:**
- Keep the listed smoke and carbon monoxide alarms you already have, and test and replace them as the maker says. I do not list a smart smoke alarm on the [device guide](/getting-started/device-guide.html).
- Smart switches or bulbs for the path lights, from item 1.

This is a supplement to listed alarms, not a replacement. The alarms, clear exits, and a practiced way out still do the main job.

## 5. Door left open and front door reminders

**Why it matters:** An outside door or garage door left open is easy to forget, especially at bedtime or after bringing in groceries.

**The simple automation:** A door sensor reports when a door is open. If an outside door stays open longer than a few minutes, or is still open at bedtime, send one reminder. A bedtime check can also list any doors that are still open.

**Recipes:** [Alert when a door is left unlocked](/automation/security/door-unlocked-bedtime-check.html) for the bedtime check, and [garage door left open alarm and alerts](/automation/security/garage-door-notification.html) for a door that stays open too long. The [goodnight scene guide](/articles/goodnight-scene-lights-off-lock-doors.html) shows a one-tap bedtime check.

**What to buy:**
- A door sensor (also called a contact sensor). It has two parts, a sensor and a small magnet, and reports open when they move apart. Zigbee: [SONOFF SenseGuard Gen2 Zigbee contact sensor](https://www.amazon.com/dp/B0GKFB3XCL/ref=nosim?tag=madsk0f-20). Z-Wave: [Zooz ZSE41 800LR Open/Close XS Sensor](https://www.amazon.com/dp/B09JKKLRLW/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-open-close-sensor-zse41?sca_ref=12757918.GPRWSTNoUrpgR).

A door sensor knows if a door is open or closed. It does not know if the door is locked. Start with reminders, and let a person decide what to do.

## 6. A daily check-in

**Why it matters:** Many families like a small, quiet sign that a parent's day has started, without a camera or a phone call every morning.

**The simple automation:** A smart button by the coffee maker or kettle is pressed once each morning to say "I'm up." Or a motion sensor in the kitchen notices the usual morning activity. If the button or motion has not happened by an agreed time, one family member gets a gentle note to check in.

**Recipe:** [Daily check-in automation for older adults](/automation/notifications/daily-check-in.html). A caregiver who wants to look at the house can also use [house status check on demand](/automation/notifications/house-status-on-demand.html), which puts the house into one message.

**What to buy:**
- A smart button, a small battery remote with one or more buttons. Zigbee: [SONOFF SNZB-01P Zigbee Wireless Button](https://www.amazon.com/dp/B0CL9JTMWF/ref=nosim?tag=madsk0f-20). Z-Wave: [Zooz ZEN34 800LR Z-Wave Remote Switch](https://www.amazon.com/dp/B08TMWLY74/ref=nosim?tag=madsk0f-20), also at [The Smartest House](https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-remote-switch-zen34-battery-powered?sca_ref=12757918.GPRWSTNoUrpgR).
- Or a motion sensor from item 1.

Agree on the plan together first, including what time counts as late and who gets the note. A motion sensor can miss someone who is sitting still, so treat a missing signal as a reason to call, not as proof that something is wrong. This is a friendly check-in. It is not a medical alert system.

## 7. Voice control for lights

**Why it matters:** Asking for a light by voice helps when reaching a switch is awkward, or when your hands are full.

**The simple automation:** A phrase like "turn on the living room lamp" turns the light on or off. A routine can also run several steps from one phrase, such as "good night."

**Guide:** [Start an Alexa smart home](/articles/start-an-alexa-smart-home.html) walks through a first voice-controlled light, one step at a time. Other voice assistants work in a similar way.

**What to buy:**
- A smart bulb for a lamp, such as the [Sengled Zigbee Smart Bulbs, soft white, dimmable (4-pack)](https://www.amazon.com/dp/B072M5RT6L/ref=nosim?tag=madsk0f-20), or a smart switch or dimmer from item 1.
- A speaker or display you already own, if it has a voice assistant. Z-Wave lights need a hub in between, since Alexa and Google Home hubs do not speak Z-Wave.

Keep the normal switch for every light. Voice is an extra way in, not the only way.

## 8. Stove and appliance reminders

**Why it matters:** Cooking often gets interrupted by the doorbell, a phone call, or a good book. A reminder that stays visible helps someone remember to check the stove.

**The simple automation:** Starting to cook also starts a timer or a "cooking" mode. When the time is up, a reminder appears and stays until someone checks the stove and clears it.

**Recipe:** [Stove left on alarm: a cooking reminder that persists](/automation/security/stove-left-on-alert.html).

**What to buy:**
- A kitchen timer you already use, or a timer in your hub. No special device is needed.
- Do not plug a stove or oven into a general smart plug to switch it off. Use only equipment approved for that appliance.

This is a reminder, not a safety system. It does not replace smoke alarms or checking the controls in person.

## 9. Medication reminders

**Why it matters:** A reminder at the usual time, somewhere people already look, is easier than relying on memory alone.

**The simple automation:** At the chosen time, a reminder appears on a dashboard or a phone. Pressing a smart button marks it as done and clears the reminder. If it is not marked done after a while, the reminder can repeat or send a note to a family member.

**Recipe:** [Medication reminder automation](/automation/notifications/medication-reminder.html). For reminders that stay visible until someone marks them done, see [status tiles](/automation/notifications/status-tiles.html).

**What to buy:**
- A smart button from item 6, placed next to where the medication is kept.

Always follow the schedule from a doctor or pharmacist. A smart home reminder is a helpful nudge, not a medical device.

## 10. Simple controls for caregivers

**Why it matters:** A parent, a visiting caregiver, or an adult child should be able to use the lights and check the house without learning an app.

**The simple automation:** One wireless button by the bed or a favorite chair turns on the lights in that room, or turns off the whole house at bedtime. A caregiver can also press one button and get a single message about the house, such as open doors or a leak.

**Recipes:** [Control lights with a wireless button or linked switch](/automation/lighting/wireless-button-linked-lights.html) and [house status check on demand](/automation/notifications/house-status-on-demand.html).

**What to buy:**
- A smart button from item 6. The Zooz ZEN34 has two paddles and can mount on a wall, which makes it feel like a normal switch.

Label the button in plain words, like "Lights" or "Good night." Keep every normal wall switch working, so guests and caregivers can always use the room the usual way.

## What smart gear does not replace

Smart home automations add a helpful layer. They do not replace:

- Listed smoke and carbon monoxide alarms, tested and replaced as the maker says.
- A medical alert system, if one is used.
- Grab bars, good lighting, clear walkways, and other home changes that reduce fall risks.
- Regular visits and phone calls from family and caregivers.

Sensors and hubs can fail, lose power, or go offline. Keep the normal switches and controls working, and have a backup plan that does not depend on the smart home.

## Where to start

If you are not sure where to begin, start with the night path to the bathroom. It needs one motion sensor and one light, and you will notice it working the first night. Then add a bathroom night light and a leak sensor. Add the reminders and check-ins once those feel natural.

New to smart homes? Get the [free starter setup guide](#newsletter-signup-heading) below. It is a printable four-weekend plan with a shopping list.

## FAQ

### Do I need a hub for this checklist?

For most items, yes, or a speaker with a hub built in. A hub connects the sensors and switches and runs the rules. Some Echo models have a Zigbee hub built in. Google Home and Apple Home need a separate hub for Zigbee and Z-Wave devices. The [device guide](/getting-started/device-guide.html) has a table of which hubs support which radio.

### Is this checklist only for older adults?

No. The same automations help anyone who wants a lit path at night, early leak alerts, or a reminder to check the stove. It is written with older adults and the family members helping them in mind.

### Can I print the checklist?

Yes. Use the "Print this checklist" button at the top of the page, or your browser's Print command. The printed copy keeps the checkboxes and leaves out the menus and signup form.

### Does this replace a medical alert system?

No. These automations are a supplement. A daily check-in or a door reminder can help family stay in touch, but it is not a medical alert system and does not replace one.

## Related guides and recipes

- [Bathroom night light automation](/automation/lighting/bathroom-night-light.html)
- [Turn lights on with motion sensors](/automation/lighting/lights-on-motion.html)
- [Water leak detection alerts](/automation/security/water-leak-response.html)
- [Supplemental fire evacuation support](/automation/security/fire-safety.html)
- [Daily check-in automation for older adults](/automation/notifications/daily-check-in.html)
- [Medication reminder automation](/automation/notifications/medication-reminder.html)
- [Leaving home for the holidays](/articles/leaving-home-for-the-holidays.html)
- [Choose smart home devices by radio](/getting-started/device-guide.html)
