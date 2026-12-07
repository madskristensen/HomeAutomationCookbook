---
layout: guide
title: "Which smart home hub should I get? A short quiz"
description: Answer 7 short questions about what you own, how hands-on you want to be, and local control, and get a hub pick with a plain reason and a runner-up.
last_modified_at: 2026-12-07
image: /assets/img/social/guides/hub-picker.png
---

# Which smart home hub should I get?

{% include content-hero.html src="/assets/img/social/guides/hub-picker.svg" alt="A short checklist quiz that leads to a smart home hub recommendation" %}

Answer 7 short questions about what you already own, how hands-on you want to be, and whether automations should work without the internet. You get one hub pick with a plain reason, a runner-up, and links to the matching guide. The picks follow the same advice as [choose the right platform](/getting-started/choose-the-right-platform.html): choose the platform you will actually maintain.

<style>
/* Hub picker */
.hp-fallback { margin: 1.5rem 0 2rem; }
.hp-js .hp-nojs-only { display: none; }
html:not(.hp-js) .hp-app { display: none; }
.hp-app { margin: 1.5rem 0 2.5rem; }
.hp-progress { color: var(--color-text-secondary); font-size: 0.95rem; margin: 0 0 1rem; }
.hp-q { border: 1px solid var(--color-border); border-radius: 12px; background: var(--color-bg-elevated); padding: 1rem 1.25rem 1.25rem; margin: 0 0 1.25rem; min-width: 0; }
.hp-q legend { font-weight: 600; font-size: 1.1rem; color: var(--color-text-heading); padding: 0 0.25rem; }
.hp-hint { color: var(--color-text-secondary); font-size: 0.9rem; margin: 0.25rem 0 0.75rem; }
.hp-options { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 260px), 1fr)); gap: 0.6rem; }
.hp-opt { display: flex; align-items: flex-start; gap: 0.65rem; border: 1px solid var(--color-border-muted); border-radius: 10px; padding: 0.7rem 0.85rem; cursor: pointer; background: var(--color-bg-subtle); min-height: 44px; line-height: 1.4; }
.hp-opt:hover { border-color: var(--color-link); }
.hp-opt input { flex: 0 0 auto; width: 1.2rem; height: 1.2rem; margin: 0.15rem 0 0; accent-color: var(--color-link); }
.hp-opt:has(input:checked) { border-color: var(--color-link); box-shadow: inset 0 0 0 1px var(--color-link); background: var(--color-bg-muted); }
.hp-opt:has(input:focus-visible) { outline: 3px solid var(--color-link); outline-offset: 2px; }
.hp-submit { margin-top: 0.25rem; }
.hp-error { color: var(--color-text); font-weight: 600; margin: 0.75rem 0 0; }
.hp-error:empty { display: none; }
.hp-result { border: 1px solid var(--color-border); border-left: 5px solid var(--color-link); border-radius: 12px; background: var(--color-bg-elevated); padding: 1.25rem 1.5rem; margin: 1.5rem 0 0; }
.hp-result[hidden] { display: none; }
.hp-result h3 { margin: 0 0 0.75rem; font-size: 1.4rem; }
.hp-result h3:focus { outline: none; }
.hp-result h3:focus-visible { outline: 3px solid var(--color-link); outline-offset: 2px; }
.hp-runner { background: var(--color-bg-muted); border-radius: 10px; padding: 0.75rem 1rem; margin: 1rem 0; }
.hp-runner h4, .hp-next h4 { margin: 0 0 0.35rem; font-size: 1.05rem; }
.hp-runner p { margin: 0; }
.hp-notes { margin: 0.75rem 0; padding-left: 1.2rem; }
.hp-next ul { margin: 0.25rem 0 0; padding-left: 1.2rem; }
.hp-actions { display: flex; flex-wrap: wrap; gap: 0.6rem; margin-top: 1rem; }
.hp-actions .btn { cursor: pointer; font: inherit; font-weight: 600; min-height: 44px; }
.hp-share-status { font-size: 0.9rem; color: var(--color-text-secondary); margin: 0.5rem 0 0; }
.hp-share-status:empty { display: none; }
@media (max-width: 480px) { .hp-q { padding: 0.85rem 0.9rem 1rem; } .hp-result { padding: 1rem; } }
.hp-summary { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 280px), 1fr)); gap: 1rem; margin: 1rem 0 1.5rem; }
.hp-sum h3 { margin: 0 0 0.5rem; }
.hp-sum p { margin: 0 0 0.5rem; }
.hp-sum p:last-child { margin-bottom: 0; }
</style>

