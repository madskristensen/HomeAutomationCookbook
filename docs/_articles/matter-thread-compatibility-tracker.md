---
layout: guide
title: Matter and Thread compatibility tracker
description: Which Echo, Nest, Apple, SmartThings, Home Assistant, Homey, Hubitat, and Aqara hubs are Matter controllers or Thread border routers.
date: 2026-12-07
last_modified_at: 2027-01-02
image: /assets/img/social/guides/matter-thread-compatibility-tracker.png
---

# Matter and Thread compatibility tracker

{% include content-hero.html src="/assets/img/social/guides/matter-thread-compatibility-tracker.svg" alt="A reference table with check marks, for a tracker of which hubs are Matter controllers and Thread border routers" %}

This tracker shows which popular hubs, speakers, and displays are Matter controllers, which have a Thread border router built in, and which have Zigbee or Z-Wave built in. The small numbers next to each device name link to the manufacturer's own support or spec page in the sources list below, so you can check every row yourself. If a manufacturer does not say, the cell says "Not confirmed" instead of a guess.

<p class="mt-checked"><strong>Last checked: January 2, 2027.</strong> Manufacturers add models and change features, so check the linked source before you buy.</p>

## The short answer

- **Matter over Wi-Fi** needs a Matter controller. Many speakers and displays already are one.
- **Matter over Thread** also needs a Thread border router. Not every Matter controller has one.
- **Zigbee and Z-Wave** are separate radios. Some hubs have them built in, and some need a USB stick or a separate hub.

## What a Matter controller is

Matter is a shared standard that lets smart home devices from different brands work with the big platforms. A Matter controller is the hub, speaker, or display that sets up your Matter devices and controls them. Your phone app talks to the controller, and the controller talks to the devices.

Each platform uses its own name for it. Amazon calls the Echo the "Matter administrator." Google calls its hubs "hubs for Google Home." Apple calls them "home hubs." In this table they all mean the same job.

## What a Thread border router is

Thread is a low-power wireless network made for smart home devices, especially battery ones. Thread devices talk to each other, but they cannot reach your Wi-Fi network or the internet on their own.

A Thread border router connects the Thread network to your home network. Once it is there, your controller and your phone can reach Thread devices.

## Why you need one

Look at the box or listing of the Matter device you want to add.

- If it says **Matter over Wi-Fi**, you need a Matter controller.
- If it says **Matter over Thread**, you need a Matter controller and a Thread border router.

Many hubs and speakers are both. Some are only a controller. That is the difference this table tracks.

## How multi-admin works

Matter lets one device belong to more than one platform at the same time. This is called multi-admin. For example, a Matter plug can be in Google Home and in Apple Home, and both can control it.

