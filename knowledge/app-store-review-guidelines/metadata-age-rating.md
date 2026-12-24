# Metadata Age Rating

Status: Approved Version: 1.1.0

## Metadata

``` yaml
id: knowledge.app-store-review-guidelines.metadata-age-rating
artifact_type: knowledge
title: Metadata Age Rating
version: 1.1.0
status: Approved
owner: Apple Agent Kit
summary: Defines guideline 2.3.8 -- app and in-app purchase icons, screenshots, and previews must suit a 4+ audience whatever the app's rating, violent games choose non-graphic images and terms like "For Kids" and "For Children" are reserved for the Kids Category.
domain: App Store Review Guidelines
tags:
  - app-store-review-guidelines
  - metadata
  - age-rating
references:
  - https://developer.apple.com/app-store/review/guidelines/#2.3.8
depends_on: []
related:
  - knowledge.app-store-review-guidelines.screenshots-accuracy
  - knowledge.app-store-review-guidelines.age-rating-questionnaire
  - knowledge.app-store-product-page.asset-content-restrictions
last_updated: 2026-12-24
```

## Intent

This contract defines guideline 2.3.8: App Store metadata is seen by every
audience, so its imagery is held to a 4+ rating even when the app is not.

## Scope

### Included

-   4+ suitability of app and in-app purchase icons, screenshots, previews
-   Violent games' metadata imagery
-   Terms like "For Kids" and "For Children"

### Excluded

-   Creative assets and the asset page's objectionable-content list — see
    `asset-content-restrictions`
-   The app's own age rating questionnaire — see `age-rating-questionnaire`
-   2.3.8's app name and icon similarity sentence — not covered

## Rules

### Rule 1

Agents MUST keep app and in-app purchase icons, screenshots, and previews
suitable for a 4+ age rating, even when the app is rated higher. They
must "adhere to a 4+ age rating even if your app is rated higher."

### Rule 2

Agents MUST, for a game that includes violence, choose metadata images that
"don’t depict a gruesome death or a gun pointed at a specific character."

### Rule 3

Agents MUST NOT use "terms like “For Kids” and “For Children”" in app metadata
unless the app is in the Kids Category. The two phrases are examples, so close
variants count too; such terms are "reserved in the App Store for the Kids
Category."

## Compliant Example

-   ✓ An 18+ horror game's screenshots show its atmosphere and puzzles, with
    no gore. (Rules 1, 2)

## Non-Compliant Example

-   ✗ A shooter's first screenshot frames a gun aimed at a character's head.
    (Rule 2)
-   ✗ A general-audience drawing app subtitled "For Kids". (Rule 3)

## Dependencies

None.

## References

-   [Apple App Review Guidelines — 2.3.8](https://developer.apple.com/app-store/review/guidelines/#2.3.8)