<div id="hub-picker">

<div class="hp-nojs-only hp-fallback card card--compact">
<p>The quiz needs JavaScript, which looks turned off in your browser. You can still choose from the summary below, or read <a href="/getting-started/choose-the-right-platform.html">choose the right platform</a> for the full comparison.</p>
</div>

<div class="hp-app">
<p class="hp-progress">7 questions. Nothing is saved or sent anywhere, and there is no email signup. Your answers go into the page address so you can share your result.</p>

<form id="hp-form" class="hp-form" novalidate>
<fieldset class="hp-q" id="hp-q-own">
<legend data-short="what you already use at home">1. What do you already use at home?</legend>
<p class="hp-hint" id="hp-hint-own">Pick all that apply.</p>
<div class="hp-options">
<label class="hp-opt"><input type="checkbox" name="own" value="echo" aria-describedby="hp-hint-own"><span>Amazon Echo or Alexa</span></label>
<label class="hp-opt"><input type="checkbox" name="own" value="google" aria-describedby="hp-hint-own"><span>Google Nest or Google Home</span></label>
<label class="hp-opt"><input type="checkbox" name="own" value="apple" aria-describedby="hp-hint-own"><span>iPhone or Apple Home</span></label>
<label class="hp-opt"><input type="checkbox" name="own" value="dedicated" aria-describedby="hp-hint-own"><span>A hub like SmartThings, Hubitat, Homey, or HomeSeer</span></label>
<label class="hp-opt"><input type="checkbox" name="own" value="none" aria-describedby="hp-hint-own"><span>Nothing yet</span></label>
</div></fieldset>

<fieldset class="hp-q" id="hp-q-effort">
<legend data-short="how hands-on you want to be">2. How hands-on do you want to be?</legend>
<div class="hp-options">
<label class="hp-opt"><input type="radio" name="effort" value="simple"><span>Keep it simple. I do not want to tinker.</span></label>
<label class="hp-opt"><input type="radio" name="effort" value="some"><span>I am happy to learn rules and test them.</span></label>
<label class="hp-opt"><input type="radio" name="effort" value="tinker"><span>I like building and maintaining the system.</span></label>
</div></fieldset>

<fieldset class="hp-q" id="hp-q-local">
<legend data-short="whether automations should work without the internet">3. Should your automations keep working if the internet goes down?</legend>
<div class="hp-options">
<label class="hp-opt"><input type="radio" name="local" value="must"><span>Yes, that matters a lot to me.</span></label>
<label class="hp-opt"><input type="radio" name="local" value="nice"><span>Nice to have, but easy setup matters more.</span></label>
<label class="hp-opt"><input type="radio" name="local" value="fine"><span>Cloud is fine for me.</span></label>
</div></fieldset>

<fieldset class="hp-q" id="hp-q-home">
<legend data-short="whether you rent or own">4. Do you rent or own your home?</legend>
<div class="hp-options">
<label class="hp-opt"><input type="radio" name="home" value="rent"><span>I rent.</span></label>
<label class="hp-opt"><input type="radio" name="home" value="own"><span>I own.</span></label>
</div></fieldset>

<fieldset class="hp-q" id="hp-q-budget">
<legend data-short="how you think about spending">5. How do you think about spending?</legend>
<div class="hp-options">
<label class="hp-opt"><input type="radio" name="budget" value="low"><span>Keep it low. Use what I already have if I can.</span></label>
<label class="hp-opt"><input type="radio" name="budget" value="one"><span>I am fine buying one hub if it fits.</span></label>
<label class="hp-opt"><input type="radio" name="budget" value="open"><span>Spending is not what decides this.</span></label>
</div></fieldset>

