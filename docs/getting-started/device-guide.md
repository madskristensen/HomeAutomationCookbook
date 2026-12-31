---
layout: guide
redirect_from:
  - /devices/index.html
  - /getting-started/devices/index.html
  - /getting-started/device-guide-mockup.html
title: Choose smart-home devices by radio
description: One Zigbee and one Z-Wave device for each job, from switches to leak sensors, plus which hubs support each radio.
last_modified_at: 2026-12-31
image: /assets/img/social/guides/choose-devices.png
---

# Choose smart-home devices by radio

{% include content-hero.html src="/assets/img/social/guides/choose-devices.svg" alt="Sensors, switches, plugs, and climate devices chosen for a specific household job" %}


Do not start with a brand or a box of discounted devices. Start with one household job, write the rule in plain English, and identify the capabilities that rule needs.

The goal is not to collect compatible gadgets. It is to buy the smallest amount of equipment that removes a repeated task or makes everyday life easier to manage.

Amazon and The Smartest House product links are affiliate links, and I earn from qualifying purchases. See the [disclosure](/disclosure.html) for details.

<div class="dm" markdown="0">
<p>Most jobs have two picks, one Zigbee and one Z-Wave. Some also have a Matter pick. Buy the one your hub supports.</p>
<div class="dm-filter" id="dm-filter" hidden><p class="dm-filter-label" id="dm-filter-label">Show devices for my hub</p><div class="dm-filter-btns" role="group" aria-labelledby="dm-filter-label">{% include works-with.html filters=true %}</div><p class="dm-filter-status" id="dm-filter-status" aria-live="polite"></p></div>
<p class="dm-badge-legend">The logos on each pick show which platforms it works with directly. The three arrows mean Matter. Hover over any logo to see its platform. Home Assistant may need a USB radio for Zigbee and Z-Wave devices, as shown in the hub table below. Zigbee devices connect directly to Alexa only on Echo models with a Zigbee hub. Z-Wave never connects directly to Alexa, Google Home, or Apple Home.</p>
<p class="dm-table-intro">A Matter controller sets up Matter devices. Matter devices that use Thread also need a Thread border router, which connects Thread devices to your home network. The <a href="/articles/matter-thread-compatibility-tracker.html">Matter and Thread compatibility tracker</a> has the full list of models.</p><table id="hub-table" class="dm-legend" role="table"><caption>Which hubs talk Zigbee, Z-Wave, or Matter</caption><thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader">Hub</th><th scope="col" role="columnheader">Zigbee</th><th scope="col" role="columnheader" class="dm-nowrap">Z-Wave</th><th scope="col" role="columnheader">Matter</th><th scope="col" role="columnheader">Thread</th><th scope="col" role="columnheader">Note</th></tr></thead><tbody role="rowgroup"><tr role="row"><th scope="row" role="rowheader">Amazon Echo</th><td role="cell" class="y" data-label="Zigbee">Yes, on some models</td><td role="cell" class="n" data-label="Z-Wave">No</td><td role="cell" class="y" data-label="Matter">Yes, on some models</td><td role="cell" class="y" data-label="Thread">Yes, on some models</td><td role="cell" class="dm-note" data-label="Note">Zigbee only on models with a built-in hub, like Echo (4th Gen), Echo Hub, and Echo Show 10 (3rd Gen). Matter: many Echo models, including Echo (4th Gen), Echo Hub, and Echo Dot. Thread: for example Echo (4th Gen), Echo Hub, and Echo Show 10 (3rd Gen). Older Echo Dot models (2nd to 5th Gen) have Matter but no Thread.</td></tr><tr role="row"><th scope="row" role="rowheader">Google Home / Nest</th><td role="cell" class="n" data-label="Zigbee">No</td><td role="cell" class="n" data-label="Z-Wave">No</td><td role="cell" class="y" data-label="Matter">Yes, on some models</td><td role="cell" class="y" data-label="Thread">Yes, on some models</td><td role="cell" class="dm-note" data-label="Note">Zigbee and Z-Wave need a separate hub. Matter: for example Nest Hub, Nest Mini, and Nest Audio. Thread: for example Nest Hub (2nd gen), Nest Hub Max, and Nest Wifi Pro.</td></tr><tr role="row"><th scope="row" role="rowheader">Apple Home</th><td role="cell" class="n" data-label="Zigbee">No</td><td role="cell" class="n" data-label="Z-Wave">No</td><td role="cell" class="y" data-label="Matter">Yes, on some models</td><td role="cell" class="y" data-label="Thread">Yes, on some models</td><td role="cell" class="dm-note" data-label="Note">Zigbee and Z-Wave are not built in. Hubitat or Home Assistant can share your Zigbee and Z-Wave devices with Apple Home. Matter and Thread: HomePod mini, HomePod (2nd generation), and most Apple TV 4K models. HomePod (1st generation) and Apple TV 4K (3rd generation, 64 GB Wi-Fi) have Matter but no Thread.</td></tr><tr role="row"><th scope="row" role="rowheader">Home Assistant</th><td role="cell" class="y" data-label="Zigbee">Yes</td><td role="cell" class="y" data-label="Z-Wave">Yes</td><td role="cell" class="y" data-label="Matter">Yes</td><td role="cell" class="b" data-label="Thread">Add-on or built in</td><td role="cell" class="dm-note" data-label="Note">Add a USB stick, like Connect ZBT-2 for Zigbee or ZWA-2 for Z-Wave. Yellow has Zigbee built in. Matter runs through the Matter Server app. Thread: Yellow has a radio built in; other setups can use Connect ZBT-2 (Zigbee or Thread, one at a time).</td></tr><tr role="row"><th scope="row" role="rowheader">Hubitat</th><td role="cell" class="y" data-label="Zigbee">Yes</td><td role="cell" class="y" data-label="Z-Wave">Yes</td><td role="cell" class="y" data-label="Matter">Yes</td><td role="cell" class="b" data-label="Thread">Thread edition only</td><td role="cell" class="dm-note" data-label="Note">Both built into the C-8 and C-8 Pro. The Thread edition has no Zigbee. C-8 Pro is a Matter controller. Only the C-8 Pro Thread Special Edition has Thread built in.</td></tr><tr role="row"><th scope="row" role="rowheader">SmartThings</th><td role="cell" class="y" data-label="Zigbee">Yes</td><td role="cell" class="y" data-label="Z-Wave">Yes</td><td role="cell" class="y" data-label="Matter">Yes</td><td role="cell" class="y" data-label="Thread">Yes, on some models</td><td role="cell" class="dm-note" data-label="Note">Both built into the SmartThings hub. Matter and Thread: Aeotec Smart Home Hub, Aeotec Smart Home Hub 2, and SmartThings Station. The older SmartThings 2015 hub has Matter over Wi-Fi but no Thread.</td></tr><tr role="row"><th scope="row" role="rowheader">Homey Pro</th><td role="cell" class="y" data-label="Zigbee">Yes</td><td role="cell" class="y" data-label="Z-Wave">Yes</td><td role="cell" class="y" data-label="Matter">Yes</td><td role="cell" class="y" data-label="Thread">Yes</td><td role="cell" class="dm-note" data-label="Note">Both built into Homey Pro. Homey Pro mini has no Z-Wave. Matter and Thread are built into Homey Pro and Homey Pro mini.</td></tr></tbody></table>
<p>On Alexa or Google Home and want to use Zigbee or Z-Wave devices? Only the Echo models named above have a Zigbee hub. Anything else needs a separate hub.</p>
<div id="products-i-have-used"></div>
<section class="dm-job" id="lighting-control"><h2>Smart switch or dimmer</h2><p class="dm-use">Recipes that light a room, scenes, and double-tap controls.</p><div class="dm-pair dm-trio"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B000U39QL6/ref=nosim?tag=madsk0f-20">Leviton DG15S Zigbee switch</a></p><p>On/off switch. The paddle stays a normal wall control.</p><p class="dm-alt">Dimmer: <a href="https://www.amazon.com/dp/B08428GDS8/ref=nosim?tag=madsk0f-20">Enbrighten Zigbee In-Wall Smart Dimmer</a></p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0FX36Z8VN/ref=nosim?tag=madsk0f-20">UltraPro Z-Wave Long Range Dimmer</a></p><p>Dims and stays a normal wall control.</p><p class="dm-alt">On/off only: <a href="https://www.amazon.com/dp/B0FX3CTLW2/ref=nosim?tag=madsk0f-20">UltraPro Z-Wave Long Range On/Off Switch</a></p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Matter</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0DKHCF53T/ref=nosim?tag=madsk0f-20">Tapo Smart Switch S515</a></p><p>A wall switch that turns a light on and off, where one switch or several switches control the same light.</p><p>Uses Matter over Wi-Fi, not Thread. It works directly with Apple Home, Google Home, and Alexa, and needs good Wi-Fi.</p><div class="dm-badges">{% include works-with.html p="matter apple google alexa hubitat smartthings homeassistant" %}</div><div class="dm-second"><p class="dm-pick">Dimmer: <a href="https://www.amazon.com/dp/B000U3I4VE/ref=nosim?tag=madsk0f-20">Leviton Decora Smart Dimmer Switch D36HD</a></p><p>A wall dimmer that lets you set how bright the light is. It needs a neutral wire in the switch box.</p><p>Comes ready for Matter over Wi-Fi and works directly with Apple Home, Google Home, and Alexa. It needs good Wi-Fi.</p><div class="dm-badges">{% include works-with.html p="matter apple google alexa hubitat smartthings homeassistant" %}</div></div></div></div><p>A dimmer is a wall switch that sets how bright the light is, not just on or off. It replaces your normal switch and wires into the wall, so turn off the breaker first. Hire an electrician if you are not sure.</p><p>The Enbrighten Zigbee dimmer needs a neutral wire in the switch box. Its listing says it works with dimmable LED, CFL, incandescent, and halogen bulbs, and that it also repeats the Zigbee signal. It needs a Zigbee hub, or an Echo model with Zigbee built in (see the hub table above). The Z-Wave dimmer needs a Z-Wave hub. Alexa and Google Home hubs do not speak Z-Wave.</p><p class="dm-alt">No rewiring? See the <a href="#bulb">smart light bulb</a>.</p></section>
<section class="dm-job" id="bulb"><h2>Smart light bulb</h2><p class="dm-use">Lamps and fixtures where you do not want to touch wiring. Good for gradual wake-up lights and simple dimming.</p><p>A smart bulb screws into an ordinary lamp or fixture and has the radio inside. Leave the wall switch on, because a bulb with no power cannot hear your hub.</p><div class="dm-pair dm-trio"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0DHFSDV46/ref=nosim?tag=madsk0f-20">THIRDREALITY Zigbee Smart Color Bulb ZL1 (4-pack)</a></p><p>Color and tunable white from 2700K (warm) to 6500K (cool). The listing says brightness runs from 1% to 100%, and that the bulb repeats the Zigbee signal. Needs a Zigbee hub.</p><p class="dm-alt">White only: <a href="https://www.amazon.com/dp/B072M5RT6L/ref=nosim?tag=madsk0f-20">Sengled Zigbee Smart Bulbs, soft white, dimmable (4-pack)</a>. The listing says 60W equivalent, dims from 1% to 100%, and needs a Zigbee hub.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p>No Z-Wave bulb listed. Use the <a href="#lighting-control">Z-Wave dimmer switch</a> instead. Alexa and Google Home hubs do not speak Z-Wave.</p></div><div class="dm-opt" data-for=""><p class="dm-tag">Matter</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0BVQX6875/ref=nosim?tag=madsk0f-20">OREiN Matter Smart Light Bulb, A19 color (4-pack)</a></p><p>A screw-in light bulb that can show colors or change from warm white to cool white.</p><p>Uses Matter over Wi-Fi, not Thread. It works directly with Apple Home, Google Home, and Alexa, and needs good Wi-Fi.</p><div class="dm-badges">{% include works-with.html p="matter apple google alexa hubitat smartthings homeassistant" %}</div></div></div><p class="dm-alt">Both Zigbee bulbs list Echo models with a Zigbee hub built in (see the hub table above), SmartThings, and Hubitat as compatible. Google Home and Apple Home need a separate hub.</p></section>
<section class="dm-job" id="plug"><h2>Smart plug</h2><p class="dm-use">Lamps, fans, and small appliances.</p><div class="dm-pair dm-trio"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0BPY2KRHH/ref=nosim?tag=madsk0f-20">THIRDREALITY Zigbee Smart Plug</a></p><p>Switches the load and reports power too.</p><p class="dm-alt">In-wall: see the <a href="#wall-outlet">smart wall outlet</a>.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant hue" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0CQX4JFV2/ref=nosim?tag=madsk0f-20">Minoston 800 Series Z-Wave plug</a></p><p>Simple indoor on/off plug.</p><p class="dm-alt">Outdoors: see the <a href="#outdoor-plug">outdoor plug</a>.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Matter</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0C36WXGP1/ref=nosim?tag=madsk0f-20">Linkind Matter Smart Plug</a></p><p>A plug that turns a lamp or another small plug-in device on and off from your phone or by voice.</p><p>Uses Matter over Wi-Fi, not Thread. It works directly with Apple Home, Google Home, and Alexa, and needs good Wi-Fi.</p><div class="dm-badges">{% include works-with.html p="matter apple google alexa hubitat smartthings homeassistant" %}</div></div></div></section>
<section class="dm-job" id="wall-outlet"><h2>Smart wall outlet</h2><p class="dm-use">Lamps, holiday lights, and appliances you want to keep looking tidy.</p><p>It replaces a normal wall outlet, so it looks built in and nothing sticks out. It wires into the wall. Turn off the breaker first. Hire an electrician if you are not sure.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0B4WBD4QP/ref=nosim?tag=madsk0f-20">Jinvoo Zigbee Smart Wall Outlet</a></p><p>Needs a Zigbee hub. 15 A. ETL certified.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0CNDCMN5T/ref=nosim?tag=madsk0f-20">Enbrighten Z-Wave Duplex Outlet</a></p><p>Made by Jasco. Tamper resistant. Only one of the two outlets is Z-Wave controlled. The other stays always on. Needs a Z-Wave hub.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div></div><p class="dm-alt">Alexa and Google Home hubs do not speak Z-Wave. A hub like Hubitat or SmartThings can share the outlet with those apps.</p></section>
<section class="dm-job" id="outdoor-plug"><h2>Outdoor plug</h2><p class="dm-use">Holiday lights, patio lights, and other plug-in outdoor lighting.</p><div class="dm-pair dm-trio"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p>No Zigbee outdoor plug listed.</p></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0BHF6MPNK/ref=nosim?tag=madsk0f-20">Zooz ZEN05 Outdoor Smart Plug</a></p><p class="dm-alt">Also at <a href="https://www.thesmartesthouse.com/products/zooz-700-series-z-wave-plus-outdoor-smart-plug-zen05?sca_ref=12757918.GPRWSTNoUrpgR">The Smartest House</a>.</p><p>On/off only, no dimming. IP65 weatherproof housing. Needs a Z-Wave hub.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Matter</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B07X52W1J8/ref=nosim?tag=madsk0f-20">Minoston MP22M Matter Outdoor Smart Plug</a></p><p>An outdoor plug with an IP65 weather-resistant housing, rated for 15 A.</p><p>Uses Matter over Wi-Fi, not Thread. It works directly with Apple Home, Google Home, and Alexa, and needs good Wi-Fi.</p><div class="dm-badges">{% include works-with.html p="matter apple google alexa hubitat smartthings homeassistant" %}</div></div></div></section>
<section class="dm-job" id="power-monitoring"><h2>Power-monitoring plug</h2><p class="dm-use">Know when a TV, white noise machine, or charger is on.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0BPY2KRHH/ref=nosim?tag=madsk0f-20">THIRDREALITY Zigbee Smart Plug with power monitoring</a></p><p>Real-time power readings at a low price.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant hue" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0GXW9HZRK/ref=nosim?tag=madsk0f-20">Ezlo 800 Series Z-Wave smart plug</a></p><p>Sees the draw of a TV or toothbrush charger in my house.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div></div><p class="dm-alt">Which plug fits which appliance: <a href="/articles/best-power-monitoring-plugs-appliance-alerts.html">best power-monitoring plugs</a>.</p></section>
<section class="dm-job" id="heavy-duty-plug"><h2>Heavy-duty power plug</h2><p class="dm-use">Washers, fridges, sump pumps, and other big appliances.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p>No Zigbee heavy-duty plug that I know of. Try the regular Zigbee power plug (THIRDREALITY). Check that it handles your appliance's load.</p></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.thesmartesthouse.com/products/zooz-z-wave-plus-power-switch-for-heavy-duty-appliances-zen15?sca_ref=12757918.GPRWSTNoUrpgR">Zooz ZEN15 Power Switch</a></p><p>Rated for one device up to 15 A (1800 W). Reports power. Zooz says not to use it for heaters. Sold by Zooz, not on Amazon.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div></div></section>
<section class="dm-job" id="motion"><h2>Motion sensor</h2><p class="dm-use">Lights on when someone walks in.</p><div class="dm-pair dm-trio"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B095TZTGNB/ref=nosim?tag=madsk0f-20">Aeotec SmartThings Motion Sensor</a></p><p>My favorite for fast reactions.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0DCL43CS2/ref=nosim?tag=madsk0f-20">Zooz ZSE70 Outdoor/Indoor Motion Sensor</a></p><p class="dm-alt">Also at <a href="https://www.thesmartesthouse.com/products/zooz-800-series-z-wave-long-range-outdoor-motion-sensor-zse70-800lr-motion-temp-lux?sca_ref=12757918.GPRWSTNoUrpgR">The Smartest House</a>.</p><p>Long Range radio reaches a garage or driveway.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Matter over Thread</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0FG2MD3YP/ref=nosim?tag=madsk0f-20">Aqara Presence Sensor FP300</a></p><p>A sensor that notices motion and can tell when someone is still in the room.</p><p>Pick Thread mode when you pair it to use it with Matter. Aqara says Thread mode needs a Thread-enabled Matter controller. The same sensor is also my <a href="#bathroom-multisensor">bathroom multisensor</a> pick, where I use it with Zigbee.</p><div class="dm-badges">{% include works-with.html p="matter apple google alexa hubitat smartthings homeassistant" tips="thread" %}</div></div></div></section>
<section class="dm-job" id="presence"><h2>Presence sensor</h2><p class="dm-use">Keep lights on while someone sits still.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0GYJ3LQ5W/ref=nosim?tag=madsk0f-20">Besisglas Zigbee Human Presence Sensor</a></p><p>Sees a person who is still, like at a desk.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p>No Z-Wave presence sensors yet. Use the Zigbee pick, or a Z-Wave motion sensor.</p></div></div><p class="dm-alt">Who is home: use your platform's phone presence or your network gear. I use a Ubiquiti network with Hubitat. No extra device needed.</p></section>
<section class="dm-job" id="contact"><h2>Door and window sensor</h2><p class="dm-use">Open door alerts, window and thermostat recipes.</p><div class="dm-pair dm-trio"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0GKFB3XCL/ref=nosim?tag=madsk0f-20">SONOFF SenseGuard Gen2 Zigbee contact sensor</a></p><p>The door itself is the trigger. Easy for guests.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B09JKKLRLW/ref=nosim?tag=madsk0f-20">Zooz ZSE41 800LR Open/Close XS Sensor</a></p><p class="dm-alt">Also at <a href="https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-open-close-sensor-zse41?sca_ref=12757918.GPRWSTNoUrpgR">The Smartest House</a>.</p><p>Small, with a Long Range radio.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Matter over Thread</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0BZSY26WP/ref=nosim?tag=madsk0f-20">Eve Door &amp; Window</a></p><p>A small sensor that tells you when a door or window opens or closes.</p><p>Needs a hub that supports both Thread and Matter. The Thread part is called a Thread border router, and some Echo, HomePod, Nest, and Apple TV models have one. Check that your model is on Eve's hub list.</p><div class="dm-badges">{% include works-with.html p="matter apple google alexa hubitat smartthings homeassistant" tips="thread" %}</div></div></div></section>
<section class="dm-job" id="button"><h2>Smart button</h2><p class="dm-use">Bedtime, quiet mode, pet feeding, and scene buttons.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0CL9JTMWF/ref=nosim?tag=madsk0f-20">SONOFF SNZB-01P Zigbee Wireless Button</a></p><p>Single, double, and long press. Runs on a coin cell.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B08TMWLY74/ref=nosim?tag=madsk0f-20">Zooz ZEN34 800LR Z-Wave Remote Switch</a></p><p class="dm-alt">Also at <a href="https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-remote-switch-zen34-battery-powered?sca_ref=12757918.GPRWSTNoUrpgR">The Smartest House</a>.</p><p>Two paddles with multi-tap. Mounts on a wall or a switch box.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div></div></section>
<section class="dm-job" id="leak"><h2>Leak sensor</h2><p class="dm-use">Water where it should not be.</p><div class="dm-pair dm-trio"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0GK19F6Z2/ref=nosim?tag=madsk0f-20">THIRDREALITY WL2 Zigbee water leak sensor</a></p><p>Test the alert and make the source obvious.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0FSKFCKTB/ref=nosim?tag=madsk0f-20">NEO Z-Wave Plus 700 water leak sensor</a></p><p>Test the alert and make the source obvious.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Matter</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0H3QG45XL/ref=nosim?tag=madsk0f-20">Shelly Flood S Gen4</a></p><p>A small battery-powered sensor that beeps when it detects water, like under a sink or washing machine.</p><p>Uses Matter over Wi-Fi out of the box, so it needs good Wi-Fi. You can also switch it to Zigbee to use it with a Zigbee hub.</p><div class="dm-badges">{% include works-with.html p="matter apple google alexa hubitat smartthings homeassistant" %}</div></div></div></section>
<section class="dm-job" id="climate"><h2>Thermostat</h2><p class="dm-use">Heating and cooling recipes.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick">Wi-Fi: <a href="https://www.amazon.com/dp/B09XXTQPXC/ref=nosim?tag=madsk0f-20">ecobee Smart Thermostat Enhanced</a></p><p>No Zigbee pick. The ecobee works over Wi-Fi.</p><div class="dm-badges">{% include works-with.html p="apple google alexa smartthings" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0BHTQF8NL/ref=nosim?tag=madsk0f-20">Honeywell Home T6 Pro Z-Wave thermostat</a></p><p>Someone can still change the temperature at the wall.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div></div></section>
<section class="dm-job" id="temperature-humidity"><h2>Temperature and humidity sensor</h2><p class="dm-use">Room comfort, fans, and window recipes.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0D2NVJTS3/ref=nosim?tag=madsk0f-20">THIRDREALITY Zigbee Temperature and Humidity Sensor Lite</a></p><p>Keep it away from vents, drafts, and sun.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0B3G9Z4LJ/ref=nosim?tag=madsk0f-20">Zooz ZSE44 800LR Temperature/Humidity XS Sensor</a></p><p class="dm-alt">Also at <a href="https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-temperature-humidity-sensor-zse44?sca_ref=12757918.GPRWSTNoUrpgR">The Smartest House</a>.</p><p class="dm-alt">Shower fans: see <a href="/articles/best-humidity-sensors-shower-fan.html">best humidity sensors for shower fans</a>.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div></div></section>
<section class="dm-job" id="bathroom-multisensor"><h2>Bathroom multisensor</h2><p class="dm-use">Motion plus humidity, temperature, and light in one device.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0FG2MD3YP/ref=nosim?tag=madsk0f-20">Aqara Presence Sensor FP300</a></p><p>It runs on Zigbee or Thread. Pick Zigbee mode when you pair it.</p><p>It can also run over Thread with Matter. In Thread mode, Aqara says it works with Apple Home, Google Home, and Alexa through a Thread-enabled Matter controller, so you don't need a separate Zigbee hub.</p><div class="dm-badges">{% include works-with.html p="matter apple google alexa hubitat smartthings homeassistant" tips="zigbee-thread" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0D47WR1S2/ref=nosim?tag=madsk0f-20">Aeotec TriSensor 8</a></p><p>Use it where the extra readings help, not where the fastest motion matters.</p><p class="dm-alt">Also good: <a href="https://www.amazon.com/dp/B09GDL6BGY/ref=nosim?tag=madsk0f-20">Zooz ZSE11 800LR Q Sensor</a> (also at <a href="https://www.thesmartesthouse.com/products/zooz-z-wave-plus-q-sensor-zse11-motion-temp-humidity-light?sca_ref=12757918.GPRWSTNoUrpgR">The Smartest House</a>)</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div></div></section>
<section class="dm-job" id="garage-door"><h2>Garage door tilt sensor</h2><p class="dm-use">Know whether the garage door is open.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0CZP2CJXF/ref=nosim?tag=madsk0f-20">THIRDREALITY Zigbee Smart Garage Door Tilt Sensor</a></p><p>Use it for status and alerts before automatic closing.</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B01MRZB0NT/ref=nosim?tag=madsk0f-20">Ecolink Z-Wave Plus Garage Door Tilt Sensor</a></p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div></div></section>
<section class="dm-job" id="vibration-sensing"><h2>Vibration sensor</h2><p class="dm-use">Dryer, washer, and garage motor alerts.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Zigbee</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0C9DP249C/ref=nosim?tag=madsk0f-20">THIRDREALITY Zigbee Smart Vibration Sensor</a></p><p>Mount on a cool, fixed panel. Tune sensitivity to ignore bumps.</p><p class="dm-alt">Also a door sensor: <a href="https://www.amazon.com/dp/B095TPSQ3S/ref=nosim?tag=madsk0f-20">Aeotec SmartThings Multipurpose Sensor</a> (Zigbee)</p><div class="dm-badges">{% include works-with.html p="alexa hubitat smartthings homeassistant" tips="zigbee" %}</div></div><div class="dm-opt" data-for=""><p class="dm-tag">Z-Wave</p><p class="dm-pick"><a href="https://www.thesmartesthouse.com/products/zooz-z-wave-plus-700-series-xs-tilt-shock-sensor-zse43?sca_ref=12757918.GPRWSTNoUrpgR">Zooz ZSE43 Tilt &amp; Shock XS Sensor</a></p><p>Sold by Zooz, not on Amazon.</p><div class="dm-badges">{% include works-with.html p="hubitat smartthings homeassistant" tips="zwave" %}</div></div></div></section>
<section class="dm-job" id="video-doorbell"><h2>Video doorbell</h2><p class="dm-use">See who is at the door, talk to them, and get an alert when someone rings.</p><div class="dm-pair"><div class="dm-opt" data-for=""><p class="dm-tag">Wi-Fi, HomeKit</p><p class="dm-pick"><a href="https://www.amazon.com/dp/B0F6CJ93GS/ref=nosim?tag=madsk0f-20">Aqara Doorbell Camera G410 with Chime</a></p><p>A video doorbell that comes with an indoor chime. It shows who is at the door in 2K video and lets you talk to them from your phone. I use it with Apple Home.</p><p>Aqara lists full HomeKit Secure Video support. The chime also works as a hub for Aqara Zigbee devices and as a Matter controller, so it can run other devices. Aqara's pages don't say the doorbell itself pairs as a Matter or Zigbee device. For Google Home and Alexa, Aqara says you can stream a live view to their smart displays.</p><div class="dm-badges">{% include works-with.html p="apple homeassistant" %}<p class="dm-bnote">Google Home and Alexa: live view on smart displays.</p><p class="dm-bnote">Also a hub: it runs Aqara Zigbee devices and works as a Matter controller.</p></div></div></div></section>

