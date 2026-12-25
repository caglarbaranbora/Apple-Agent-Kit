# Siri AI Preview Availability

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.app-intents.siri-ai-preview-availability
artifact_type: knowledge
title: Siri AI Preview Availability
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines what the Siri AI Developer Preview means for distribution - which builds, systems and devices run it, what App Store and external TestFlight users get, that the code may ship there, the missing Beta label, and how to verify an integration with Siri Integration Advisor, Siri Evaluations and a device.
domain: App Intents
tags:
  - app-intents
  - siri-ai
  - developer-preview
  - testflight
  - siri-evaluations
references:
  - https://developer.apple.com/documentation/appintents/siri-ai-developer-preview
  - https://developer.apple.com/documentation/appintents/bringing-custom-actions-and-content-to-siri
  - https://developer.apple.com/documentation/appintents/orchestrating-complex-actions-with-app-skills
  - https://developer.apple.com/documentation/appintents/verifying-your-app-intents-implementation
  - https://developer.apple.com/documentation/sirievaluations
  - https://developer.apple.com/documentation/sirievaluations/evaluating-your-apps-integration-with-siri
depends_on: []
related:
  - knowledge.app-intents.siri-ai-tool-intents
  - knowledge.app-intents.app-shortcuts-and-siri-phrases
last_updated: 2026-12-25
```

## Intent

This contract defines what an AI coding agent may promise about custom actions and content in Siri AI: who can use them, in which builds, and how to verify them. This is a Developer Preview that may change. Everything here is what Apple's pages said when they were read on 2026-12-25; an agent working later MUST read the first cited page again before repeating it.

## Scope

### Included

-   Builds, systems, devices and regions where the preview works
-   What App Store customers and external TestFlight testers get
-   Shipping code that uses the preview API, and its missing Beta label
-   Siri Integration Advisor, Siri Evaluations and manual tests on a device

### Excluded

-   Writing the tool intents, entities and app skills — see `siri-ai-tool-intents`
-   App Shortcuts, which work without the preview — see `app-shortcuts-and-siri-phrases`
-   Adding testers and uploading builds in App Store Connect

## Rules

### Rule 1

Agents MUST state that custom actions and content work in Siri AI only in two kinds of build. Per Apple's documentation, the preview is available for an app when the developer does either of these:

-   "Build your app with Xcode, sign it with a development profile, and run it on the device."
-   "Distribute your app to internal testers in TestFlight."

### Rule 2

Agents MUST NOT promise the actions to App Store customers or external testers. Per Apple's documentation, "If you distribute your app to external testers in TestFlight or publish it on the App Store, the Developer Preview functionality is unavailable for your app. In those cases, Siri AI understands only actions and content that fit system-defined app schema domains." Release notes, App Store text and in-app tips MUST NOT say that customers can use the custom actions through Siri AI. A phrase of an App Shortcut that the app ships may still be advertised. No entitlement or setting that lifts this limit appears on the cited pages.

### Rule 3

Agents MUST NOT remove preview code from an App Store build only because it is a preview. Per Apple's documentation, "you can include code that supports the Developer Preview in builds you distribute to external testers in TestFlight or publish on the App Store." There, "the system ignores this API and any other API you use to bring custom actions and content to Siri AI. In that case, Siri AI works with your app as it does outside the Developer Preview." An app that supports systems earlier than 27.3 still needs availability annotations to compile.

### Rule 4

Agents MUST NOT read the missing Beta label as a sign that the API is final. Per Apple's documentation, "starting with Xcode 27.3, the App Intents API you use to bring custom actions and content to Siri AI doesn't have a Beta label in Xcode, autocomplete suggestions, or developer documentation", and "During the Siri AI Developer Preview, the App Intents API and Siri functionality may change." Agents MUST say so whenever they recommend shipping this code, and SHOULD check it again with each new Xcode version.

### Rule 5

Agents MUST check the test device before they debug the code. Per Apple's documentation, testing "requires iOS, iPadOS, macOS, or visionOS 27.3 or later, on a device that supports Apple Intelligence, in a region where Apple Intelligence and Siri AI are available."

### Rule 6

Agents MUST give customers another way to the action while the preview lasts. An app schema that supports Siri also works in App Store builds (Rule 2). Where no schema fits, keep the App Shortcuts and the control in the app's own interface.

### Rule 7

Agents MUST verify the integration with all of these, and MUST NOT report that Siri performs an action because the project compiles:

-   Test the intents themselves with App Intents Testing and in the Shortcuts app, and search for the entities in Spotlight.
-   Read the Siri Integration Advisor in Xcode, which "provides feedback and suggestions that help you improve your App Intents implementation to enable Siri to perform your app's custom actions and handle its custom data."
-   Ask Siri on a device, "not in the Simulator". With the app in the background, name the app in the request: "While your app is in the background, requests need to mention your app."
-   Script the important requests with the Siri Evaluations framework. "Siri evaluations run only in a UI testing target" and "don't run in Simulator; you need a physical device with Siri turned on and fully set up." Run a set more than once, because "Siri's responses can vary between runs".

### Rule 8

Agents MUST use fictional data on a dedicated test device for Siri Evaluations. Per Apple's documentation, "Siri performs your intents during an evaluation the same way it does when a person asks, so use a dedicated test device and fictional test data."

## Compliant Example

A shopping app has the custom action "Add to Cart" as a tool intent, and the team asks whether to release it.

-   ✓ "You can submit the build with this code. App Store customers cannot use the action through Siri AI yet: the system ignores the preview API there. Your internal TestFlight testers can use it now." (Rules 1, 2, 3)
-   ✓ "Keep the App Shortcuts and the button in the app, so customers have the action today." (Rule 6)
-   ✓ "This is a Developer Preview and may change, although Xcode shows no Beta label. I read Apple's page on 2026-12-25; check it again before the release." (Rule 4)
-   ✓ "I compiled it. I have not asked Siri on a device, so that test is still open." (Rule 7)

## Non-Compliant Example

-   ✗ "Remove the tool intents, or App Review will reject the build." Apple allows the code in App Store builds. (Rule 3)
-   ✗ "What's New: ask Siri to add shoes to your cart!" in an App Store release. Customers cannot do this, unless it is a phrase of a shipped App Shortcut. (Rule 2)
-   ✗ "It works for our internal testers, so the external group will see it too." External testers do not get the preview. (Rules 1, 2)
-   ✗ "There is no Beta label, so the API is stable." (Rule 4)
-   ✗ Running Siri Evaluations in the Simulator, or on a personal phone with real data. (Rules 7, 8)

## Dependencies

None. This contract stands alone: a question about shipping or testing the preview does not need the rules for writing a tool intent.

## References

-   [Apple Developer — Siri AI Developer Preview](https://developer.apple.com/documentation/appintents/siri-ai-developer-preview)
-   [Apple Developer — Bringing custom actions and content to Siri](https://developer.apple.com/documentation/appintents/bringing-custom-actions-and-content-to-siri)
-   [Apple Developer — Orchestrating complex actions with app skills](https://developer.apple.com/documentation/appintents/orchestrating-complex-actions-with-app-skills)
-   [Apple Developer — Verifying your App Intents implementation](https://developer.apple.com/documentation/appintents/verifying-your-app-intents-implementation)
-   [Apple Developer — Siri Evaluations](https://developer.apple.com/documentation/sirievaluations)
-   [Apple Developer — Evaluating your app's integration with Siri](https://developer.apple.com/documentation/sirievaluations/evaluating-your-apps-integration-with-siri)
