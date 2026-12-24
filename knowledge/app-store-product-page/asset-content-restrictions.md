# Asset Content Restrictions

Status: Approved Version: 1.1.0

## Metadata

``` yaml
id: knowledge.app-store-product-page.asset-content-restrictions
artifact_type: knowledge
title: Asset Content Restrictions
version: 1.1.0
status: Approved
owner: Apple Agent Kit
summary: Defines what App Store assets may not show -- pricing and discounts, URLs and copyright symbols, unverifiable claims, Apple-designated recognitions, other platforms, misleading references to other apps, content above 4+, graphic violence -- and which of these are App Review rules for creative assets under guideline 2.3.14 rather than asset guidance only.
domain: App Store Product Page
tags:
  - app-store-product-page
  - content-restrictions
  - creative-assets
  - screenshots
references:
  - https://developer.apple.com/app-store/asset-best-practices/
  - https://developer.apple.com/app-store/review/guidelines/#2.3.7
  - https://developer.apple.com/app-store/review/guidelines/#2.3.14
depends_on: []
related:
  - knowledge.app-store-review-guidelines.description-accuracy
  - knowledge.app-store-review-guidelines.apple-trademarks-and-product-confusion
  - knowledge.app-store-product-page.creative-assets
  - knowledge.app-store-review-guidelines.metadata-age-rating
  - knowledge.app-store-review-guidelines.other-platform-references
last_updated: 2026-12-24
```

## Intent

This contract defines what no App Store asset — screenshot, app preview, or
creative asset — may contain, and where each rule comes from.

-   Review rules for creative assets, stated in guideline 2.3.14: pricing
    (Rule 1), unverifiable claims (Rule 3), suitability for all audiences and
    inappropriate content (Rule 6; the asset page adds the detail in Rules 6
    and 7), relation to the app or brand (Rule 8), misleading references to
    other apps (Rule 9). Rule 5 applies through 2.3.10, because 2.3.14 has
    creative assets "follow standard metadata guidelines".
-   Asset guidance only: Rules 2, 4. Agents apply these as written but MUST
    NOT present a breach as a 2.3.14 rejection reason.

## Scope

### Included

-   Pricing, discounts, URLs, copyright symbols
-   Unverifiable claims and Apple-designated recognitions
-   Misleading references to other apps in creative assets
-   Other platforms and 4+ suitability, extended to creative assets
-   Violence limits; content outside the app

### Excluded

-   Guideline 2.3.8 and 2.3.10 as review rules for screenshots and previews
    — owned by `app-store-review-guidelines` (`metadata-age-rating`,
    `other-platform-references`)
-   What a creative asset must relate to under 2.3.14 — see `creative-assets`
-   Misleading marketing claims in text metadata — see `description-accuracy`

## Rules

### Rule 1

Agents MUST NOT show specific pricing or discounts in any asset. "Don't
include specific pricing, discounts, website URLs, copyright symbols."
Guideline 2.3.14 bars "specific or discounted pricing information" in creative
assets; 2.3.7 says screenshots and previews "should not include prices, terms,
or descriptions that are not specific to the metadata type".

### Rule 2

Agents MUST NOT show website URLs or copyright symbols in any asset.

### Rule 3

Agents MUST NOT make claims that cannot be verified, awards the app has not
received included. "Avoid claims that can't be verified, such as awards or
recognition that your app or game hasn't actually received." Guideline 2.3.14
bars "unverifiable product claims" in creative assets.

### Rule 4

Agents MUST NOT show Apple-designated recognitions. "Please don't include any
Apple-designated recognitions — such as Editor's Choice, App of the Day, Game
of the Day, or Apple Design Award winner".

### Rule 5

Agents MUST keep logos and references to other platforms or marketplaces out
of creative assets too. "Don't include logos or references to other platforms
or marketplaces." The review rule is guideline 2.3.10, on metadata; see
`other-platform-references`.

### Rule 6

Agents MUST hold creative assets to a 4+ age rating. Guideline 2.3.14 requires
them to "be appropriate for all audiences" and bars "inappropriate content"; the
asset page gives the detail: "Assets displayed on the App
Store must meet a 4+ age rating, even if your app's rating is higher",
refraining from "explicit or harmful imagery, profanity, illegal drugs,
self-harm, hate speech, stereotypes, sexually suggestive content,
inflammatory religious commentary, or inaccurate and misleading quotations of
religious texts."

### Rule 7

Agents MAY use action imagery for a game with violence but MUST NOT show
"gore, graphic imagery, or weapons that are pointed directly at a person or
the audience."

### Rule 8

Agents MUST keep content from outside the app related to what the app does.
"While you may depict content outside of your app or game in use, it must
still relate to its general functionality." For a creative asset this is a
2.3.14 rule that also accepts the overarching brand; see `creative-assets`.

### Rule 9

Agents MUST NOT refer to another app in a creative asset in order to mislead.
Guideline 2.3.14 bars "references to other apps with an intent to mislead".

## Compliant Example

-   ✓ A search result asset with the game's characters mid-action, no price,
    no URL, no platform logos. (Rules 1, 2, 5, 7)

## Non-Compliant Example

-   ✗ A header reading "50% off this week — example.com". (Rules 1, 2)
-   ✗ A screenshot captioned "App of the Day". (Rule 4)
-   ✗ A creative asset with a rifle aimed at the viewer. (Rule 7)
-   ✗ A header styled to pass as a better-known app's sequel. (Rule 9)

## Dependencies

None.

## References

-   [App Store asset best practices and resources](https://developer.apple.com/app-store/asset-best-practices/)
-   [Apple App Review Guidelines — 2.3.7](https://developer.apple.com/app-store/review/guidelines/#2.3.7)
-   [Apple App Review Guidelines — 2.3.14](https://developer.apple.com/app-store/review/guidelines/#2.3.14)
