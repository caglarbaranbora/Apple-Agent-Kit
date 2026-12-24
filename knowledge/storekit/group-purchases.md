# Group Purchases

Status: Approved
Version: 1.0.0

## Metadata

``` yaml
id: knowledge.storekit.group-purchases
artifact_type: knowledge
title: Group Purchases
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines selling several seats of one auto-renewable subscription with seats(_:), showing seat-based price tiers and totals, offer limits, and presenting the Apple-hosted invitation sheet.
domain: StoreKit
tags:
  - storekit
  - subscriptions
  - multiseat
  - group-purchases
references:
  - https://developer.apple.com/documentation/storekit/supporting-multiseat-purchases-in-your-app
  - https://developer.apple.com/documentation/storekit/product/purchaseoption/seats(_:)
  - https://developer.apple.com/documentation/storekit/product/purchaseoption/quantity(_:)
  - https://developer.apple.com/documentation/storekit/appstore/presentmultiseatinvitationsheet(from:originaltransactionid:)-297p2
depends_on:
  - knowledge.storekit.product-loading-and-purchase
related:
  - knowledge.storekit.group-access-and-seat-changes
  - knowledge.storekit.monthly-commitment-plans
last_updated: 2026-12-24
```

## Intent

This contract defines how an AI coding agent sells a multiseat subscription: showing
per-seat tiers and a total, buying or adding seats, and starting invitations.

## Scope

### Included

-   `supportsMultiSeatPurchase`, `pricingTerms`, `seatBased(_:)` price tiers
-   Buying and adding seats with `seats(_:)`, and the purchase errors it causes
-   Offers on group purchases, and the invitation sheet

### Excluded

-   Who gets access, member removal, seat refunds — see `group-access-and-seat-changes`
-   Seat management endpoints of the App Store Server API — out of this domain's scope

## Rules

### Rule 1

Agents MUST pass `seats(_:)` the total number of seats the subscription has after
the purchase, "not the number of seats to add": "to add 4 seats to a subscription
that has 8, pass 12." Agents MUST NOT use `quantity(_:)` for this; it applies to
consumables and non-renewing subscriptions.

### Rule 2

Agents MUST NOT create a separate product for groups: "a multiseat purchase uses
the same product ID as an individual purchase." They MUST offer seats only when
`product.supportsMultiSeatPurchase` is `true` (on `Product`, not `subscription`).
New subscriptions "allow multiseat purchases by default" in App Store Connect, so an
app that does not want group sales has to turn it off there.

### Rule 3

Agents MUST find group prices in `product.subscription?.pricingTerms`, in the entry
whose `pricingModel` is `seatBased(_:)`, and MUST compute the total tier by tier:
"seats fill the first tier at its price, then the next tier, and so on."
With 1-5 seats at $9.99 and 6-10 at $7.99, eight seats cost $73.92, not 8 × $7.99.
Show the price per seat and the total. Seats are sold "only on an up-front billing
plan", so do not combine `seats(_:)` with `.billingPlanType(.monthly)`.

### Rule 4

Agents MUST guard by OS version. `seats(_:)` and
`multiSeatInvitationSheetSuppressed(_:)` work from iOS 15, iPadOS 15 and macOS 12.
`supportsMultiSeatPurchase`, seat-based pricing terms, the two errors in Rule 5 and
the invitation sheet need iOS 27.3, iPadOS 27.3 or macOS 27.3. Building needs Xcode
27.3. Customers buy seats only on iOS, iPadOS and macOS.

### Rule 5

Agents MUST NOT offer a control that lowers the seat count through a purchase. A
total below the current count fails with `seatReductionNotAllowed`, "because only
the group purchaser can reduce the number of seats, in their subscription
settings"; open those with `showManageSubscriptions(in:)`, or
`showManageSubscriptions(from:)` in an AppKit app on macOS 27.3. A product that
does not allow groups fails with `multiSeatPurchaseDisabled`. A group holds up to 100
people, including the purchaser.

### Rule 6

Agents MUST NOT promise offer codes for a group: "offer codes aren't available for
group purchases." Other offers apply to group purchases too. To keep an
introductory offer for individuals only, set eligibility with the
`introductoryOfferEligibility(compactJWS:)` purchase option.

### Rule 7

With Apple-hosted invitations the system shows the invitation sheet after a group
purchase. Agents MUST NOT present a second one, unless they passed
`multiSeatInvitationSheetSuppressed(true)`. For later invitations use
`multiSeatInvitationSheet(isPresented:originalTransactionID:onCompletion:)` or
`AppStore.presentMultiSeatInvitationSheet(from:originalTransactionID:)` from iOS
27.3; earlier, send the purchaser to their subscription settings. Apple's article
shows a `subscriptionGroupID:` parameter; the sheet's own API page does not.

## Compliant Example

```swift
@available(iOS 27.3, macOS 27.3, *)
func total(for seats: Int, tiers: [Product.SubscriptionInfo.PricingTerms.SeatBasedPricing.PriceTier]) -> Decimal {
    tiers.reduce(Decimal.zero) { sum, tier in
        let last = min(seats, tier.maximumSeats ?? seats)
        let count = max(0, last - tier.minimumSeats + 1)
        return sum + tier.billingInfo.price * Decimal(count)
    }
}

// The group has 8 seats and the purchaser adds 4.
let result = try await product.purchase(options: [.seats(8 + 4)])
```
Adds up each tier's own seats (Rule 3) and passes the new total (Rule 1).

## Non-Compliant Example

```swift
let price = product.price * Decimal(seats) // Ignores the volume tiers.
let result = try await product.purchase(options: [.quantity(4)])
```
Multiplies one price by the seat count (Rule 3) and uses `quantity(_:)` with the
number of added seats (Rule 1).

## Dependencies

- `knowledge.storekit.product-loading-and-purchase` — loading the product and
  handling `Product.PurchaseResult` are the same as for any purchase.

## References

-   [Apple Developer — Supporting multiseat purchases in your app](https://developer.apple.com/documentation/storekit/supporting-multiseat-purchases-in-your-app)
-   [Apple Developer — seats(_:)](https://developer.apple.com/documentation/storekit/product/purchaseoption/seats(_:))
-   [Apple Developer — quantity(_:)](https://developer.apple.com/documentation/storekit/product/purchaseoption/quantity(_:))
-   [Apple Developer — presentMultiSeatInvitationSheet(from:originalTransactionID:)](https://developer.apple.com/documentation/storekit/appstore/presentmultiseatinvitationsheet(from:originaltransactionid:)-297p2)