<section class="dm-job" id="matter"><h2>Matter</h2><p>I still run most of my house on Zigbee and Z-Wave, but these Matter picks are ones I use, and they work directly with Apple Home, Google Home, and Alexa.</p><p>The Tapo switch, Leviton dimmer, OREiN bulb, Linkind plug, Minoston outdoor plug, and Shelly leak sensor use Matter over Wi-Fi, so they need a good Wi-Fi signal. The Aqara FP300 and Eve Door &amp; Window sensor use Matter over Thread. The Aqara G410 doorbell also works with Apple Home.</p><p>The <a href="/articles/matter-thread-compatibility-tracker.html">Matter and Thread compatibility tracker</a> shows which hubs are Matter controllers and Thread border routers.</p></section>
<section class="dm-job"><h2>Wi-Fi and HomeKit</h2><p>Wi-Fi devices skip the hub but depend on the cloud and your router. Apple Home needs Home Assistant or Hubitat as a bridge for Zigbee and Z-Wave devices.</p></section>
</div>
<style>
.dm-legend{display:table;border-collapse:collapse;width:100%;font-size:.85rem;line-height:1.4;margin:.5rem 0 1rem;color:var(--color-text)}
.dm-legend caption{text-align:left;font-weight:600;padding-bottom:.25rem}
.dm-legend th,.dm-legend td{border:1px solid var(--color-border);padding:.3rem .4rem;text-align:left;vertical-align:top;overflow-wrap:break-word}
.dm-legend .y{color:#1d6b33;font-weight:600}.dm-legend .n{color:#8a3b12}.dm-legend .b{color:#7a5a00;font-weight:600}
.dm-legend tbody th{background:transparent}
@media (prefers-color-scheme:dark){.dm-legend .y{color:#7fd39a}.dm-legend .n{color:#f0a878}.dm-legend .b{color:#e6c46a}}
.dm-job{padding:.75rem 0}.dm-job h2{margin:.25rem 0}.dm-use{color:var(--color-text-secondary);margin:0 0 .5rem}
.dm-pair{display:grid;grid-template-columns:1fr 1fr;gap:.75rem}
.dm-opt{border:1px solid var(--color-border);background:var(--color-bg-elevated);color:var(--color-text);border-radius:8px;padding:.5rem .75rem;overflow-wrap:anywhere}
.dm-opt p{margin:.2rem 0}.dm-tag{font-size:.8rem;font-weight:600;text-transform:uppercase;color:var(--color-text-secondary)}
.dm-pick{font-weight:600}.dm-alt{font-size:.9rem;color:var(--color-text-secondary)}
.dm-gap{font-weight:700;color:var(--color-text);background:var(--color-caution-bg);padding:.25rem .5rem;border-radius:4px;display:inline-block}
@media (max-width:600px){.dm-pair{grid-template-columns:1fr}}
@media (max-width:900px){
.dm-legend{display:block}
.dm-legend caption{display:block}
.dm-legend thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.dm-legend tbody{display:block}
.dm-legend tbody tr{display:block;border:1px solid var(--color-border);border-radius:8px;background:var(--color-bg-elevated);padding:.4rem .7rem;margin:0 0 .65rem}
.dm-legend th,.dm-legend td{border:0;padding:.2rem 0;display:block;width:auto}
.dm-legend tbody th{font-size:.95rem;border-bottom:1px solid var(--color-border);margin-bottom:.2rem;padding-bottom:.3rem}
.dm-legend td{display:grid;grid-template-columns:minmax(0,5.5rem) minmax(0,1fr);gap:.5rem}
.dm-legend td::before{content:attr(data-label);font-weight:600;color:var(--color-text)}
}
@media (min-width:901px){.dm-legend .dm-note{width:38%}.dm-legend .dm-nowrap{white-space:nowrap}}
.dm-pair>.dm-opt{min-width:0}
.dm-trio>.dm-opt:last-child{grid-column:1/-1}
@media (min-width:900px){.dm-trio{grid-template-columns:repeat(3,minmax(0,1fr))}.dm-trio>.dm-opt:last-child{grid-column:auto}}
@media (max-width:600px){.dm-trio>.dm-opt:last-child{grid-column:auto}}
.dm-second{margin-top:.6rem;padding-top:.6rem;border-top:1px solid var(--color-border)}
.dm-second p{margin:.2rem 0}
.dm-badges{margin:.45rem 0 .1rem;font-size:.82rem}
.dm-badges p{margin:.2rem 0;display:flex;flex-wrap:wrap;gap:.3rem .55rem;align-items:center}
.dm-blabel{font-weight:600;color:var(--color-text);margin-right:.1rem}
.dm-logo{display:inline-flex;align-items:center;gap:.2rem;color:var(--color-text);line-height:1.2;max-width:100%;background:none}
.dm-logo svg{width:20px;height:20px;max-width:100%;flex:0 0 auto;display:block}
.dm-logo img,.dm-filter-btns button img{width:20px;height:20px;max-width:100%;flex:0 0 auto;display:block;object-fit:contain;margin:0;padding:0;border:0;box-shadow:none;background:none}
.dm-bnote{color:var(--color-text-secondary);font-size:.8rem}
.dm-badge-legend,.dm-table-intro{font-size:.9rem;color:var(--color-text)}
.dm-filter{border:1px solid var(--color-border);border-radius:8px;padding:.6rem .75rem;margin:.5rem 0 .75rem;background:var(--color-bg-elevated);color:var(--color-text);max-width:100%}
.dm-filter[hidden]{display:none}
.dm-filter-label{font-weight:600;margin:0 0 .4rem;color:var(--color-text-heading)}
.dm-filter-btns{display:flex;flex-wrap:wrap;gap:.4rem}
.dm-filter-btns button{font:inherit;font-size:.9rem;padding:.3rem .7rem;border:1px solid var(--color-text-secondary);border-radius:999px;background:var(--color-bg);color:var(--color-text);cursor:pointer;max-width:100%}
.dm-filter-btns button{display:inline-flex;align-items:center;gap:.35rem;line-height:1.4}
.dm-filter-btns button svg{width:18px;height:18px;max-width:100%;flex:0 0 auto}
.dm-filter-btns button:hover{background:var(--color-btn-secondary-hover-bg)}
.dm-filter-btns button[aria-pressed="true"]{background:var(--color-btn-primary-bg);border-color:var(--color-btn-primary-bg);color:var(--color-btn-primary-text)}
.dm-filter-btns button[aria-pressed="true"]:hover{background:var(--color-btn-primary-hover-bg)}
.dm-filter-btns button:focus-visible{outline:2px solid var(--color-link);outline-offset:2px}
.dm-filter-status{font-size:.85rem;color:var(--color-text-secondary);margin:.4rem 0 0}
.dm-filter-status:empty{display:none}
.dm-opt[hidden],.dm-job[hidden]{display:none}
</style>
<script>
(function(){
  var box = document.getElementById('dm-filter');
  if (!box) return;
  box.hidden = false;
  var btns = box.querySelectorAll('button[data-filter]');
  var status = document.getElementById('dm-filter-status');
  var notes = { all: ''{% include works-with.html filter_messages=true %} };

  document.querySelectorAll('.dm-opt').forEach(function(o){
    var platforms = [];
    o.querySelectorAll('[data-platform]').forEach(function(logo){
      var p = logo.getAttribute('data-platform');
      if (platforms.indexOf(p) === -1) platforms.push(p);
    });
    o.setAttribute('data-for', platforms.join(' '));
  });
  function apply(f){
    btns.forEach(function(b){ b.setAttribute('aria-pressed', b.getAttribute('data-filter') === f ? 'true' : 'false'); });
    document.querySelectorAll('.dm-opt[data-for]').forEach(function(o){
      var list = (o.getAttribute('data-for') || '').split(' ');
      o.hidden = !(f === 'all' || list.indexOf(f) !== -1);
    });
    document.querySelectorAll('.dm-job').forEach(function(job){
      var opts = job.querySelectorAll('.dm-opt[data-for]');
      if (!opts.length) return;
      var any = false;
      opts.forEach(function(o){ if (!o.hidden) any = true; });
      job.hidden = !any;
    });
    status.textContent = notes[f] || '';
  }
  btns.forEach(function(b){ b.addEventListener('click', function(){ apply(b.getAttribute('data-filter')); }); });
})();
</script>


## Start with the automation

Write these six lines before buying:

1. **Trigger:** What changes?
2. **Conditions:** What must also be true?
3. **Action:** What should happen?
4. **Wait or timeout:** How long should the rule wait?
5. **Stop condition:** What ends or reverses it?
6. **Manual override:** What works when the hub does not?

That list turns "I need a smart sensor" into a testable requirement such as "I need a sensor that reports motion quickly, reports unavailable separately, and works with my hub."

## Choose the control before the sensor

### Fixed lighting

Prefer a wall switch or dimmer when the light serves a shared room. The familiar paddle remains useful to kids and guests. Check neutral-wire requirements, box depth, load type, minimum load, multi-way wiring, and local electrical requirements before buying.

Use a smart bulb when color or per-bulb control matters and the fixture can remain powered. It is usually a poor fit where someone will keep turning off the ordinary wall switch.

### Plug-in loads

A smart plug is not a general-purpose way to automate every appliance. A [smart wall outlet](#wall-outlet) is another option when you want the control built in, with nothing sticking out. Check the appliance instructions and the device's supported load type. Do not use a general-purpose plug or outlet to control portable heaters, cooking appliances, medical equipment, safety systems, or anything that should not restart when power returns.

### Climate {#climate-control}

Keep manual temperature control and safe limits at the thermostat or purpose-built controller. Verify wiring, equipment compatibility, installer requirements, and what happens when a remote sensor or hub is unavailable.

### Locks, doors, and safety equipment

Use equipment approved for the exact job. Hobby motion, location, and contact sensors do not replace alarm listings, entrapment protection, appliance interlocks, or a person's safety check.

## Choose the sensor for the human behavior

| Job | Sensor type to consider | Main limitation |
|---|---|---|
| Detect someone entering | PIR motion | Can miss someone who remains still. |
| Detect someone staying in a room | mmWave presence | Placement and sensitivity require careful tuning. |
| Know whether a door or window moved | Contact sensor | Misalignment or stale data can look like a normal state. |
| Detect water at one point | Leak sensor | Water can flow around the contacts. |
| Measure room conditions | Temperature or humidity sensor | Placement may represent a draft, vent, or wall rather than the occupied area. |
| Know garage-door position | Tilt or purpose-built position sensor | Position does not prove that the doorway is clear. |

Read [PIR vs mmWave presence](/articles/pir-vs-mmwave-presence.html) before choosing occupancy sensors for bathrooms or home offices.

## Verify compatibility

Check the exact model, hardware revision, region, and firmware against the platform's current documentation. "Works with Zigbee," "supports Matter," or "compatible with Alexa" does not prove that your hub exposes every capability the recipe needs.

Before buying several:

- Pair one device.
- Confirm every required state and command.
- Confirm unavailable and low-battery behavior.
- Measure response time in the intended location.
- Restart the hub and device.
- Disconnect the internet if local behavior matters.
- Remove and re-pair it while you still remember the process.

## Check physical installation

- Measure wall boxes, fixture bases, clearances, cable access, and sensor mounting surfaces.
- Check power, neutral, grounding, load, weather, temperature, and humidity requirements.
- Follow local electrical and building requirements.
- Use a qualified professional where the product or installation calls for one.
- Confirm batteries are available and replaceable.
- Keep labels, model numbers, manuals, and reset instructions.

## Plan failure behavior

The device is not ready until these states have an answer:

| State | Safe response |
|---|---|
| Sensor unavailable | Stop trusting its last state and create a maintenance alert. |
| Battery low | Notify before the device becomes silent. |
| Hub restarting | Keep physical controls available. |
| Internet unavailable | Preserve any behavior that was promised as local. |
| Command sent but final state unknown | Report "not confirmed," not success. |
| Conflicting sensors | Prefer the conservative state and ask for inspection. |

## Avoid these buying shortcuts

- Generic "best brand" lists without a specific job.
- Hardcoded budgets that encourage buying a bundle before testing one room.
- Assuming a protocol logo guarantees feature support.
- Treating cloud voice control as the only physical control.
- Choosing a product because it exposes more data than the automation needs.
- Buying safety-related control equipment without checking approvals and instructions.

## A good first purchase

Choose one fast motion sensor and one wall-controlled light for a low-risk room. Build [lights on motion](/automation/lighting/lights-on-motion.html), keep the switch working, and observe it for a week. That small test teaches more than a whole-home shopping list.

## Next steps

- [Follow the starter house setup plan](/getting-started/starter-house-setup.html)
- [Choose a platform](/getting-started/choose-the-right-platform.html)
- [Read the philosophy](/getting-started/philosophy.html)
- [Build the first lighting recipe](/automation/lighting/lights-on-motion.html)

{% include page-navigation.html
  left_url="/getting-started/"
  left_label="Back to getting started"
  right_url="/automation/"
  right_label="Browse automations"
%}
