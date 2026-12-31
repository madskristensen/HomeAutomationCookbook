---
layout: default
title: Practical home automation recipes
description: Practical home automation recipes for an ordinary family house. Get lights, alerts, and routines that help, while the physical switch still works.
---

<section class="home-hero">
  <div class="home-hero-copy">
    <p class="home-eyebrow">Practical ideas for everyday homes</p>
    <h1>Helpful automations for an ordinary house</h1>
    <p class="home-hero-subtitle">The house should do the small helpful thing. The physical switch still works when it does not.</p>
    <div class="home-hero-actions">
      <a href="/automation/" class="btn btn-primary">Explore automation ideas</a>
      <a href="/getting-started/" class="btn btn-secondary">Start with the basics</a>
    </div>
    <ul class="home-hero-signals" aria-label="What to expect">
      <li>Platform-neutral patterns</li>
      <li>Familiar controls kept working</li>
      <li>Tested in a family home</li>
    </ul>
  </div>
  <div class="home-hero-visual">
    {% include responsive-img.html
      src="/assets/img/hero.jpg"
      alt="Illustration of a connected living room with automated lighting, climate, and entertainment"
      width="1200"
      height="630"
      sizes="(min-width: 900px) 50vw, 100vw"
      hero=1
      loading="eager"
      priority="high" %}
  </div>
</section>

<section class="home-section">
  <div class="home-section-heading">
    <div>
      <p class="home-eyebrow">Choose your benefit</p>
      <h2>What should your home help with?</h2>
    </div>
    <p>Start with the part of daily life you want to make easier. You can choose platforms and devices later.</p>
  </div>

  <div class="card-grid card-grid--two">
    <a href="/automation/lighting/" class="card card--hover home-explore-card">
      <img src="/assets/img/social/recipes/lighting/lights-on-motion.svg" alt="Lighting that responds when someone enters a room" width="1200" height="630">
      <div>
        <p class="home-card-label">Lighting</p>
        <h3>Make rooms respond naturally</h3>
        <p>Support arrivals, activities, and departures without taking away the wall switch.</p>
        <span>Explore lighting ideas</span>
      </div>
    </a>

    <a href="/automation/daily-routines/" class="card card--hover home-explore-card">
      <img src="/assets/img/social/recipes/daily-routines/morning-routine.svg" alt="A morning routine coordinating lights, comfort, and household reminders" width="1200" height="630">
      <div>
        <p class="home-card-label">Daily routines</p>
        <h3>Remember fewer steps each day</h3>
        <p>Help mornings, bedtimes, arrivals, and departures happen with less coordination.</p>
        <span>Explore daily routines</span>
      </div>
    </a>

    <a href="/automation/climate/" class="card card--hover home-explore-card">
      <img src="/assets/img/social/recipes/climate/fan-shower.svg" alt="A bathroom fan responding to shower humidity" width="1200" height="630" loading="lazy">
      <div>
        <p class="home-card-label">Climate and comfort</p>
        <h3>Stay comfortable with fewer adjustments</h3>
        <p>Respond to heat, humidity, sunlight, and open windows only when it is useful.</p>
        <span>Explore comfort ideas</span>
      </div>
    </a>

    <a href="/automation/appliances/" class="card card--hover home-explore-card">
      <img src="/assets/img/social/recipes/appliances/washer-done-notification.svg" alt="A washer completion alert that removes repeated laundry checks" width="1200" height="630" loading="lazy">
      <div>
        <p class="home-card-label">Appliances</p>
        <h3>Stop checking whether a job is done</h3>
        <p>Know when laundry, dishes, cleaning, or another household task needs attention.</p>
        <span>Explore appliance ideas</span>
      </div>
    </a>
  </div>

  <p class="home-more-paths">More ways to get value: <a href="/automation/security/">notice safety concerns</a>, <a href="/automation/notifications/">receive useful reminders</a>, or <a href="/automation/entertainment/">enjoy music and TV more easily</a>.</p>
</section>

