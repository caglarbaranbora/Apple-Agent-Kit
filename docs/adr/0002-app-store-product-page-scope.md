# ADR-0002: App Store Product Page Domain Scope

Status: Approved
Version: 1.1.0

## Metadata

```yaml
id: adr.0002
artifact_type: adr
title: App Store Product Page Domain Scope
version: 1.1.0
status: Approved
domain: App Store Product Page
related: []
last_updated: 2026-12-24
```

## Context

Apple's "App Store asset best practices and resources" page
(https://developer.apple.com/app-store/asset-best-practices/), introduced on
2026-08-05, and the App Store Connect Help pages that went live with creative
assets on 2026-10-05 (header, search results, In-App Event media; iPhone Duo
screenshot sizes) had no coverage in this repository. The research is in
`docs/research/2026-10-app-store-asset-best-practices.md`; the decisions were
made in a maintainer review on 2026-10-15 and are listed in
`docs/superpowers/plans/2026-10-15-app-store-product-page-domain.md`.

Two constraints shaped the scope. `app-store-review-guidelines` already owned
screenshot and preview accuracy (2.3.3, 2.3.4), and its Reference was at the
98-line limit `reference-spec.md` sets. And most of Apple's asset guidance is
advice, not a review rule.

## Decision

Create `app-store-product-page` as its own domain: App Store Connect asset
specifications and Apple's asset guidance for iOS and iPadOS visual assets
(screenshots, app previews, creative assets, In-App Event media), as
`domain-map.md`'s Tier 1 row states. Product page text fields are Deferred;
other platforms' asset specifications are Excluded.

## Consequences

- Angle split with `app-store-review-guidelines`: it owns what gets rejected,
  this domain owns specifications and how to make assets effective. One
  exception: guideline 2.3.14, on creative assets, is owned here.
- `references/apple/app-store-product-page.md` indexes the App Review URLs that
  `app-store-review-guidelines` Contracts cite for 2.3.3 (help page), 2.3.4,
  2.3.8 and 2.3.10 and, since 2026-12-24, for 2.3.6, 2.5.19, 3.1.3 and the age
  rating and news pages, because the other Reference has no room. Indexing is by URL
  and many-to-many, so this is valid; a reader looking for those URLs in
  `references/apple/app-store-review-guidelines.md` will not find them there.
- "Don't" items on the asset page are encoded as MUST NOT, following Apple's
  wording. Since 2026-10-16, guideline 2.3.14 makes some of them review rules for
  creative assets: pricing, unverifiable claims, inappropriate content,
  suitability for all audiences, relation to the app or brand, and misleading
  references to other apps.
  `asset-content-restrictions` separates these from the items 2.3.14 does not
  name (such as URLs and copyright symbols), which agents must not present as
  2.3.14 rejection reasons.
- Only craft guidance an agent can check is encoded (SHOULD); subjective
  guidance is Excluded.
- The iPhone Duo April 2027 requirement is encoded as the specification page's
  SDK-bound MUST plus a SHOULD for the broader What's New wording.
- `workflow.app-store-submission` gains no step; its Excluded list points here.

## Verification Log

- 2026-10-15: initial scope recorded; 9 Knowledge Contracts and
  `skill.app-store-product-page.foundations` shipped.
- 2026-10-15: `app-store-review-guidelines` slice — `screenshots-accuracy`
  1.1.0 (majority-in-use), new `metadata-age-rating` (2.3.8) and
  `other-platform-references` (2.3.10); their App Review URLs indexed in
  `references/apple/app-store-product-page.md` per Consequences.
- 2026-12-24: guideline 2.3.14 (added by Apple on 2026-10-16) encoded in
  `asset-content-restrictions` 1.1.0 and `creative-assets` 1.1.0. Specifications
  re-checked against the page as served that day: header images are .png
  only, the universal asset is labelled, In-App Event videos run 5–30 seconds.
- 2026-12-24: `app-store-review-guidelines` slice for the 2026-10-16 guideline
  revision — `external-payment-links`, `user-generated-content-moderation` and
  `description-accuracy` 1.1.0 — and, separately, new `age-rating-questionnaire`
  for the content descriptors announced on 2026-11-02; their new URLs indexed in
  `references/apple/app-store-product-page.md` per Consequences.
