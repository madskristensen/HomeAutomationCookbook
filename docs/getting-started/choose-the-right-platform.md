---
layout: guide
redirect_from:
  - /getting-started/platforms/index.html
title: "Home automation platforms: how to choose the right one"
description: Compare home automation platforms and pick one you will maintain. Honest notes from years of Alexa, SmartThings, and Hubitat, plus how Home Assistant compares.
last_modified_at: 2026-12-07
image: /assets/img/social/platforms-overview.png
---

# Choose the platform you will actually maintain

{% include content-hero.html src="/assets/img/social/platforms-overview.svg" alt="Choose a home automation platform you will be comfortable maintaining" %}

Choose for the person who will troubleshoot the house at night, not for the longest feature list.

I started with Alexa smart bulbs, expanded into Zigbee switches through an Echo with a built-in hub, moved to SmartThings for broader device and Z-Wave support, and rebuilt on Hubitat during a whole-house remodel. I now prefer Hubitat because it is fast and managed while webCoRE, community drivers, and custom coding are available when I need them. I have not personally run Home Assistant, so I describe its technical fit rather than presenting a hands-on review.

The platform is successful when it helps you build useful routines and then fades into the background. It should increase what you feel able to automate, not make the household dependent on one expert.

## The short answer

| Platform | Good fit when | Main tradeoff | My experience |
|---|---|---|---|
| Amazon Alexa | You want voice control and simple routines with a low learning curve. | It is better as an optional voice layer than the foundation for core local automations. | Personally used. |
| SmartThings | You want broader device and routine support without becoming deeply technical. | Detailed control and local behavior vary by device and rule. | Personally used. |
| Hubitat | You want a managed hub, local rules for supported devices, and room to write detailed logic or code. | The deeper tools still require careful setup and testing. | Current platform and my preference. |
| Home Assistant | You are technically confident and want maximum flexibility over hardware, integrations, dashboards, and maintenance. | You own more architecture, update, backup, radio, and remote-access decisions. | Not personally used. Technical-fit comparison only. |

Read the detailed guides for [Amazon Alexa](/platforms/alexa.html), [SmartThings](/platforms/smartthings.html), [Hubitat](/platforms/hubitat.html), and [Home Assistant](/platforms/home-assistant.html) after using this table to narrow the choice.

Want a quicker route? Answer 7 short questions in the [hub picker quiz](/getting-started/hub-picker.html) and get one pick with a plain reason and a runner-up.

## Amazon Alexa

Alexa was my starting point. Smart bulbs made it easy to begin, and an Echo with a built-in Zigbee hub let me expand into light switches. It worked well until I needed simple conditional logic and support for device types its routines did not expose.

Choose it when:

- Voice is the main interaction.
- The rules are simple and reversible.
- You are comfortable verifying cloud and internet dependencies for each device.

Do not make voice the only way to operate lights, locks, thermostats, or other ordinary controls.

## SmartThings

SmartThings was my step up from Alexa. Its broader device and protocol support, including Z-Wave, let me build my first large smart home. Once my installation grew beyond 100 devices, it became noticeably slower, and I still encountered limits in advanced routines. The later driver-model transition also left gaps for devices I depended on. Those were conditions in my installation at that time, so verify the current platform rather than assuming they apply universally.

Choose it when:

- You want an approachable app and routine builder.
- Your exact devices are on the current compatibility path.
- You are willing to test which rules and devices continue locally.

Do not assume every supported device or routine has the same local behavior.

## Hubitat

Hubitat is the balance I prefer. It is a small dedicated hub that feels managed during normal use, stays fast in my home, and has extensive community-driver support. I use webCoRE for advanced rules and can write a custom driver when the house needs something unusual. AI coding tools have made that easier, though every driver still needs careful testing.

Choose it when:

- You are semi-technical and willing to understand triggers, states, and failure behavior.
- Local execution matters for supported devices and rules.
- You want built-in Zigbee and Z-Wave radios in a dedicated hub.
- You value depth without wanting to assemble every part of the platform yourself.

