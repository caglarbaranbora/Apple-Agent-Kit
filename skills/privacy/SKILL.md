---
name: privacy
description: Privacy manifest rules. Use when writing PrivacyInfo.xcprivacy, declaring required reason APIs, collected data types or tracking domains, or checking third-party SDK manifests and signatures.
id: skill.privacy.foundations
title: Privacy — Foundations
version: 1.0.1
status: Approved
artifact_type: skill
domain: Privacy
routes: [knowledge.privacy.manifest-file-structure-and-scope, knowledge.privacy.required-reason-api-declarations, knowledge.privacy.collected-data-types-declaration, knowledge.privacy.tracking-domains-and-third-party-sdk-signatures]
related: [knowledge.human-interface-guidelines.privacy, knowledge.app-store-review-guidelines.privacy-manifest, knowledge.app-store-review-guidelines.privacy-nutrition-label]
last_updated: 2026-12-24
---

# Privacy — Foundations Skill

## Purpose

Route Privacy Manifest (`PrivacyInfo.xcprivacy`) implementation tasks
to the minimum required Privacy Knowledge Contracts. v1 scope is the
manifest file's structure and schema mechanics — how to write it
correctly the first time — not App Store review consequences, not
permission-UI design, not Info.plist strings, not credential storage.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/privacy/`, from this file's directory.

-   File placement, bundling per product type, or per-target/framework/xcframework manifest requirements -> manifest-file-structure-and-scope.md
-   `NSPrivacyAccessedAPITypes`/`NSPrivacyAccessedAPITypeReasons`, required-reason API categories or justification codes -> required-reason-api-declarations.md
-   `NSPrivacyCollectedDataTypes` entries, `NSPrivacyCollectedDataType`/`NSPrivacyCollectedDataTypePurposes` values -> collected-data-types-declaration.md
-   `NSPrivacyTracking`/`NSPrivacyTrackingDomains`, or third-party SDK manifest-and-signature coverage -> tracking-domains-and-third-party-sdk-signatures.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge
Contract in knowledge/privacy/ — do not guess or fall back to general
knowledge, especially for specific enum values or reason codes, since
Apple has changed this list before.

-   App Store Connect "App Privacy" nutrition-label questionnaire — owned by
    `app-store-review-guidelines`
-   Permission-request UI/consent-flow design, purpose-string wording — owned by
    `human-interface-guidelines`
-   `Info.plist` runtime usage-string keys — owned by `app-store-review-guidelines`
-   Keychain/credential storage — owned by `security`
