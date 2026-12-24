---
name: accessibility
description: Accessibility API rules for SwiftUI and UIKit. Use when adding VoiceOver labels, traits, custom actions, focus, announcements, Dynamic Type or Reduce Motion (accessibilityLabel, ScaledMetric), or testing accessibility.
id: skill.accessibility.foundations
title: Accessibility — Foundations
version: 1.0.1
status: Approved
artifact_type: skill
domain: Accessibility
routes: [knowledge.accessibility.accessibility-labels, knowledge.accessibility.accessibility-traits, knowledge.accessibility.accessibility-value-and-hint, knowledge.accessibility.custom-accessibility-actions, knowledge.accessibility.accessibility-element-grouping, knowledge.accessibility.voiceover-navigation-order, knowledge.accessibility.dynamic-type-api, knowledge.accessibility.reduce-motion, knowledge.accessibility.reduce-transparency-increase-contrast, knowledge.accessibility.full-keyboard-access-and-focus, knowledge.accessibility.accessibility-hidden-decorative, knowledge.accessibility.accessibility-audits-testing, knowledge.accessibility.accessibility-announcements]
related:
  - skill.human-interface-guidelines.foundations
  - skill.swiftui.foundations
last_updated: 2026-12-24
---

# Accessibility — Foundations Skill

## Purpose

Route Accessibility API implementation tasks to the minimum required
Accessibility Knowledge Contracts, across both SwiftUI and UIKit.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/accessibility/`, from this file's directory.

-   Labeling & description -> accessibility-labels.md, accessibility-traits.md, accessibility-value-and-hint.md
-   Interaction -> custom-accessibility-actions.md, full-keyboard-access-and-focus.md
-   Structure & navigation -> accessibility-element-grouping.md, voiceover-navigation-order.md, accessibility-hidden-decorative.md
-   User preferences -> dynamic-type-api.md, reduce-motion.md, reduce-transparency-increase-contrast.md
-   Announcing an event or validation result that no element carries;
    announcement priority -> accessibility-announcements.md
-   Verification -> accessibility-audits-testing.md

Never load more than the contracts relevant to the specific question.
For the underlying design requirement (why a 4.5:1 contrast ratio, why
text must scale to 200%, why color can't be the only differentiator),
route to `skill.human-interface-guidelines.foundations` instead. For
SwiftUI view/state/navigation questions unrelated to accessibility,
route to `skill.swiftui.foundations` instead.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge
Contract in knowledge/accessibility/ — do not guess or fall back to
general knowledge.

-   Design-level accessibility guidance — owned by `human-interface-guidelines`
-   XCTest/Swift Testing conventions beyond accessibility audits — owned by `testing`
-   `AccessibilityNotification.LayoutChanged`/`.PageScrolled`, and
    `.ScreenChanged` posted without moving focus — Deferred