Complexity is still complexity. A detailed webCoRE piston, Rule Machine rule, or custom driver needs documentation and family testing.

## Home Assistant

Home Assistant appears to fit technically confident people who want broad flexibility and are comfortable making more system decisions. Its broad device and integration support is what made me curious about it. I have not moved because Hubitat fully meets my needs, and my older impression of more manual setup and YAML work may no longer reflect the current experience. Verify current requirements and behavior in its official documentation and community.

Consider it when:

- You want control over hardware, radios, integrations, dashboards, backups, and system design.
- You are comfortable maintaining that environment.
- Its exact integrations support the devices and local behavior you need.

Do not choose it only because it can do more. Choose it if you also want to own more.

## Hubitat or Home Assistant?

Both can support serious local automations. The practical difference is how much of the system you want to assemble and maintain yourself.

Hubitat is the middle ground I prefer. It is a purpose-built appliance with approachable built-in tools, while webCoRE, Rule Machine, custom apps, and drivers provide a path into detailed logic and code. Home Assistant offers a higher customization ceiling and exceptionally broad integrations, but hardware choices, integrations, updates, backups, radios, dashboards, and remote access can all become part of maintaining the system.

If Hubitat provides the control you need, it is likely easier to live with day to day. If building and owning every layer is part of the appeal, Home Assistant may be the better technical fit. I have not personally operated Home Assistant, so verify its current requirements in the official documentation before deciding.

## Daily life matters more than the feature ceiling

Kids, guests, and other family members should still use normal switches and controls. They should not need to know which platform runs the house.

Whichever platform you choose:

- Keep physical controls working.
- Put shared automations behind plain household modes such as Home, Away, Guest, and Night.
- Use dashboards for visibility, not as the only way to operate a room.
- Make backups before major changes.
- Document automations that affect safety, access, or climate.
- Prefer understandable rules over clever chains of dependencies.

A system with a higher technical ceiling is not better if only one person can keep it running.

## Platforms not compared here

This is not a ranking of every ecosystem. I have not personally used Apple Home or Google Home as the automation platform for my house, so I do not make detailed firsthand claims about them here. If one is on your shortlist, verify it against the same household test below.

## Run a one-room trial

Before moving the house:

1. Pair one representative sensor and one controllable device.
2. Build one useful local rule with a manual override.
3. Confirm what happens when the sensor is unavailable.
4. Restart the hub and devices.
5. Disconnect the internet.
6. Check backup and restore.
7. Let another household member use the room without instruction.
8. Confirm the platform still feels maintainable after the novelty wears off.

Before committing to a platform, answer these questions:

1. Who will troubleshoot an automation when it fails at night?
2. Do they want an appliance or another technical system to maintain?
3. Which radios, devices, and integrations must work?
4. How will the system be backed up and restored?
5. What still works if the internet is unavailable?
6. Can the family use lights, locks, and climate controls without opening an app?

## Matter and Thread

Treat Matter and Thread as compatibility details, not a substitute for platform evaluation. Verify the exact device type, feature set, controller, border router, ecosystem sharing behavior, and update path. A logo alone does not prove the recipe will work as expected.

To see which hubs, speakers, and displays are Matter controllers or Thread border routers, check the [Matter and Thread compatibility tracker](/articles/matter-thread-compatibility-tracker.html).

## My decision

Hubitat fits me because I am technical and like having webCoRE, community drivers, and coding available, but I do not want daily home management to feel like maintaining a custom software project. SharpTools.io dashboards on wall-mounted tablets provide visible controls around the house without replacing physical switches. That balance matters more to me than winning a feature comparison.

Your answer may differ. The right platform is the one your household can operate and you are willing to maintain.

## Next steps

- [Choose devices and see products I have used](/getting-started/device-guide.html)
- [Browse platform-neutral recipes](/automation/)

{% include page-navigation.html
  left_url="/getting-started/"
  left_label="Back to getting started"
  right_url="/getting-started/device-guide.html"
  right_label="Choose devices"
%}
