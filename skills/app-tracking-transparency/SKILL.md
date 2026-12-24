---
name: app-tracking-transparency
description: App Tracking Transparency rules. Use when asking for tracking permission with ATTrackingManager, reading the IDFA (advertisingIdentifier), or writing NSUserTrackingUsageDescription.
id: skill.app-tracking-transparency.foundations
title: App Tracking Transparency — Foundations
version: 1.0.1
status: Approved
artifact_type: skill
domain: App Tracking Transparency
routes: [knowledge.app-tracking-transparency.authorization-request, knowledge.app-tracking-transparency.status-and-idfa-access, knowledge.app-tracking-transparency.usage-string-and-info-plist]
related: []
last_updated: 2026-12-24
---

# App Tracking Transparency — Foundations Skill

## Purpose

Route App Tracking Transparency / IDFA implementation tasks to the
minimum required App Tracking Transparency Knowledge Contracts. v1 scope
is the iOS/iPadOS AppTrackingTransparency and AdSupport framework API —
no tvOS-specific behavior, no SKAdNetwork, no AdServices attribution.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/app-tracking-transparency/`, from this file's directory.

-   Calling requestTrackingAuthorization or handling its call mechanics -> authorization-request.md
-   Checking trackingAuthorizationStatus or reading advertisingIdentifier -> status-and-idfa-access.md
-   Writing NSUserTrackingUsageDescription -> usage-string-and-info-plist.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge
Contract in knowledge/app-tracking-transparency/ — do not guess or fall
back to general knowledge.

-   tvOS-specific App Tracking Transparency behavior — Deferred
-   SKAdNetwork and AdServices attribution — Deferred
-   Pre-permission screen design, request-timing UX — owned by `human-interface-guidelines`
