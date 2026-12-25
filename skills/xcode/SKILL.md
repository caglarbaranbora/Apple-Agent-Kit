---
name: xcode
description: Xcode rules. Use when changing build configurations, .xcconfig, schemes, targets, code signing, entitlements, archives, exports, test plans, coverage or localizations, or moving users to a new app with a new bundle ID.
id: skill.xcode.foundations
title: Xcode — Foundations
version: 1.1.0
status: Approved
artifact_type: skill
domain: Xcode
routes: [knowledge.xcode.build-configurations, knowledge.xcode.xcconfig-files, knowledge.xcode.schemes-and-targets, knowledge.xcode.automatic-signing, knowledge.xcode.manual-signing-provisioning-profiles, knowledge.xcode.entitlements-capabilities, knowledge.xcode.app-replacement, knowledge.xcode.archive-process, knowledge.xcode.export-options, knowledge.xcode.test-plans, knowledge.xcode.code-coverage, knowledge.xcode.project-localizations, knowledge.xcode.localization-export-import]
related: []
last_updated: 2026-12-25
---

# Xcode — Foundations Skill

## Purpose

Route Xcode project-configuration implementation tasks to the minimum
required Xcode Knowledge Contracts. Scope is Xcode GUI/project-file
configuration only — no `xcodebuild` CLI, no CI signing automation
(fastlane, `match`), no Swift Package Manager build configuration.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/xcode/`, from this file's directory.

-   Build configuration -> build-configurations.md, xcconfig-files.md, schemes-and-targets.md
-   Signing -> automatic-signing.md, manual-signing-provisioning-profiles.md, entitlements-capabilities.md
-   App Replacement (move users, data and settings from an old app to a new app with a new bundle ID; `superseded-application-identifiers`) -> app-replacement.md
-   Archive & distribution -> archive-process.md, export-options.md
-   Test plans & coverage -> test-plans.md, code-coverage.md
-   Project localization -> project-localizations.md, localization-export-import.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge
Contract in knowledge/xcode/ — do not guess or fall back to general
knowledge.

-   `xcodebuild` CLI usage — Excluded
-   CI signing automation (fastlane, `match`) — Excluded
-   Swift Package Manager build configuration — Excluded
-   macOS-specific signing and notarization — Excluded; the kit's platform scope is iOS
-   Xcode Cloud — Deferred
-   Writing the tests a test plan selects — owned by `testing`
-   String Catalogs, the localizable-string APIs, plural variation, and `Locale` resolution — owned by `localization`
