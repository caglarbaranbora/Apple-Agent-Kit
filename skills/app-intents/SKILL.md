---
name: app-intents
description: App Intents rules. Use when exposing app actions or content to Siri, Siri AI, Shortcuts, Spotlight or widgets with AppIntent, @Parameter, AppEntity, EntityQuery, AppShortcutsProvider, ToolIntent or IntentResult.
id: skill.app-intents.foundations
title: App Intents — Foundations
version: 1.1.0
status: Approved
artifact_type: skill
domain: App Intents
routes: [knowledge.app-intents.app-intent-declaration-and-parameters, knowledge.app-intents.app-entities-and-queries, knowledge.app-intents.app-shortcuts-and-siri-phrases, knowledge.app-intents.intent-results-and-widget-hookup, knowledge.app-intents.siri-ai-tool-intents, knowledge.app-intents.siri-ai-preview-availability]
related: [knowledge.widgetkit.widget-interactivity-and-deep-links]
last_updated: 2026-12-25
---

# App Intents — Foundations Skill

## Purpose

Route App Intents implementation tasks to the minimum required App
Intents Knowledge Contracts. v1 scope is authoring an `AppIntent` itself
-- its declaration, parameters, entities, Siri Shortcuts surface, result,
and use as a tool by Siri AI (27.3 Developer Preview) -- not legacy
`SiriKit`, not custom Siri vocabulary beyond basic phrase rules, not
Interactive Snippets, not Spotlight indexing of entities, and not
`LiveActivityIntent` specifics.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/app-intents/`, from this file's directory.

-   Conforming to `AppIntent`; declaring `title`/`description`/`perform()`; declaring inputs with `@Parameter`/`IntentParameter`; restricting a parameter with an `AppEnum`; or implementing `parameterSummary`/`ParameterSummary` -> app-intent-declaration-and-parameters.md
-   Conforming to `AppEntity`; providing an `EntityQuery`/`EntityStringQuery` and assigning `defaultQuery`; implementing `displayRepresentation`; or reasoning about disambiguation when a query returns multiple matches -> app-entities-and-queries.md
-   Conforming to `AppShortcutsProvider`; building an `AppShortcut` (`shortTitle`, `systemImageName`); authoring Siri phrases (`\(.applicationName)`); or calling `updateAppShortcutParameters()` -> app-shortcuts-and-siri-phrases.md
-   Returning `IntentResult` from `perform()`; composing `ReturnsValue`/`ProvidesDialog`/`OpensIntent`; or authoring the `perform()` body of an intent destined for a widget's `Button(intent:)`/`Toggle(_:isOn:intent:)` -> intent-results-and-widget-hookup.md
-   Letting Siri AI perform a custom action that fits no app schema: `@AppIntent(.tool)`, `ToolIntent`, `@AppEntity(.generable)`, `GenerableEntity`, `IntentVisibility`, entity `authenticationPolicy`, app skills (`Skills.skillsbundle`); or App Shortcuts phrases that stopped working in Siri after a tool intent was added -> siri-ai-tool-intents.md
-   Whether Siri AI preview code can ship in an App Store or TestFlight build, who can use it, device and region requirements, or testing it with Siri Integration Advisor or Siri Evaluations -> siri-ai-preview-availability.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge
Contract in knowledge/app-intents/ — do not guess or fall back to
general knowledge. Legacy `SiriKit` donation-based intents (`INIntent`,
`NSUserActivity` donation) are out of scope entirely -- superseded by
App Intents, not planned as a separate domain; report that explicitly.
Custom Siri vocabulary/`AppShortcutOptionsCollection` beyond basic
phrase authoring, the requirements of each app schema
(`@AppIntent(schema:)`), Interactive Snippets, card snippets and other
visual intent-response UI beyond `ProvidesDialog`, Spotlight indexing of
entities, and `LiveActivityIntent`'s specifics are deferred, not yet built (see
docs/architecture/domain-map.md). Wiring an already-authored `AppIntent`
into a widget's `Button(intent:)`/`Toggle(_:isOn:intent:)`, or anything
inside a widget extension's `TimelineProvider`/`Timeline`, is owned by
the `widgetkit` domain (`knowledge.widgetkit.widget-interactivity-and-deep-links`)
-- this Skill only routes to authoring the intent itself: its
declaration, parameters, entities, Shortcuts surface, and result.
