---
name: app-store-review-guidelines
description: App Review compliance. Use when preparing a submission or fixing a rejection, including in-app purchase and external payment links, privacy manifest and labels, demo account, user-generated content, metadata.
id: skill.app-store-review-guidelines.submission
title: App Store Review Guidelines — Submission Compliance
version: 1.2.0
status: Approved
artifact_type: skill
domain: App Store Review Guidelines
routes: [knowledge.app-store-review-guidelines.app-completeness, knowledge.app-store-review-guidelines.demo-account, knowledge.app-store-review-guidelines.screenshots-accuracy, knowledge.app-store-review-guidelines.description-accuracy, knowledge.app-store-review-guidelines.digital-goods-iap, knowledge.app-store-review-guidelines.external-payment-links, knowledge.app-store-review-guidelines.restore-purchases, knowledge.app-store-review-guidelines.minimum-functionality, knowledge.app-store-review-guidelines.spam-duplicate-apps, knowledge.app-store-review-guidelines.permission-usage-strings, knowledge.app-store-review-guidelines.privacy-manifest, knowledge.app-store-review-guidelines.privacy-nutrition-label, knowledge.app-store-review-guidelines.user-generated-content-moderation, knowledge.app-store-review-guidelines.developer-contact-information, knowledge.app-store-review-guidelines.data-security, knowledge.app-store-review-guidelines.copycat-and-impersonation, knowledge.app-store-review-guidelines.login-services-equivalent-option, knowledge.app-store-review-guidelines.third-party-content-licensing, knowledge.app-store-review-guidelines.apple-trademarks-and-product-confusion, knowledge.app-store-review-guidelines.review-prompt-api, knowledge.app-store-review-guidelines.metadata-age-rating, knowledge.app-store-review-guidelines.age-rating-questionnaire, knowledge.app-store-review-guidelines.other-platform-references]
related:
  - skill.authenticationservices.foundations
  - skill.human-interface-guidelines.foundations
last_updated: 2026-12-24
---

# App Store Review Guidelines — Submission Compliance Skill

## Purpose

Route App Store submission-compliance tasks to the minimum required
App Store Review Guidelines Knowledge Contracts.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/app-store-review-guidelines/`, from this file's directory.

-   Submission completeness -> app-completeness.md, demo-account.md
-   Metadata accuracy -> screenshots-accuracy.md (2.3.3 majority in use, 2.3.4), description-accuracy.md (2.3.1, 2.3.7, hidden features 2.5.19), metadata-age-rating.md (2.3.8), other-platform-references.md (2.3.10)
-   Age rating questionnaire -> age-rating-questionnaire.md (2.3.6 — Shared Location, Dating and Relationships declarations)
-   In-app purchase -> digital-goods-iap.md, external-payment-links.md (3.1.1(a), by storefront), restore-purchases.md
-   App value & originality -> minimum-functionality.md, spam-duplicate-apps.md
-   Privacy compliance -> permission-usage-strings.md, privacy-manifest.md, privacy-nutrition-label.md
-   Safety -> user-generated-content-moderation.md (1.2 — filter, report, block, contact, remediate; AI content creation apps), developer-contact-information.md (1.5), data-security.md (1.6)
-   Originality & sign-in -> copycat-and-impersonation.md (4.1), login-services-equivalent-option.md (4.8)
-   Intellectual property -> third-party-content-licensing.md (5.2.1-5.2.3), apple-trademarks-and-product-confusion.md (5.2.4, 5.2.5)
-   Ratings -> review-prompt-api.md (5.6.1, 5.6.3)

Never load more than the contracts relevant to the specific question.
For implementing Sign in with Apple once 4.8 requires it, route to
`skill.authenticationservices.foundations`; for sign-in screen layout, to
`skill.human-interface-guidelines.foundations`.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge
Contract in knowledge/app-store-review-guidelines/ — do not guess or
fall back to general knowledge.

-   Safety 1.1 (objectionable content) and 1.2.1 (creator age restriction);
    Design 4.6, which Apple's own text marks "Intentionally omitted"; Legal
    5.6.2 and 5.6.4, which govern developer conduct rather than the app —
    Excluded
-   Safety 1.3 (Kids), 1.4 (physical harm), 1.7; Design 4.4 (extensions), 4.5
    (Apple sites and services), 4.7 (mini apps and emulators); Legal 5.3, 5.4,
    5.5 — Deferred, scheduled at Tier 3; these are vertical, not the
    near-universal surface Tier 1 covers
-   Design 4.0 as design guidance — owned by `human-interface-guidelines`
-   Screenshot, app preview and creative asset specifications and design — owned by `app-store-product-page`