<fieldset class="hp-q" id="hp-q-devices">
<legend data-short="which devices matter most">6. Which devices matter most to you?</legend>
<p class="hp-hint" id="hp-hint-devices">Pick all that apply.</p>
<div class="hp-options">
<label class="hp-opt"><input type="checkbox" name="devices" value="lights" aria-describedby="hp-hint-devices"><span>Lights and simple routines</span></label>
<label class="hp-opt"><input type="checkbox" name="devices" value="sensors" aria-describedby="hp-hint-devices"><span>Sensors, like motion, doors, or leaks</span></label>
<label class="hp-opt"><input type="checkbox" name="devices" value="locks" aria-describedby="hp-hint-devices"><span>Locks or the garage</span></label>
<label class="hp-opt"><input type="checkbox" name="devices" value="zwave" aria-describedby="hp-hint-devices"><span>Z-Wave devices</span></label>
<label class="hp-opt"><input type="checkbox" name="devices" value="unsure" aria-describedby="hp-hint-devices"><span>Not sure yet</span></label>
</div></fieldset>

<fieldset class="hp-q" id="hp-q-who">
<legend data-short="who else uses the house">7. Who else uses the house?</legend>
<div class="hp-options">
<label class="hp-opt"><input type="radio" name="who" value="me"><span>Mostly me.</span></label>
<label class="hp-opt"><input type="radio" name="who" value="partner"><span>A partner or a few people.</span></label>
<label class="hp-opt"><input type="radio" name="who" value="family"><span>A busy household, with kids or guests.</span></label>
</div></fieldset>

<div class="hp-submit">
<button type="submit" class="btn btn-primary">See my pick</button>
</div>
<p class="hp-error" id="hp-error" role="alert"></p>
</form>

<div class="hp-result" id="hp-result" hidden></div>
<p class="hp-share-status" id="hp-share-status" role="status"></p>
</div>

</div>

## Quick summary if you would rather not take the quiz

<div class="hp-summary">
<div class="card card--compact hp-sum">
<h3><a href="/platforms/alexa.html">Amazon Alexa</a></h3>
<p><strong>Good fit when:</strong> you want voice control and simple routines with a low learning curve.</p>
<p><strong>Local control:</strong> many routines depend on the internet. Better as a voice layer than the base for core automations.</p>
</div>
<div class="card card--compact hp-sum">
<h3><a href="/platforms/smartthings.html">SmartThings</a></h3>
<p><strong>Good fit when:</strong> you want an approachable app and broader device support without getting deeply technical.</p>
<p><strong>Local control:</strong> varies by device and rule, so test it.</p>
</div>
<div class="card card--compact hp-sum">
<h3><a href="/platforms/hubitat.html">Hubitat</a></h3>
<p><strong>Good fit when:</strong> you want a managed hub, local rules for supported devices, and room for detailed logic.</p>
<p><strong>Local control:</strong> runs rules on the hub for supported devices.</p>
</div>
<div class="card card--compact hp-sum">
<h3><a href="/platforms/home-assistant.html">Home Assistant</a></h3>
<p><strong>Good fit when:</strong> you are technically confident and want to choose and maintain more of the system.</p>
<p><strong>Local control:</strong> runs locally for supported devices and integrations.</p>
</div>
</div>

Other platforms can run the same starter plan: Homey, HomeSeer, Apple Home, and Google Home. Homey and HomeSeer are local hubs. Google Home and Apple Home do not pair Zigbee or Z-Wave devices directly, so they need a separate hub for those. I have not personally used Apple Home or Google Home as the automation platform for my house. The [device guide](/getting-started/device-guide.html) has a table of which hubs talk Zigbee or Z-Wave.

## How the quiz decides

The quiz looks at a few things:

