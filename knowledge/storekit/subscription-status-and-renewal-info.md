# Subscription Status and Renewal Info

Status: Approved
Version: 1.1.0

## Metadata

``` yaml
id: knowledge.storekit.subscription-status-and-renewal-info
artifact_type: knowledge
title: Subscription Status and Renewal Info
version: 1.1.0
status: Approved
owner: Apple Agent Kit
summary: Defines reading Product.SubscriptionInfo.Status and RenewalInfo, branching on renewalState (.subscribed/.expired/.inBillingRetryPeriod/.inGracePeriod/.revoked), and same-subscription-group upgrade/downgrade behavior.
domain: StoreKit
tags:
  - storekit
  - in-app-purchase
  - subscriptions
  - renewal
references:
  - https://developer.apple.com/documentation/storekit/product/subscriptioninfo/status-swift.struct
  - https://developer.apple.com/documentation/storekit/product/subscriptioninfo/status-swift.property
  - https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo
  - https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/autorenewpreference
  - https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalstate
  - https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalstate/ingraceperiod
  - https://developer.apple.com/documentation/storekit/product/subscriptioninfo/grouplevel
depends_on:
  - knowledge.storekit.transaction-verification-and-entitlements
related:
  - knowledge.storekit.product-loading-and-purchase
  - knowledge.storekit.transaction-updates-and-restoring-purchases
last_updated: 2026-12-24
```

## Intent

This contract defines how an AI coding agent reads a
`Product.SubscriptionInfo.Status`, checks its `RenewalInfo` and
`renewalState`, and reasons about upgrade/downgrade behavior between
subscriptions in the same subscription group — the subscription-specific
layer built on top of the generic transaction/entitlement rules.

## Scope

### Included

-   Reading `Product.SubscriptionInfo.Status` (`state`, `renewalInfo`, `transaction`)
-   Branching on `Product.SubscriptionInfo.RenewalState`: `.subscribed`, `.expired`, `.inBillingRetryPeriod`, `.inGracePeriod`, `.revoked`
-   Reading `RenewalInfo` fields relevant to upgrade/downgrade (`currentProductID`, `autoRenewPreference`, `willAutoRenew`)
-   Same-subscription-group upgrade/downgrade/crossgrade behavior via `groupLevel`

### Excluded

-   Loading products and initiating a purchase — see `product-loading-and-purchase`
-   Verifying a `VerificationResult<Transaction>` and calling `finish()` — see `transaction-verification-and-entitlements`
-   The `Transaction.updates` listener and `AppStore.sync()` — see `transaction-updates-and-restoring-purchases`
-   Legacy StoreKit 1 (`SKPaymentQueue`, `SKProduct`, `SKPaymentTransaction`) — out of v1 scope
-   Server-side receipt validation / App Store Server API — out of v1 scope
-   StoreKit Configuration file test setup in Xcode — out of v1 scope

## Rules

### Rule 1

Agents MUST read subscription state from a `Product.SubscriptionInfo.Status`
value (obtained from `product.subscription.status` or
`SubscriptionInfo.status(for:)`), whose `state` property is a
`Product.SubscriptionInfo.RenewalState` and whose `renewalInfo` and
`transaction` properties are each a `VerificationResult` that MUST be
verified using the same `.verified`/`.unverified` check as any other
transaction (see `transaction-verification-and-entitlements`) before
being trusted. Both return an array for the subscription group. Agents
MUST check every element and grant access when any of them is active: a
customer who upgraded into a bundle has one `.revoked` status and one
`.subscribed` status.

### Rule 2

Agents MUST branch on all five `Product.SubscriptionInfo.RenewalState`
cases: `.subscribed`, `.expired`, `.inBillingRetryPeriod`,
`.inGracePeriod`, `.revoked`. `.subscribed` and `.inGracePeriod` grant
access; per Apple's documentation, a subscription in a grace period "is
entitled to service." The other three do not. Both billing states mean a
renewal payment failed, so agents MUST NOT report either as a healthy
`.subscribed`.

### Rule 3

Agents MUST use the verified `RenewalInfo`'s `autoRenewPreference` for
the product that renews next, and MUST NOT use `currentProductID` for it:
that is the product "the customer is subscribed to" now. After a
downgrade the two differ until the renewal date. `autoRenewPreference` is
`nil` when the subscription will not renew.

### Rule 4

Agents MUST treat subscriptions in one group as mutually exclusive
purchases: a customer buys at most one per group at a time. Per Apple's
documentation on `groupLevel`, "ranking your subscriptions determines
the upgrade, downgrade, and crossgrade paths available," where a lower
`groupLevel` value represents a higher level of service; moving to a
lower `groupLevel` value is an upgrade, and moving to a higher one is a
downgrade. Family Sharing can still add a second active status; then
provide "the highest level of service", the lowest `groupLevel`.

## Compliant Example

```swift
func isActivelySubscribed(_ status: Product.SubscriptionInfo.Status) -> Bool {
    switch status.state {
    case .subscribed, .inGracePeriod:
        return true // Apple: a grace period is entitled to service.
    case .expired, .inBillingRetryPeriod, .revoked:
        return false
    default: // RenewalState is a struct, so a default case is required.
        return false
    }
}
```
Branches on every `RenewalState` case and grants access in the two entitled states. Call it for every status: `statuses.contains(where: isActivelySubscribed)`. (Rules 1, 2)

## Non-Compliant Example

```swift
func isActivelySubscribed(_ status: Product.SubscriptionInfo.Status) -> Bool {
    return status.state != .expired // Treats .revoked and billing-retry as active.
}
```
Treats every state except `.expired` as active, silently granting access during `.revoked` (a refunded/revoked subscription) and `.inBillingRetryPeriod`. (Rule 2)

## Dependencies

- `knowledge.storekit.transaction-verification-and-entitlements` —
  `RenewalInfo` and `transaction` on `Status` are each a
  `VerificationResult` verified with the same rules.

## References

-   [Apple Developer — Product.SubscriptionInfo.Status](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/status-swift.struct)
-   [Apple Developer — Product.SubscriptionInfo.status](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/status-swift.property)
-   [Apple Developer — Product.SubscriptionInfo.RenewalInfo](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo)
-   [Apple Developer — RenewalInfo.autoRenewPreference](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/autorenewpreference)
-   [Apple Developer — RenewalState.inGracePeriod](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalstate/ingraceperiod)
-   [Apple Developer — Product.SubscriptionInfo.RenewalState](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalstate)
-   [Apple Developer — Product.SubscriptionInfo.groupLevel](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/grouplevel)
