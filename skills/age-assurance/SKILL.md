---
name: age-assurance
description: Age assurance rules. Use when requesting an age range with Declared Age Range (requestAgeRange, AgeRangeService), or handling a PermissionKit significant update, parental consent, or RESCIND_CONSENT.
id: skill.age-assurance.foundations
title: Age Assurance — Foundations
version: 1.1.0
status: Approved
artifact_type: skill
domain: Age Assurance
routes: [knowledge.age-assurance.age-range-request, knowledge.age-assurance.age-range-declaration, knowledge.age-assurance.regional-obligations, knowledge.age-assurance.significant-update-consent, knowledge.age-assurance.in-person-approval-and-results, knowledge.age-assurance.consent-revocation-and-testing]
related: [skill.app-store-review-guidelines.submission, skill.storekit.foundations]
last_updated: 2026-12-25
---

# Age Assurance — Foundations Skill

## Purpose

Route age assurance implementation tasks to the minimum required Age Assurance
Knowledge Contracts. v1 scope is the Declared Age Range API, PermissionKit's
significant app update topic, the consent withdrawal notification, and Sandbox
testing. It gives implementation rules, not legal advice.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/age-assurance/`, from this file's directory.

-   Requesting an age range, choosing age gates, reading lowerBound or upperBound, handling a declined request -> age-range-request.md
-   Reading ageRangeDeclaration, handling confirmed or the deprecated cases (paymentChecked, governmentIDChecked) -> age-range-declaration.md
-   Finding out whether a person or region needs age features, Texas or California, macOS, version requirements -> regional-obligations.md
-   Shipping a significant app change, asking a parent for consent, showing an adult acknowledgment -> significant-update-consent.md
-   Approving on the child's own device (approveInPerson, Screen Time passcode), choosing a PermissionFlow, reading a PermissionResult -> in-person-approval-and-results.md
-   Handling RESCIND_CONSENT, testing age scenarios or revocation in Sandbox -> consent-revocation-and-testing.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge Contract in
knowledge/age-assurance/ — do not guess or fall back to general knowledge.

-   PermissionKit communication topics and CommunicationLimits — Deferred
-   Screen Time frameworks and SensitiveContentAnalysis — Deferred
-   StoreKit's age rating change APIs (ageRatingCode) — Deferred
-   Interpreting a law, or deciding whether an app complies with one — Excluded; Apple refers developers to their legal counsel
-   App Store Connect age rating questionnaire — owned by `app-store-review-guidelines`
