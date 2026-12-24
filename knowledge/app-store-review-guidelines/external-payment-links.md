# External Payment Links

Status: Approved Version: 1.1.0

## Metadata

``` yaml
id: knowledge.app-store-review-guidelines.external-payment-links
artifact_type: knowledge
title: External Payment Links
version: 1.1.0
status: Approved
owner: Apple Agent Kit
summary: Defines guideline 3.1.1(a) per storefront -- no entitlement is needed for buttons, external links, or other calls to action on the United States storefront, an entitlement-bound link to a permitted destination is allowed on the storefronts and platforms that entitlement covers, and everywhere else external-purchase calls to action are prohibited in the app and its metadata.
domain: App Store Review Guidelines
tags:
  - app-store-review-guidelines
  - in-app-purchase
  - external-links
  - monetization
references:
  - https://developer.apple.com/app-store/review/guidelines/#3.1.1
  - https://developer.apple.com/app-store/review/guidelines/#3.1.3
depends_on: []
related:
  - knowledge.app-store-review-guidelines.digital-goods-iap
last_updated: 2026-12-24
```

## Intent

This contract defines when an app may direct users to purchase digital
goods outside of in-app purchase (guideline 3.1.1(a)). The answer depends
on the storefront: free of any entitlement in the United States, allowed
only under an entitlement in the regions that have one, and prohibited
everywhere else. An app sold on several storefronts applies each rule on
its own storefront.

## Scope

### Included

-   United States storefront: calls to action without an entitlement
-   Other storefronts: entitlement-bound links to a permitted destination
-   Prohibition where neither applies, in the app and in its metadata
-   Communications outside the app about other purchasing methods

### Excluded

-   Underlying IAP-usage requirement itself — see `digital-goods-iap`
-   Reader apps' External Link Account Entitlement (3.1.3(a)) — not covered

## Rules

### Rule 1

Agents MAY include buttons, external links, or other calls to action to
other purchase methods on the United States storefront, and MUST NOT make
an entitlement a precondition there. Apple's link entitlements "are not
required for developers to include buttons, external links, or other calls
to action in their United States storefront apps."

### Rule 2

Agents MUST, on any other storefront, link out only under the entitlement
that covers it — a StoreKit External Purchase Link Entitlement or, where
permitted, a Music Streaming Services Entitlement — and only to a permitted
destination. "The entitlements are limited to use only in specific
storefronts of the App Store, and only on certain platforms in each of those
storefronts", and "Approved destinations may vary by region."

### Rule 3

Agents MUST NOT include such calls to action in the app or its metadata
where neither Rule 1 nor Rule 2 applies. "In all other storefronts, except
for the United States storefront, where this prohibition does not apply,
apps and their metadata may not include buttons, external links, or other
calls to action that direct customers to purchasing mechanisms other than
in-app purchase."

### Rule 4

Agents MAY tell the app's user base about other purchasing methods outside
the app, for example by email. Guideline 3.1.3 states: "Developers can send
communications outside of the app to their user base about purchasing
methods other than in-app purchase." This does not permit the same message
inside the app where Rule 3 applies.

## Compliant Example

-   ✓ An app shows "Buy on our website" on the United States storefront with
    no entitlement, and hides it on storefronts where it holds none. (Rules 1, 3)
-   ✓ The developer emails existing subscribers about a website discount.
    (Rule 4)

## Non-Compliant Example

-   ✗ A United States release is held back to wait for a StoreKit External
    Purchase Link Entitlement. (Rule 1)
-   ✗ An app granted the entitlement for one region shows the link on every
    storefront. (Rules 2, 3)
-   ✗ With no entitlement, an app's description on a non-US storefront says
    "Subscribe on our site and save 10%". (Rule 3)

## Dependencies

None.

## References

-   [Apple App Review Guidelines — 3.1.1 In-App Purchase](https://developer.apple.com/app-store/review/guidelines/#3.1.1)
-   [Apple App Review Guidelines — 3.1.3 Other Purchase Methods](https://developer.apple.com/app-store/review/guidelines/#3.1.3)