<section class="home-section">
  <div class="home-section-heading">
    <div>
      <p class="home-eyebrow">Good first recipe</p>
      <h2>Start with one small win</h2>
    </div>
    <p>Choose something easy to notice, easy to test, and easy to override.</p>
  </div>

  <div class="home-starter-showcase">
    <a href="/automation/lighting/lights-on-motion.html" class="home-starter-feature">
      <img src="/assets/img/social/recipes/lighting/lights-on-motion.svg" alt="Motion-triggered lighting with the wall switch still available" width="1200" height="630" loading="lazy">
      <div>
        <p class="home-card-label">Lighting recipe</p>
        <h3>Move through the house without reaching for a switch</h3>
        <p>Light a room when someone enters while leaving the familiar wall switch useful to everyone.</p>
        <span>Open the motion-lighting recipe</span>
      </div>
    </a>

    <div class="home-starter-list">
      <a href="/automation/appliances/washer-done-notification.html">
        <span>Appliances</span>
        <strong>Remember the laundry without watching the clock</strong>
      </a>
      <a href="/automation/climate/thermostat-windows-open.html">
        <span>Climate</span>
        <strong>Stop heating or cooling an open window</strong>
      </a>
      <a href="/automation/daily-routines/away-mode.html">
        <span>Daily routines</span>
        <strong>Let the house settle after everyone leaves</strong>
      </a>
    </div>
  </div>
</section>

<section class="home-section">
  <div class="home-section-heading">
    <div>
      <p class="home-eyebrow">Tested local hardware</p>
      <h2>Starter devices that just work</h2>
    </div>
    <p>Start with one sensor or switch that runs locally on Zigbee or Z-Wave. See the full <a href="/getting-started/device-guide.html">device guide</a> to match your hub.</p>
  </div>

  <div class="quick-devices">
    <ul class="quick-devices-list">
      <li class="quick-device-row">
        <div class="quick-device-info">
          <strong class="quick-device-name">Aeotec SmartThings Motion Sensor</strong>
          <p class="quick-device-note">Battery Zigbee motion sensor for hallways, closets, and night lights. Needs a Zigbee hub or an Echo with one built in.</p>
        </div>
        <div class="quick-device-actions">
          <a class="btn btn-secondary quick-device-btn" href="https://www.amazon.com/dp/B095TZTGNB/ref=nosim?tag=madsk0f-20" rel="nofollow sponsored noopener" target="_blank">View on Amazon</a>
        </div>
      </li>
      <li class="quick-device-row">
        <div class="quick-device-info">
          <strong class="quick-device-name">SONOFF SenseGuard Gen2 Zigbee contact sensor</strong>
          <p class="quick-device-note">Small open/close sensor for doors, closets, and fridge alerts. Needs a Zigbee hub or an Echo with one built in.</p>
        </div>
        <div class="quick-device-actions">
          <a class="btn btn-secondary quick-device-btn" href="https://www.amazon.com/dp/B0GKFB3XCL/ref=nosim?tag=madsk0f-20" rel="nofollow sponsored noopener" target="_blank">View on Amazon</a>
        </div>
      </li>
      <li class="quick-device-row">
        <div class="quick-device-info">
          <strong class="quick-device-name">Leviton DG15S Zigbee switch</strong>
          <p class="quick-device-note">In-wall Zigbee switch that keeps normal wall control working (needs a neutral wire and a Zigbee hub).</p>
        </div>
        <div class="quick-device-actions">
          <a class="btn btn-secondary quick-device-btn" href="https://www.amazon.com/dp/B000U39QL6/ref=nosim?tag=madsk0f-20" rel="nofollow sponsored noopener" target="_blank">View on Amazon</a>
        </div>
      </li>
      <li class="quick-device-row">
        <div class="quick-device-info">
          <strong class="quick-device-name">THIRDREALITY Zigbee Smart Plug</strong>
          <p class="quick-device-note">Plug-in Zigbee smart plug with power monitoring for lamps and appliance alerts. Needs a Zigbee hub or Echo with one built in.</p>
        </div>
        <div class="quick-device-actions">
          <a class="btn btn-secondary quick-device-btn" href="https://www.amazon.com/dp/B0BPY2KRHH/ref=nosim?tag=madsk0f-20" rel="nofollow sponsored noopener" target="_blank">View on Amazon</a>
        </div>
      </li>
    </ul>
    <p class="quick-devices-disclosure">Amazon links are affiliate links; I earn from qualifying purchases at no extra cost to you. Need Z-Wave instead? See the <a href="/getting-started/device-guide.html">device guide</a> and <a href="/disclosure.html">disclosure</a>.</p>
  </div>
</section>

<section class="home-trust">
  <div>
    <p class="home-eyebrow">Understand it before you depend on it</p>
    <h2>Ideas you can adapt and stay in control of</h2>
  </div>
  <div>
    <p>Every recipe explains the trigger, checks, action, timing, manual control, and failure behavior. The ideas work with whatever hub you use, from Home Assistant and Hubitat to SmartThings, Homey, Google Home, or Alexa. I test them in my own family home.</p>
    <p><a href="/about.html">Learn how I test ideas</a> or <a href="/platforms/">compare platform guides</a>.</p>
  </div>
</section>

<div class="home-newsletter">{% include newsletter-signup.html %}</div>