- **How hands-on you want to be.** If you like building and maintaining the system, Home Assistant is the technical fit, with Hubitat as the managed runner-up. If a busy household depends on it too, the quiz leans to Hubitat so the house does not depend on one expert.
- **Local control.** If automations must work without the internet, the quiz points to a hub that runs rules at home, like Hubitat, even if you wanted something simple.
- **What you already own.** If you want simple and cloud is fine, starting with the Echo, Google Home, or Apple Home you already have is the easiest first step.
- **Devices.** Z-Wave devices need a hub with a Z-Wave radio, so the quiz steers away from voice assistants for those.
- **Budget and renting.** These mostly add notes, like starting with what you own or choosing plug-in devices you can take with you.

Whatever the pick, keep physical switches working and run a [one-room trial](/getting-started/choose-the-right-platform.html#run-a-one-room-trial) before moving the whole house.

## Next steps

- [Compare platforms side by side](/getting-started/choose-the-right-platform.html)
- [Follow the starter house setup plan](/getting-started/starter-house-setup.html)
- [Choose devices and gear](/getting-started/device-guide.html)
- [Browse platform-neutral recipes](/automation/)

{% include page-navigation.html
  left_url="/getting-started/choose-the-right-platform.html"
  left_label="Choose the right platform"
  right_url="/getting-started/device-guide.html"
  right_label="Choose devices"
%}

<script>
/* Hub picker logic. Pure function, no DOM access, so it can be tested in node. */
var HAC_PICKER = (function () {
  "use strict";

  var QUESTIONS = [
    { key: "own", multi: true, exclusive: "none", options: ["echo", "google", "apple", "dedicated", "none"] },
    { key: "effort", options: ["simple", "some", "tinker"] },
    { key: "local", options: ["must", "nice", "fine"] },
    { key: "home", options: ["rent", "own"] },
    { key: "budget", options: ["low", "one", "open"] },
    { key: "devices", multi: true, exclusive: "unsure", options: ["lights", "sensors", "locks", "zwave", "unsure"] },
    { key: "who", options: ["me", "partner", "family"] }
  ];

  var VOICE = ["alexa", "google", "apple"];
  var HUBS = ["hubitat", "homeassistant", "smartthings"];

  function has(list, v) { return (list || []).indexOf(v) !== -1; }

  function ownedVoice(own) {
    if (has(own, "echo")) { return "alexa"; }
    if (has(own, "google")) { return "google"; }
    if (has(own, "apple")) { return "apple"; }
    return null;
  }

  function recommend(a) {
    var own = a.own || [];
    var devices = a.devices || [];
    var why = [];
    var notes = [];
    var pick;
    var runner;
    var voice = ownedVoice(own);
    var newVoice = voice || (!has(own, "dedicated") ? "alexa" : null);

    if (a.effort === "tinker") {
      if (a.who === "family" && a.local !== "must") {
        pick = "hubitat"; runner = "homeassistant"; why.push("tinker-family");
      } else {
        pick = "homeassistant"; runner = "hubitat"; why.push("tinker");
        if (a.who === "family") { notes.push("family-expert"); }
      }
    } else if (a.effort === "simple") {
      if (a.local === "must") {
        pick = "hubitat"; runner = "smartthings"; why.push("simple-local");
      } else if (a.local === "nice" || has(devices, "zwave") || !newVoice) {
        pick = "smartthings"; runner = newVoice || "hubitat";
        if (a.local === "nice") { why.push("simple-hub-local"); }
        else if (has(devices, "zwave")) { why.push("simple-hub-zwave"); }
        else { why.push("simple-hub-owned"); }
      } else {
        pick = newVoice; runner = "smartthings";
        why.push(voice ? "simple-owned-voice" : "simple-new");
      }
    } else {
      if (a.local === "fine" && !has(devices, "zwave") && a.who !== "family") {
        pick = "smartthings"; runner = "hubitat"; why.push("some-cloud-fine");
      } else {
        pick = "hubitat"; runner = "smartthings"; why.push("some-local");
        if (has(devices, "zwave")) { why.push("zwave"); }
        if (a.who === "family") { why.push("family"); }
      }
    }

    // Budget, in words: "keep it low" favors a voice assistant already in the house.
    if (a.budget === "low" && voice && pick !== voice && a.effort === "simple" && a.local === "fine" && !has(devices, "zwave")) {
      runner = pick; pick = voice; why.push("budget-owned");
    } else if (a.budget === "low") {
      notes.push(voice || has(own, "dedicated") ? "budget-owned" : "budget-none");
    }

    if (voice && voice !== pick && voice !== runner && HUBS.indexOf(pick) !== -1) {
      notes.push("voice-layer:" + voice);
    }
    if (pick === "google" || pick === "apple" || runner === "google" || runner === "apple") {
      notes.push("not-reviewed");
    }
    if (has(devices, "zwave") && VOICE.indexOf(pick) !== -1) { notes.push("zwave-needs-hub"); }
    if (a.home === "rent") { notes.push("renter"); }
    if (has(own, "dedicated")) { notes.push("has-hub"); }

    return { pick: pick, runner: runner, why: why, notes: notes };
  }

  function complete(a) {
    for (var i = 0; i < QUESTIONS.length; i++) {
      var q = QUESTIONS[i];
      var v = a[q.key];
      if (q.multi) { if (!v || !v.length) { return false; } }
      else if (!v) { return false; }
    }
    return true;
  }

  return { QUESTIONS: QUESTIONS, recommend: recommend, complete: complete };
})();

/* Hub picker copy. All text lives here so it can be checked for style rules. */
var HAC_PICKER_COPY = (function () {
  "use strict";

  var PLATFORMS = {
    alexa: {
      name: "Amazon Alexa",
      guide: { url: "/platforms/alexa.html", label: "Alexa automation guide" },
      start: { url: "/articles/start-an-alexa-smart-home.html", label: "Start an Alexa smart home" }
    },
    smartthings: {
      name: "SmartThings",
      guide: { url: "/platforms/smartthings.html", label: "SmartThings platform guide" }
    },
    hubitat: {
      name: "Hubitat",
      guide: { url: "/platforms/hubitat.html", label: "Hubitat platform guide" },
      start: { url: "/articles/start-a-hubitat-smart-home.html", label: "Start a Hubitat smart home" }
    },
    homeassistant: {
      name: "Home Assistant",
      guide: { url: "/platforms/home-assistant.html", label: "Home Assistant platform guide" }
    },
    google: {
      name: "Google Home",
      guide: { url: "/getting-started/choose-the-right-platform.html#platforms-not-compared-here", label: "Google Home: platforms not compared here", runnerLabel: "Runner-up Google Home: platforms not compared here" }
    },
    apple: {
      name: "Apple Home",
      guide: { url: "/getting-started/choose-the-right-platform.html#platforms-not-compared-here", label: "Apple Home: platforms not compared here", runnerLabel: "Runner-up Apple Home: platforms not compared here" }
    }
  };

  var REASONS = {
    "simple-owned-voice": {
      alexa: "You want to keep things simple, cloud is fine for you, and you already have an Echo. Alexa routines handle voice, schedules, and simple sensor triggers, so you can start with what you own.",
      google: "You want to keep things simple, cloud is fine for you, and you already use Google Home. Starting with what you already have is the easiest first step.",
      apple: "You want to keep things simple, cloud is fine for you, and you already use an iPhone or Apple Home. Starting with what you already have is the easiest first step."
    },
    "simple-new": {
      alexa: "You want to keep things simple, and cloud is fine for you. Alexa is a low learning curve way to start with voice control and simple routines. Some Echo models have a Zigbee hub built in, which lets you add Zigbee lights and sensors."
    },
    "simple-hub-local": {
      smartthings: "You want to keep things simple, and local control is nice to have. SmartThings has an approachable app and routine builder with broader device support than a voice assistant. Check which of its rules run locally, because that varies by device and rule."
    },
    "simple-hub-zwave": {
      smartthings: "You want to keep things simple, and you care about Z-Wave devices. Z-Wave needs a hub with a Z-Wave radio, and SmartThings has one built in, with an approachable app and routine builder."
    },
    "simple-hub-owned": {
      smartthings: "You want to keep things simple, cloud is fine for you, and you already have a hub. If it does the job, keep it. If you are choosing a hub, SmartThings has an approachable app and routine builder."
    },
    "simple-local": {
      hubitat: "You want to keep things simple, but you also want automations to keep working when the internet is down. Hubitat is a managed hub that runs its rules at home, with Zigbee and Z-Wave built in."
    },
    "some-local": {
      hubitat: "You are happy to learn rules and test them. Hubitat is a managed hub that runs rules locally for supported devices and leaves room for detailed logic when you need it."
    },
    "some-cloud-fine": {
      smartthings: "You are happy to learn rules and test them, and cloud is fine for you. SmartThings gives you an approachable app with room for more detailed routines."
    },
    "tinker": {
      homeassistant: "You like building and maintaining the system. Home Assistant fits people who want to choose and own more of the hardware, integrations, dashboards, and maintenance."
    },
    "tinker-family": {
      hubitat: "You like building, but a busy household should not depend on one expert. Hubitat is a managed hub with deeper tools like webCoRE and custom drivers when you want them, so it is easier for everyone else to live with."
    },
    "zwave": { any: "Z-Wave devices need a hub with a Z-Wave radio, which Alexa, Google Home, and Apple Home do not have built in." },
    "family": { any: "With a busy household, it helps that the rules run on one hub and everyone else can keep using normal switches." },
    "budget-owned": { any: "You want to keep spending low, so starting with the voice assistant you already own makes sense." }
  };

  var RUNNERS = {
    smartthings: {
      alexa: "If Alexa routines start to feel limited, SmartThings is a step up with broader device support and a routine builder, without getting deeply technical.",
      google: "If Google Home routines start to feel limited, SmartThings is a step up with broader device support and a routine builder.",
      apple: "If you want more automation choices than Apple Home gives you, SmartThings is an approachable hub with broader device support.",
      hubitat: "If you prefer an approachable app and cloud is fine for you, SmartThings is worth a look too. Check which of its rules run locally."
    },
    hubitat: {
      smartthings: "If local rules matter more to you, or you want deeper logic and custom drivers, look at Hubitat.",
      homeassistant: "If you would rather have a managed hub than maintain the system yourself, look at Hubitat."
    },
    homeassistant: {
      hubitat: "If building and owning every layer is part of the appeal, Home Assistant may be the better technical fit."
    },
    alexa: { smartthings: "If you only need voice control and a few simple routines, Alexa can be enough." },
    google: { smartthings: "If you already use Google Home and only need simple routines, staying there can be enough." },
    apple: { smartthings: "If you already use Apple Home and only need simple routines, staying there can be enough." }
  };

  var NOTES = {
    "family-expert": "You said a busy household uses the house. Home Assistant can work well, but make sure someone else can fix things when you are not around, and keep physical switches working.",
    "budget-owned": "You want to keep spending low. If you already have a hub or voice assistant that does the job, start there before buying anything new.",
    "budget-none": "You want to keep spending low. Start with one light and one sensor, then add more only when a recipe needs it.",
    "voice-layer": {
      alexa: "You can keep Alexa for voice control and let the hub run the rules.",
      google: "You can keep using Google Home for voice control alongside a hub.",
      apple: "You can keep using Apple Home for control. Hubitat or Home Assistant can share Zigbee and Z-Wave devices with Apple Home."
    },
    "not-reviewed": "I have not personally used Apple Home or Google Home as the automation platform for my house, so check this pick against the one-room trial below.",
    "zwave-needs-hub": "Z-Wave devices do not work with Alexa or Google Home on their own. You would need a hub with a Z-Wave radio.",
    "renter": "Since you rent, plug-in devices like smart bulbs and smart plugs are easy to take with you when you move. A hub is a small box you can unplug and bring along too.",
    "has-hub": "You already have a hub. If it runs the rules you want and your household can use it, start there before switching."
  };

  function reasonText(code, pick) {
    var r = REASONS[code];
    if (!r) { return ""; }
    return r[pick] || r.any || "";
  }

  function runnerText(runner, pick) {
    var r = RUNNERS[runner];
    if (!r) { return ""; }
    return r[pick] || "";
  }

  function noteText(note) {
    var parts = note.split(":");
    var n = NOTES[parts[0]];
    if (!n) { return ""; }
    if (typeof n === "string") { return n; }
    return n[parts[1]] || "";
  }

  return { PLATFORMS: PLATFORMS, reasonText: reasonText, runnerText: runnerText, noteText: noteText };
})();

/* Hub picker UI. Enhances the form on the page. No network calls, no storage, no tracking. */
(function () {
  "use strict";
  var root = document.getElementById("hub-picker");
  if (!root || !window.HAC_PICKER || !window.HAC_PICKER_COPY) { return; }
  var P = window.HAC_PICKER;
  var C = window.HAC_PICKER_COPY;
  var form = document.getElementById("hp-form");
  var result = document.getElementById("hp-result");
  var error = document.getElementById("hp-error");
  var shareStatus = document.getElementById("hp-share-status");

  function inputsFor(q) {
    return form.querySelectorAll('input[name="' + q.key + '"]');
  }

  function readAnswers() {
    var a = {};
    P.QUESTIONS.forEach(function (q) {
      var vals = [];
      Array.prototype.forEach.call(inputsFor(q), function (el) { if (el.checked) { vals.push(el.value); } });
      a[q.key] = q.multi ? vals : (vals[0] || "");
    });
    return a;
  }

  function readUrl() {
    var a = {};
    var params;
    try { params = new URLSearchParams(window.location.search); } catch (e) { return a; }
    P.QUESTIONS.forEach(function (q) {
      var raw = params.get(q.key);
      if (!raw) { return; }
      var vals = raw.split(",").filter(function (v) { return q.options.indexOf(v) !== -1; });
      if (q.multi && q.exclusive && vals.indexOf(q.exclusive) !== -1) { vals = [q.exclusive]; }
      a[q.key] = q.multi ? vals : (vals[0] || "");
    });
    return a;
  }

  function applyAnswers(a) {
    P.QUESTIONS.forEach(function (q) {
      var vals = q.multi ? (a[q.key] || []) : [a[q.key]];
      Array.prototype.forEach.call(inputsFor(q), function (el) { el.checked = vals.indexOf(el.value) !== -1; });
    });
  }

  function buildQuery(a) {
    var params = new URLSearchParams();
    P.QUESTIONS.forEach(function (q) {
      var v = q.multi ? (a[q.key] || []).join(",") : a[q.key];
      if (v) { params.set(q.key, v); }
    });
    return params.toString();
  }

  function updateUrl(a) {
    if (!window.history || !window.history.replaceState) { return; }
    var qs = buildQuery(a);
    var url = window.location.pathname + (qs ? "?" + qs : "") + window.location.hash;
    try { window.history.replaceState(null, "", url); } catch (e) { /* ignore */ }
  }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) { n.className = cls; }
    if (text) { n.textContent = text; }
    return n;
  }

  function link(url, label) {
    var a = document.createElement("a");
    a.href = url;
    a.textContent = label;
    return a;
  }

  function render(a) {
    var r = P.recommend(a);
    var pick = C.PLATFORMS[r.pick];
    var runner = C.PLATFORMS[r.runner];
    result.textContent = "";

    var h = el("h3", "hp-result-title", "Your pick: " + pick.name);
    h.id = "hp-result-title";
    h.tabIndex = -1;
    result.appendChild(h);

    var seen = {};
    r.why.forEach(function (code) {
      var t = C.reasonText(code, r.pick);
      if (t && !seen[t]) { seen[t] = 1; result.appendChild(el("p", null, t)); }
    });

    var rc = el("div", "hp-runner");
    rc.appendChild(el("h4", null, "Runner-up: " + runner.name));
    rc.appendChild(el("p", null, C.runnerText(r.runner, r.pick)));
    result.appendChild(rc);

    var notes = r.notes.map(C.noteText).filter(Boolean);
    if (notes.length) {
      var ul = el("ul", "hp-notes");
      notes.forEach(function (t) { if (!seen[t]) { seen[t] = 1; ul.appendChild(el("li", null, t)); } });
      if (ul.childNodes.length) { result.appendChild(ul); }
    }

    var next = el("div", "hp-next");
    next.appendChild(el("h4", null, "Where to go next"));
    var nl = el("ul");
    function add(l) { var li = document.createElement("li"); li.appendChild(l); nl.appendChild(li); }
    add(link(pick.guide.url, pick.guide.label));
    if (pick.start) { add(link(pick.start.url, pick.start.label)); }
    if (runner.guide.url !== pick.guide.url) { add(link(runner.guide.url, runner.guide.runnerLabel || ("Runner-up: " + runner.guide.label))); }
    add(link("/getting-started/choose-the-right-platform.html", "Compare all platforms side by side"));
    add(link("/getting-started/choose-the-right-platform.html#run-a-one-room-trial", "Run a one-room trial before you commit"));
    add(link("/getting-started/starter-house-setup.html", "Starter house setup guide"));
    next.appendChild(nl);
    result.appendChild(next);

    var actions = el("div", "hp-actions");
    var share = el("button", "btn btn-secondary", "Copy link to this result");
    share.type = "button";
    share.addEventListener("click", function () {
      var url = window.location.href;
      var done = function () { shareStatus.textContent = "Link copied. Anyone who opens it sees this result."; };
      var fail = function () { shareStatus.textContent = "Copy the address from your browser to share this result."; };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(done, fail);
      } else { fail(); }
    });
    var again = el("button", "btn btn-secondary", "Start over");
    again.type = "button";
    again.addEventListener("click", function () {
      form.reset();
      result.hidden = true;
      result.textContent = "";
      shareStatus.textContent = "";
      updateUrl({});
      var first = form.querySelector("input");
      if (first) { first.focus(); }
    });
    actions.appendChild(share);
    actions.appendChild(again);
    result.appendChild(actions);
    result.hidden = false;
    return h;
  }

  function firstMissing(a) {
    for (var i = 0; i < P.QUESTIONS.length; i++) {
      var q = P.QUESTIONS[i];
      var v = a[q.key];
      if (q.multi ? !(v && v.length) : !v) { return q; }
    }
    return null;
  }

  function show(focusResult) {
    var a = readAnswers();
    var missing = firstMissing(a);
    if (missing) {
      var fs = document.getElementById("hp-q-" + missing.key);
      error.textContent = "Please answer every question to see your pick.";
      if (fs) {
        var legend = fs.querySelector("legend");
        if (legend) { error.textContent = "Please answer: " + legend.getAttribute("data-short"); }
        var input = fs.querySelector("input");
        if (input) { input.focus(); }
      }
      return;
    }
    error.textContent = "";
    updateUrl(a);
    var h = render(a);
    if (focusResult && h) { h.focus(); }
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    show(true);
  });

  // Exclusive options such as "Nothing yet" clear the other boxes, and vice versa.
  form.addEventListener("change", function (e) {
    var t = e.target;
    if (!t || t.type !== "checkbox") { return; }
    P.QUESTIONS.forEach(function (q) {
      if (!q.multi || q.key !== t.name || !q.exclusive) { return; }
      Array.prototype.forEach.call(inputsFor(q), function (el) {
        if (el === t) { return; }
        if (t.value === q.exclusive || el.value === q.exclusive) { el.checked = false; }
      });
    });
  });

  document.documentElement.classList.add("hp-js");

  var fromUrl = readUrl();
  if (P.complete(fromUrl)) {
    applyAnswers(fromUrl);
    render(fromUrl);
  } else {
    applyAnswers(fromUrl);
  }
})();
</script>
