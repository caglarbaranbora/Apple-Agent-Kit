# Subscription Bundles and Suites

Status: Approved
Version: 1.0.0

## Metadata

``` yaml
id: knowledge.storekit.subscription-bundles-and-suites
artifact_type: knowledge
title: Subscription Bundles and Suites
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines merchandising subscription bundles and suites, entitling by the app's own productID, keeping access when a customer upgrades into a bundle, and telling unbundling from cancellation.
domain: StoreKit
tags:
  - storekit
  - subscriptions
  - bundles
  - suites
references:
  - https://developer.apple.com/documentation/storekit/merchandising-bundles
  - https://developer.apple.com/documentation/storekit/merchandising-suites
  - https://developer.apple.com/documentation/storekit/transaction/revocationreason-swift.struct/upgradedtobundle
  - https://developer.apple.com/app-store/subscriptions/bundles-and-suites/
depends_on:
  - knowledge.storekit.transaction-verification-and-entitlements
  - knowledge.storekit.subscription-status-and-renewal-info
related:
  - knowledge.storekit.product-loading-and-purchase
last_updated: 2026-12-24
```

## Intent

How an AI coding agent sells a subscription bundle or suite and keeps entitlements correct.

## Scope

### Included

-   `subscriptionBundle` and `subscriptionSuite` products, `bundledSubscriptions`
-   Bundle identifiers on `Transaction` and `RenewalInfo`, `willUnbundle`
-   Which products to show to a bundle subscriber

### Excluded

-   App bundles (several apps sold as one download) — a different App Store feature
-   App Store Server API and notification handling — out of this domain's scope

## Rules

### Rule 1

Agents MUST tell the developer that bundles and suites need Apple's approval. They
are requested with a form, and Apple configures them: "Neither is visible or
configurable in App Store Connect." Merchandising and buying one needs the 27 SDK
and version 27 of iOS, iPadOS, macOS, tvOS, visionOS or watchOS, so guard that code
with an availability check.

### Rule 2

Agents MUST pick the right kind. A bundle groups two or more different
subscriptions, up to 5, at a combined price. A suite is one service across up to 15
of a developer's apps. If an app sells a suite, "it's the only purchasable
product": the service-only subscriptions inside it MUST NOT appear in the store UI.

### Rule 3

Agents MUST entitle on the app's own `productID`. The transaction for a bundle or
suite purchase describes the app's subscription, not the bundle. Run entitlement
and status checks against that subscription, never the bundle product or its group.
`bundleProductID` only tells where the entitlement came from.

### Rule 4

Agents MUST NOT remove access because a transaction with a `revocationDate` arrives
in `Transaction.updates`. When a subscriber upgrades into a bundle, the App Store
revokes the standalone transaction and creates a new one with the same `productID`.
Control access with `currentEntitlements`. A `revocationReason` of
`upgradedToBundle` identifies this case.

### Rule 5

Agents MUST read contents and savings from `bundledSubscriptions` on the bundle
product. `products(for:)` returns only the calling app's products, so it cannot
load another app's subscription in the bundle.

### Rule 6

Agents MUST NOT add up `price` across apps. Every app's transaction "reports the
full bundle price, not a share of it."

### Rule 7

Agents MUST check `willUnbundle` before treating `willAutoRenew == false` as a
cancellation. When it is `true`, the customer leaves the bundle, the app's
subscription renews on its own, and access continues. It is always `false` for a
suite.

### Rule 8

Agents MUST NOT offer an individual subscription to someone who subscribes through
a bundle: the purchase fails. Show only the other bundle tiers, and send them to
their subscription settings for the rest. "Don't build an unbundling flow into your
app." On tvOS those are in Settings > Users and Accounts > Subscriptions.

### Rule 9

To show Apple's bundle sheet, agents MUST pass the bundle's subscription group
identifier, "not its product identifier", to `AppStore.presentMerchandising(_:from:)`.
The sheet does not exist on visionOS and watchOS and does not show suites; build
custom UI there.

## Compliant Example

```swift
for await result in Transaction.updates {
    guard case .verified(let transaction) = result else { continue }
    await refreshAccess(from: Transaction.currentEntitlements)
    await transaction.finish()
}
```
Recomputes access from `currentEntitlements` on every change, so an upgrade into a
bundle does not interrupt it. (Rules 3, 4)

## Non-Compliant Example

```swift
for await result in Transaction.updates {
    guard case .verified(let transaction) = result else { continue }
    if transaction.revocationDate != nil { lock(transaction.productID) }
}
```
Locks out a customer who has just paid for the bundle, because the revoked
standalone transaction has the same `productID`. (Rule 4)

## Dependencies

- `knowledge.storekit.transaction-verification-and-entitlements` — same checks apply.
- `knowledge.storekit.subscription-status-and-renewal-info` — after an upgrade the
  group has two statuses, one of them `.revoked`.

## References

-   [Apple Developer — Merchandising subscription bundles in your app](https://developer.apple.com/documentation/storekit/merchandising-bundles)
-   [Apple Developer — Merchandising subscription suites in your app](https://developer.apple.com/documentation/storekit/merchandising-suites)
-   [Apple Developer — upgradedToBundle](https://developer.apple.com/documentation/storekit/transaction/revocationreason-swift.struct/upgradedtobundle)
-   [Apple Developer — Bundles and Suites](https://developer.apple.com/app-store/subscriptions/bundles-and-suites/)
