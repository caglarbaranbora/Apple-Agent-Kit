# App Intents

Status: Approved
Version: 1.1.0

## Metadata

``` yaml
id: reference.apple.app-intents
artifact_type: reference
title: App Intents
version: 1.1.0
status: Approved
owner: Apple Agent Kit
summary: Reference index for Apple's App Intents documentation, scoped to this domain's v1.
domain: App Intents
last_updated: 2026-12-25
```

## Source

https://developer.apple.com/documentation/appintents
https://developer.apple.com/documentation/appintents/getting-started-with-the-app-intents-framework
https://developer.apple.com/documentation/appintents/appintent
https://developer.apple.com/documentation/appintents/adding-parameters-to-an-app-intent
https://developer.apple.com/documentation/appintents/intentparameter
https://developer.apple.com/documentation/appintents/appenum
https://developer.apple.com/documentation/appintents/parametersummary
https://developer.apple.com/documentation/appintents/defining-app-entities-for-your-custom-data-types
https://developer.apple.com/documentation/appintents/entity-queries
https://developer.apple.com/documentation/appintents/appentity
https://developer.apple.com/documentation/appintents/entityquery
https://developer.apple.com/documentation/appintents/entitystringquery
https://developer.apple.com/documentation/appintents/displayrepresentation
https://developer.apple.com/documentation/appintents/appshortcutsprovider
https://developer.apple.com/documentation/appintents/appshortcut
https://developer.apple.com/design/human-interface-guidelines/app-shortcuts
https://developer.apple.com/documentation/appintents/intentresult
https://developer.apple.com/documentation/appintents/returnsvalue
https://developer.apple.com/documentation/appintents/providesdialog
https://developer.apple.com/documentation/appintents/opensintent
https://developer.apple.com/documentation/appintents/liveactivityintent
https://developer.apple.com/documentation/appintents/siri-ai-developer-preview
https://developer.apple.com/documentation/appintents/bringing-custom-actions-and-content-to-siri
https://developer.apple.com/documentation/appintents/orchestrating-complex-actions-with-app-skills
https://developer.apple.com/documentation/appintents/toolintent
https://developer.apple.com/documentation/appintents/appintent(_:)
https://developer.apple.com/documentation/appintents/appintent(_:schema:)
https://developer.apple.com/documentation/appintents/app-schema-domains
https://developer.apple.com/documentation/appintents/generableentity
https://developer.apple.com/documentation/appintents/intentvisibility
https://developer.apple.com/documentation/appintents/verifying-your-app-intents-implementation
https://developer.apple.com/documentation/sirievaluations
https://developer.apple.com/documentation/sirievaluations/evaluating-your-apps-integration-with-siri

## Purpose

Reference index for Apple's App Intents documentation, scoped to this domain's v1: declaring an app-specific action by conforming to the `AppIntent` protocol (`static var title: LocalizedStringResource`, `static var description: IntentDescription?`, `func perform() async throws -> Self.PerformResult`); declaring its inputs with the `@Parameter` property wrapper (documented under the symbol name `IntentParameter`), including optional-vs-required parameters, `AppEnum`-conforming custom enums for closed sets of values, and `parameterSummary`/`ParameterSummary` for the Shortcuts-app editor row; exposing app data via `AppEntity` conformance, an `EntityQuery` (or `EntityStringQuery` for free-text search) assigned to `defaultQuery`, `DisplayRepresentation` for how an entity reads aloud or on-screen, and system-driven disambiguation when a query resolves to more than one match; publishing `AppShortcut`s through a single `AppShortcutsProvider` conformance's `appShortcuts` static property, phrase-authoring rules (each phrase must include `\(.applicationName)`), and `updateAppShortcutParameters()`; and the `IntentResult` result-builder surface (`ReturnsValue`, `ProvidesDialog`, `OpensIntent`) returned from `perform()`. Added 2026-12-25, for the Siri AI Developer Preview (iOS, iPadOS, macOS and visionOS 27.3): making custom intents and entities usable by Siri AI with `@AppIntent(.tool)`/`ToolIntent` and `@AppEntity(.generable)`/`GenerableEntity`, entity authentication and visibility, app skills, the effect on App Shortcuts, and which builds, devices and tests the preview supports. Apple says that this API may change; the pages were read on 2026-12-25.

Out of scope for v1: legacy `SiriKit` donation-based intents (`INIntent`, `NSUserActivity` donation); custom Siri vocabulary and `AppShortcutOptionsCollection`/negative-phrase authoring beyond basic phrase rules; Interactive Snippets and other visual intent-response UI customization beyond `ProvidesDialog`; Spotlight indexing/pinning of entities (`CSSearchableItem`, `IndexedEntity`); `LiveActivityIntent` as a distinct topic (it exists — an intent that starts, pauses, or modifies a Live Activity — but its specifics are deferred); the requirements of each app schema and card snippets; and wiring an already-authored `AppIntent` into a widget's `Button(intent:)`/`Toggle(_:isOn:intent:)`, or anything inside a widget extension's `TimelineProvider`/`Timeline`, both owned by the `widgetkit` domain (see `knowledge/widgetkit/widget-interactivity-and-deep-links.md`) — this domain only covers authoring the intent itself.

## Primary Topics

- App intent declaration and parameters
- App entities and queries
- App Shortcuts and Siri phrases
- Intent results and widget hookup
- Siri AI tool intents, generable entities and app skills
- Siri AI Developer Preview availability and verification

## Used By

- knowledge/app-intents/app-intent-declaration-and-parameters.md ([[knowledge/app-intents/app-intent-declaration-and-parameters]])
- knowledge/app-intents/app-entities-and-queries.md ([[knowledge/app-intents/app-entities-and-queries]])
- knowledge/app-intents/app-shortcuts-and-siri-phrases.md ([[knowledge/app-intents/app-shortcuts-and-siri-phrases]])
- knowledge/app-intents/intent-results-and-widget-hookup.md ([[knowledge/app-intents/intent-results-and-widget-hookup]])
- knowledge/app-intents/siri-ai-tool-intents.md ([[knowledge/app-intents/siri-ai-tool-intents]])
- knowledge/app-intents/siri-ai-preview-availability.md ([[knowledge/app-intents/siri-ai-preview-availability]])