To share a device, open it in the app where it is already set up and look for an option to share or pair it with another service. That app gives you a new setup code. Enter that code in the other app. The Connectivity Standards Alliance, the group behind Matter, describes multi-admin as a way to share devices across multiple platforms and choose which apps can access each device ([CSA Matter FAQ](https://csa-iot.org/all-solutions/matter/matter-faq/)).

## The tracker

Each cell uses one of these values:

- **Yes**: the manufacturer says the device has it.
- **No**: the manufacturer says it does not, or lists the radios it has and this one is not among them.
- **Not confirmed**: we could not find an official statement either way.
- **Add-on**: it works if you add extra hardware, named in the cell.

<div class="mt-wrap" markdown="0">
<table class="mt-table">
<caption>Matter controller, Thread border router, Zigbee, and Z-Wave support by device</caption>
<thead>
<tr><th scope="col">Device</th><th scope="col">Matter controller</th><th scope="col">Thread border router</th><th scope="col">Zigbee built in</th><th scope="col">Z-Wave built in</th></tr>
</thead>
<tbody>
<tr class="mt-group"><th scope="rowgroup" colspan="5">Amazon (Alexa)</th></tr>
<tr><th scope="row">Echo (4th Gen) <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes (Thread 1.1)</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Echo Plus (2nd Gen) <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Echo Hub <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Echo Dot (2026 release) and Echo Dot Max (2025 release) <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Older Echo Dot models (2nd Gen to 5th Gen), Echo Dot with Clock, Echo Pop, Echo Flex, Echo Input <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="n">No</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Echo Show 21, Echo Show 16 (2026 release), Echo Show 15 (2nd Gen), Echo Show 11 (2025 release), Echo Show 10 (3rd Gen) <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes (Echo Show 16 uses Thread 1.4)</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Echo Show 15 (1st Gen) <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="n">No</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Echo Show 8 (3rd Gen, 2025 release) <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Echo Show 8 (1st Gen and 2nd Gen) <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="n">No</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Echo Show 5 (all generations), Echo Spot (2024 release) <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="n">No</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Echo Studio (1st Gen and newer, 2025 release), Echo Studio with Home Camera (2026 release), Echo Time <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">eero routers on Amazon's Thread list (eero 6, 6+, 7, Beacon, Max 7, Outdoor 7, PoE 6, PoE gateway, Pro, Pro 6, Pro 6E, Pro 7) <sup class="mt-src"><a href="#src-1">1</a><span class="mt-sep">, </span><a href="#src-2">2</a><span class="mt-sep">, </span><a href="#src-3">3</a></sup></th><td data-label="Matter controller" class="y">Yes (listed as Matter-enabled)</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr class="mt-group"><th scope="rowgroup" colspan="5">Google (Google Home)</th></tr>
<tr><th scope="row">Google Home Speaker (2026) <sup class="mt-src"><a href="#src-4">4</a><span class="mt-sep">, </span><a href="#src-5">5</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes (Thread 1.3)</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Nest Hub (2nd gen), Nest Hub Max <sup class="mt-src"><a href="#src-4">4</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Nest Wifi Pro (Wi-Fi 6E), Google TV Streamer (4K) <sup class="mt-src"><a href="#src-4">4</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Nest Hub (1st gen), Nest Audio, Nest Mini, Google Home Mini, Google Home <sup class="mt-src"><a href="#src-4">4</a></sup></th><td data-label="Matter controller" class="y">Yes (Matter over Wi-Fi only)</td><td data-label="Thread border router" class="n">No</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr class="mt-group"><th scope="rowgroup" colspan="5">Apple (Apple Home)</th></tr>
<tr><th scope="row">HomePod mini (1st generation), HomePod mini 2 <sup class="mt-src"><a href="#src-6">6</a><span class="mt-sep">, </span><a href="#src-7">7</a><span class="mt-sep">, </span><a href="#src-8">8</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">HomePod (2nd generation) <sup class="mt-src"><a href="#src-6">6</a><span class="mt-sep">, </span><a href="#src-7">7</a><span class="mt-sep">, </span><a href="#src-8">8</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">HomePod (1st generation) <sup class="mt-src"><a href="#src-6">6</a><span class="mt-sep">, </span><a href="#src-8">8</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="n">No</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Apple TV 4K (4th generation), Apple TV 4K (3rd generation) Wi-Fi + Ethernet, Apple TV 4K (2nd generation) <sup class="mt-src"><a href="#src-6">6</a><span class="mt-sep">, </span><a href="#src-7">7</a><span class="mt-sep">, </span><a href="#src-9">9</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Apple TV 4K (3rd generation) Wi-Fi (64 GB) <sup class="mt-src"><a href="#src-7">7</a><span class="mt-sep">, </span><a href="#src-9">9</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="n">No</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Apple HomeView <sup class="mt-src"><a href="#src-6">6</a><span class="mt-sep">, </span><a href="#src-10">10</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="u"><span class="mt-nw">Not confirmed</span></td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr class="mt-group"><th scope="rowgroup" colspan="5">Samsung SmartThings</th></tr>
<tr><th scope="row">Aeotec Smart Home Hub (for SmartThings) <sup class="mt-src"><a href="#src-11">11</a><span class="mt-sep">, </span><a href="#src-12">12</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="y">Yes</td></tr>
<tr><th scope="row">Aeotec Smart Home Hub 2 (for SmartThings) <sup class="mt-src"><a href="#src-13">13</a><span class="mt-sep">, </span><a href="#src-14">14</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Samsung SmartThings Station <sup class="mt-src"><a href="#src-15">15</a><span class="mt-sep">, </span><a href="#src-16">16</a><span class="mt-sep">, </span><a href="#src-34">34</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Select Samsung TVs with a built-in SmartThings Hub (2023 and later models on Samsung's list) <sup class="mt-src"><a href="#src-17">17</a><span class="mt-sep">, </span><a href="#src-18">18</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes, on the models Samsung lists</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr class="mt-group"><th scope="rowgroup" colspan="5">Home Assistant</th></tr>
<tr><th scope="row">Home Assistant Green <sup class="mt-src"><a href="#src-19">19</a><span class="mt-sep">, </span><a href="#src-20">20</a></sup></th><td data-label="Matter controller" class="y">Yes (Matter Server app)</td><td data-label="Thread border router" class="a">Add-on: Connect ZBT-2</td><td data-label="Zigbee built in" class="a">Add-on: Connect ZBT-2</td><td data-label="Z-Wave built in" class="a">Add-on: Connect ZWA-2</td></tr>
<tr><th scope="row">Home Assistant Yellow <sup class="mt-src"><a href="#src-20">20</a><span class="mt-sep">, </span><a href="#src-21">21</a><span class="mt-sep">, </span><a href="#src-22">22</a><span class="mt-sep">, </span><a href="#src-35">35</a></sup></th><td data-label="Matter controller" class="y">Yes (Matter Server app)</td><td data-label="Thread border router" class="y">Yes (built-in radio, OpenThread Border Router app)</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Home Assistant Connect ZBT-2 (USB stick) <sup class="mt-src"><a href="#src-21">21</a><span class="mt-sep">, </span><a href="#src-23">23</a></sup></th><td data-label="Matter controller" class="n">No (it is a radio, not a controller)</td><td data-label="Thread border router" class="y">Yes (Zigbee or Thread, one at a time)</td><td data-label="Zigbee built in" class="y">Yes (Zigbee or Thread, one at a time)</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Home Assistant Connect ZWA-2 (USB stick) <sup class="mt-src"><a href="#src-24">24</a></sup></th><td data-label="Matter controller" class="n">No (it is a radio, not a controller)</td><td data-label="Thread border router" class="n">No</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="y">Yes</td></tr>
<tr class="mt-group"><th scope="rowgroup" colspan="5">Homey</th></tr>
<tr><th scope="row">Homey Pro <sup class="mt-src"><a href="#src-25">25</a><span class="mt-sep">, </span><a href="#src-26">26</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="y">Yes</td></tr>
<tr><th scope="row">Homey Pro mini <sup class="mt-src"><a href="#src-25">25</a><span class="mt-sep">, </span><a href="#src-27">27</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="a">Add-on: Homey Bridge</td></tr>
<tr class="mt-group"><th scope="rowgroup" colspan="5">Hubitat</th></tr>
<tr><th scope="row">Hubitat Elevation C-8 Pro <sup class="mt-src"><a href="#src-28">28</a><span class="mt-sep">, </span><a href="#src-29">29</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="n">No</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="y">Yes</td></tr>
<tr><th scope="row">Hubitat Elevation C-8 Pro Thread Special Edition <sup class="mt-src"><a href="#src-28">28</a><span class="mt-sep">, </span><a href="#src-30">30</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes (only Hubitat model that can commission Matter over Thread)</td><td data-label="Zigbee built in" class="n">No</td><td data-label="Z-Wave built in" class="y">Yes</td></tr>
<tr class="mt-group"><th scope="rowgroup" colspan="5">Aqara</th></tr>
<tr><th scope="row">Aqara Hub M3 <sup class="mt-src"><a href="#src-31">31</a><span class="mt-sep">, </span><a href="#src-36">36</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Aqara Hub M100 <sup class="mt-src"><a href="#src-32">32</a><span class="mt-sep">, </span><a href="#src-37">37</a></sup></th><td data-label="Matter controller" class="y">Yes</td><td data-label="Thread border router" class="y">Yes</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
<tr><th scope="row">Aqara Hub M2 <sup class="mt-src"><a href="#src-33">33</a><span class="mt-sep">, </span><a href="#src-38">38</a></sup></th><td data-label="Matter controller" class="n">No (Matter bridge only)</td><td data-label="Thread border router" class="n">No</td><td data-label="Zigbee built in" class="y">Yes</td><td data-label="Z-Wave built in" class="n">No</td></tr>
</tbody>
</table>
</div>

## Notes on a few rows

- **Echo Show 15 and Echo Show 8.** Amazon lists the 2nd Gen Show 15 and the 3rd Gen Show 8 (2025) as Thread border routers. The 1st Gen Show 15 and the older Show 8 models are on Amazon's Matter list but not on its Thread list.
- **Apple HomeView.** Apple says HomeView becomes a home hub, and its spec sheet lists Thread networking. Apple's list of Thread-enabled home hubs does not name HomeView yet, so the Thread border router cell says Not confirmed.
- **Apple iPhone.** An iPhone 15 Pro or later on iOS 18 or later can pair Thread accessories directly, but Apple says to set up a Thread-enabled home hub for automations, notifications, and remote control ([source 7](#src-7)).
- **Home Assistant Green.** The Green product page has a footnote that says Thread support is "currently under development," while its FAQ says Home Assistant can be a Thread border router with a Connect ZBT-2 ([source 19](#src-19)).
- **Hubitat Thread edition.** Hubitat says this model has a built-in Thread radio and is the only Hubitat model that can commission Matter over Thread devices. Other Hubitat models can still use Matter over Thread devices through a Thread border router on the same network ([source 28](#src-28)).
- **"No" for Z-Wave and Zigbee on Amazon, Google, and Apple.** Amazon, Google, and Apple list the radios in these devices, such as Wi-Fi, Bluetooth, Zigbee, Matter, and Thread, and Z-Wave is not among them. Amazon also lists which Echo and eero models have a Zigbee hub, so Echo models not on that list say No for Zigbee.
- **Aqara Hub M2.** Aqara says the M2 firmware lets it expose its Zigbee devices to other Matter apps over Wi-Fi. That makes it a Matter bridge, not a controller ([source 33](#src-33)).

## Sources

All sources were read on January 2, 2027.

<ol class="mt-sources">
<li id="src-1">Amazon Alexa developer docs, <a href="https://developer.amazon.com/docs/alexaplus/smarthome/matter-support.html">Connect Your Device to Alexa with Matter</a> (last modified November 13, 2026)</li>
<li id="src-2">Amazon Alexa developer docs, <a href="https://developer.amazon.com/docs/alexaplus/smarthome/zigbee-support.html">Understand Smart Home Zigbee Support</a> (last modified May 1, 2026)</li>
<li id="src-3">eero Support, <a href="https://eero.com/support/articles/what-is-thread">What is Thread?</a></li>
<li id="src-4">Google Home and Nest Help, <a href="https://support.google.com/googlehome/answer/12391458?hl=en">Prepare your smart home for Matter</a></li>
<li id="src-5">Google Home and Nest Help, <a href="https://support.google.com/googlehome/answer/7072284?hl=en">Google Nest and Home device specifications</a></li>
<li id="src-6">Apple Support, <a href="https://support.apple.com/en-us/102557">Set up your HomePod, HomePod mini, Apple HomeView, or Apple TV as a home hub</a> (published November 12, 2026)</li>
<li id="src-7">Apple Support, <a href="https://support.apple.com/en-us/102078">If you see a 'Thread Border Router Required' or 'Needs Thread Network' alert</a> (published January 13, 2026)</li>
<li id="src-8">Apple Support, <a href="https://support.apple.com/guide/homepod/homepod-models-rynqw381ptel/homepod">HomePod models</a></li>
<li id="src-9">Apple Support, <a href="https://support.apple.com/en-us/HT200008">Identify your Apple TV model</a></li>
<li id="src-10">Apple, <a href="https://www.apple.com/apple-homeview/specs/">Apple HomeView Technical Specifications</a></li>
<li id="src-11">Aeotec, <a href="https://aeotec.com/products/aeotec-smartthings-hub/">Smart Home Hub</a></li>
<li id="src-12">SmartThings Support, <a href="https://support.smartthings.com/hc/en-us/articles/11219700390804-SmartThings-x-Matter-Integration">SmartThings x Matter Integration</a></li>
<li id="src-13">Aeotec, <a href="https://aeotec.com/products/smartthings-smart-home-hub-2/">Smart Home Hub 2</a></li>
<li id="src-14">SmartThings Blog, <a href="https://blog.smartthings.com/smartthings-updates/samsung-electronics-strengthens-ai-home-experience-with-the-aeotec-smart-home-hub-2/">Samsung Electronics strengthens AI Home experience with the Aeotec Smart Home Hub 2</a></li>
<li id="src-15">SmartThings Blog, <a href="https://blog.smartthings.com/matter/everything-you-need-to-know-about-matter/">Everything you need to know about Matter</a></li>
<li id="src-16">Samsung, <a href="https://www.samsung.com/sec/support/model/EP-P9500TBEGKR/">SmartThings Station (EP-P9500) specifications</a></li>
<li id="src-17">SmartThings Blog, <a href="https://blog.smartthings.com/partner-spotlight/start-your-smart-home-journey-with-eve/">Start your smart home journey with Eve</a> (September 23, 2025)</li>
<li id="src-18">SmartThings Blog, <a href="https://blog.smartthings.com/roundups/where-did-smart-home-hubs-go-everywhere/">Samsung Devices With a Built-In SmartThings Hub: Full Model List</a></li>
<li id="src-19">Home Assistant, <a href="https://www.home-assistant.io/green/">Home Assistant Green</a></li>
<li id="src-20">Home Assistant, <a href="https://www.home-assistant.io/integrations/matter/">Matter integration</a></li>
<li id="src-21">Home Assistant, <a href="https://www.home-assistant.io/integrations/thread/">Thread integration</a></li>
<li id="src-22">Home Assistant, <a href="https://www.home-assistant.io/yellow/">Home Assistant Yellow</a></li>
<li id="src-23">Home Assistant, <a href="https://www.home-assistant.io/connect/zbt-2/">Home Assistant Connect ZBT-2</a></li>
<li id="src-24">Home Assistant, <a href="https://www.home-assistant.io/connect/zwa-2/">Home Assistant Connect ZWA-2</a></li>
<li id="src-25">Homey, <a href="https://homey.app/en-us/wiki/what-is-a-thread-border-router/">What is a Thread Border Router &amp; Why Do You Need One?</a></li>
<li id="src-26">Homey, <a href="https://homey.app/en-us/homey-pro/">Homey Pro</a></li>
<li id="src-27">Homey, <a href="https://homey.app/en-us/homey-pro-mini/">Homey Pro mini</a></li>
<li id="src-28">Hubitat Documentation, <a href="https://docs2.hubitat.com/en/how-to/use-matter">How to use Matter on Hubitat Elevation</a></li>
<li id="src-29">Hubitat, <a href="https://hubitat.com/products/7194323058731">Hubitat Elevation Model C-8 Pro</a></li>
<li id="src-30">Hubitat, <a href="https://hubitat.com/products/8057412780075">Thread Special Edition Hubitat Elevation Model C-8 Pro</a></li>
<li id="src-31">Aqara, <a href="https://us.aqara.com/blogs/news/aqara-unveils-hub-m3-a-multi-protocol-matter-controller-with-edge-capabilities">Aqara Unveils Hub M3: A Multi-Protocol Matter Controller with Edge Capabilities</a></li>
<li id="src-32">Aqara, <a href="https://us.aqara.com/products/hub-m100">Aqara Hub M100</a></li>
<li id="src-33">Aqara, <a href="https://www.aqara.com/en/aqara-hub-m2-matter-update-has-started-to-roll-out/">Aqara Hub M2 Matter Update Has Started to Roll Out</a></li>
<li id="src-34">Samsung, <a href="https://www.samsung.com/us/business/mobile-accessories/smartthings-station-black-sku-ep-p9500cbegus/">SmartThings Station (EP-P9500)</a></li>
<li id="src-35">Nabu Casa Support, <a href="https://support.nabucasa.com/hc/en-us/articles/25590442352413-Does-Home-Assistant-Yellow-have-a-Z-Wave-or-Bluetooth-radio">Does Home Assistant Yellow have a Z-Wave or Bluetooth radio?</a></li>
<li id="src-36">Aqara, <a href="https://www.aqara.com/en/product/hub-m3-specs/">Hub M3 specifications</a></li>
<li id="src-37">Aqara, <a href="https://www.aqara.com/en/product/hub-m100-specs/">Hub M100 specifications</a></li>
<li id="src-38">Aqara, <a href="https://www.aqara.com/en/product/hub-m2/specs/">Hub M2 specifications</a></li>
</ol>

## FAQ

### Do I need a Thread border router if my Matter devices use Wi-Fi?

No. A Thread border router is only for Matter devices that use Thread. A Matter controller is enough for Matter over Wi-Fi.

### Can I use a Thread border router from one brand with another platform?

Often, yes. For example, Hubitat says all its hubs can use Matter over Thread devices through a Thread border router on the network ([source 28](#src-28)). Home Assistant also lists third-party border routers such as the Nest Hub (2nd gen) and HomePod mini ([source 20](#src-20)). Check your platform's docs, because not every combination works.

### Is a Matter bridge the same as a Matter controller?

No. A bridge connects devices that use another radio, like Zigbee, to a Matter controller. A controller is the hub that manages Matter devices.

## Related guides and recipes

- [Home automation platforms: how to choose the right one](/getting-started/choose-the-right-platform.html)
- [Choose smart-home devices by radio](/getting-started/device-guide.html)
- [Start an Alexa smart home](/articles/start-an-alexa-smart-home.html)
- [Why smart devices go offline](/articles/why-smart-devices-go-offline.html)

<style>
.mt-checked{padding:.6rem .9rem;border-left:4px solid #6f8f96;background:var(--color-bg-subtle,#fafafa);border-radius:4px}
.mt-wrap{margin:1.5rem 0}
.mt-nw{white-space:nowrap}
.mt-src{font-size:.72em;font-weight:400;margin-left:.15rem;white-space:nowrap}
.mt-src a{padding:0 .05rem}
.mt-table caption{caption-side:top;display:table-caption}
.mt-table{display:table;width:100%;border-collapse:collapse;font-size:.92rem;margin:0;overflow:visible}
.mt-table caption{text-align:left;font-weight:600;padding-bottom:.4rem}
.mt-table th,.mt-table td{border:1px solid var(--color-border,#e0e0e0);padding:.45rem .55rem;text-align:left;vertical-align:top;overflow-wrap:anywhere}
.mt-table thead th{background:var(--color-bg-subtle,#fafafa)}
.mt-table .mt-group th{background:var(--color-bg-subtle,#fafafa);font-size:1rem}
.mt-table tbody th[scope="row"]{font-weight:600;background:transparent}
.mt-table .y{color:#1d6b33;font-weight:600}
.mt-table .n{color:#8a3b12}
.mt-table .u{color:#7a5a00;font-weight:600}
.mt-table .a{color:#2c3e50}
.mt-sources li{margin:.25rem 0;overflow-wrap:anywhere}
@media (prefers-color-scheme: dark){
  .mt-table .y{color:#7fd39a}
  .mt-table .n{color:#f0a878}
  .mt-table .u{color:#e6c46a}
  .mt-table .a{color:#d7e0e3}
}
@media (max-width: 800px){
  .mt-table,.mt-table tbody,.mt-table tr,.mt-table td,.mt-table th{display:block;width:auto}
  .mt-table caption{display:block;width:100%}
  .mt-table thead{display:none}
  .mt-table tbody tr{border:1px solid var(--color-border,#e0e0e0);border-radius:8px;margin:0 0 .9rem;padding:.35rem .6rem}
  .mt-table tbody tr.mt-group{border:none;padding:.2rem 0;margin:.2rem 0 .6rem}
  .mt-table tbody tr.mt-group th{border:none;background:transparent;padding:.2rem 0;font-size:1.1rem}
  .mt-table th,.mt-table td{border:none;padding:.2rem 0}
  .mt-table tbody th[scope="row"]{font-size:1.02rem;border-bottom:1px solid var(--color-border,#e0e0e0);padding-bottom:.35rem;margin-bottom:.25rem}
  .mt-table td[data-label]{display:grid;grid-template-columns:minmax(0,46%) minmax(0,1fr);gap:.5rem}
  .mt-table td[data-label]::before{content:attr(data-label);font-weight:600;color:var(--color-text-heading,#000)}
}
</style>
