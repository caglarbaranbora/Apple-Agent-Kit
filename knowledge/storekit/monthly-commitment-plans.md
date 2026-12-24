# Monthly Subscriptions with a 12-Month Commitment

Status: Approved
Version: 1.0.0

## Metadata

``` yaml
id: knowledge.storekit.monthly-commitment-plans
artifact_type: knowledge
title: Monthly Subscriptions with a 12-Month Commitment
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines selling the monthly billing plan of a yearly subscription, showing both prices, keeping access after a mid-commitment cancellation, and the billing retry and refund differences.
domain: StoreKit
tags:
  - storekit
  - subscriptions
  - billing-plan
  - commitment
references:
  - https://developer.apple.com/documentation/storekit/supporting-monthly-subscriptions-with-a-12-month-commitment
  - https://developer.apple.com/documentation/storekit/managing-lifecycle-of-monthly-subscriptions-with-a-12-month-commitment-
  - https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/billingdisplayprice
  - https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/pricingmodel-swift.enum/singleprice(_:)
depends_on:
  - knowledge.storekit.product-loading-and-purchase
  - knowledge.storekit.subscription-status-and-renewal-info
related:
  - knowledge.storekit.group-purchases
last_updated: 2026-12-24
```

## Intent

This contract defines how an AI coding agent sells and handles a subscription that
bills monthly but commits the customer to 12 payments ("commitment plan").

## Scope

### Included

-   The `monthly` billing plan type, its pricing terms and purchase option
-   Entitlement, cancellation, billing retry and refunds during a commitment

### Excluded

-   Ordinary monthly subscriptions — see `product-loading-and-purchase`
-   App Store Server Notifications handling — out of this domain's scope

## Rules

### Rule 1

Agents MUST NOT create a new product for this plan. It is a billing plan added in
App Store Connect to an existing yearly subscription, with the same product ID. In
`pricingTerms` it is the entry whose `billingPlanType` is `.monthly`.

### Rule 2

Agents MUST start the purchase with `purchase(options: [.billingPlanType(.monthly)])`.
Without the option the customer buys the default up-front plan.

### Rule 3

Agents MUST show both amounts before the purchase: "You're required to display both
the monthly billing price and the total commitment amount to the customer before
they initiate a purchase."

### Rule 4

Agents MUST read the prices for the OS version in use. On iOS 27.3 and later take
them from `pricingModel`, case `singlePrice(_:)`: `billingInfo.displayPrice` and
`commitmentInfo.displayPrice`. On iOS 26.4 to 27.2 use `billingDisplayPrice` and
`commitmentInfo` on the pricing terms; both are deprecated in 27.3, although
Apple's article still shows them.

### Rule 5

Agents MUST guard with availability checks and MUST NOT promise the plan everywhere.
It runs on iOS, iPadOS, macOS, tvOS and visionOS 26.4 and later. It needs the Xcode
26.5 SDK, and the 27.3 SDK for `pricingModel`. It is not available in the United
States and Singapore (checked 2026-12-24).

### Rule 6

Agents MUST grant access from the transaction's `expirationDate`, the end of the
current billing period. The `expirationDate` in `commitmentInfo` is the end of the
12 months and is only for showing progress.

### Rule 7

Agents MUST keep access after a cancellation until the commitment ends. Canceling
stops the renewal of the commitment, "not the remaining payments within the current
term". `RenewalInfo.commitmentInfo?.willAutoRenew` becomes `false`, while
`RenewalInfo.willAutoRenew` stays `true` for the remaining months. Read the first
to show that the plan will not renew.

### Rule 8

Agents MUST end access while a payment is in billing retry and restore it when
billing recovers. "Billing Grace Period doesn't apply to monthly subscriptions with
12-month commitments."

### Rule 9

Agents MUST look at which period a refund covers. A refund of an earlier period
revokes only that transaction and the commitment continues. A refund of the current
period ends the commitment and access.

## Compliant Example

```swift
@available(iOS 27.3, macOS 27.3, *)
func commitmentOffer(for product: Product) -> String? {
    for terms in product.subscription?.pricingTerms ?? []
    where terms.billingPlanType == .monthly {
        if case .singlePrice(let price) = terms.pricingModel {
            return "\(price.billingInfo.displayPrice) per month, "
                + "\(price.commitmentInfo.displayPrice) in total over 12 months"
        }
    }
    return nil
}

let result = try await product.purchase(options: [.billingPlanType(.monthly)])
```
Shows the monthly price and the total (Rules 3, 4) and selects the plan (Rule 2).

## Non-Compliant Example

```swift
if renewalInfo.commitmentInfo?.willAutoRenew == false {
    removeAccess() // The customer still pays for the remaining months.
}
```
Ends access when the customer only canceled the next commitment. (Rule 7)

## Dependencies

- `knowledge.storekit.product-loading-and-purchase` — loading and purchase results.
- `knowledge.storekit.subscription-status-and-renewal-info` — reading `RenewalInfo`.

## References

-   [Apple Developer — Supporting monthly subscriptions with a 12-month commitment](https://developer.apple.com/documentation/storekit/supporting-monthly-subscriptions-with-a-12-month-commitment)
-   [Apple Developer — Managing the life cycle of monthly subscriptions with a 12-month commitment](https://developer.apple.com/documentation/storekit/managing-lifecycle-of-monthly-subscriptions-with-a-12-month-commitment-)
-   [Apple Developer — PricingTerms.billingDisplayPrice](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/billingdisplayprice)
-   [Apple Developer — PricingModel.singlePrice(_:)](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/pricingmodel-swift.enum/singleprice(_:))
