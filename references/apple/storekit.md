# StoreKit

Status: Approved
Version: 1.1.0

## Metadata

``` yaml
id: reference.apple.storekit
artifact_type: reference
title: StoreKit
version: 1.1.0
status: Approved
owner: Apple Agent Kit
summary: Reference index for Apple's StoreKit 2 async/await documentation, scoped to this domain, plus the 2026 subscription features.
domain: StoreKit
last_updated: 2026-12-24
```

## Source

https://developer.apple.com/app-store/subscriptions/bundles-and-suites/
https://developer.apple.com/documentation/storekit/appstore/presentmultiseatinvitationsheet(from:originaltransactionid:)-297p2
https://developer.apple.com/documentation/storekit/appstore/sync()
https://developer.apple.com/documentation/storekit/managing-lifecycle-of-monthly-subscriptions-with-a-12-month-commitment-
https://developer.apple.com/documentation/storekit/managing-the-life-cycle-of-multiseat-subscriptions
https://developer.apple.com/documentation/storekit/merchandising-bundles
https://developer.apple.com/documentation/storekit/merchandising-suites
https://developer.apple.com/documentation/storekit/product
https://developer.apple.com/documentation/storekit/product/products(for:)
https://developer.apple.com/documentation/storekit/product/purchase(options:)
https://developer.apple.com/documentation/storekit/product/purchaseoption/quantity(_:)
https://developer.apple.com/documentation/storekit/product/purchaseoption/seats(_:)
https://developer.apple.com/documentation/storekit/product/purchaseresult
https://developer.apple.com/documentation/storekit/product/subscriptioninfo/grouplevel
https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/billingdisplayprice
https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/pricingmodel-swift.enum/singleprice(_:)
https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo
https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/autorenewpreference
https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalstate
https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalstate/ingraceperiod
https://developer.apple.com/documentation/storekit/product/subscriptioninfo/status-swift.property
https://developer.apple.com/documentation/storekit/product/subscriptioninfo/status-swift.struct
https://developer.apple.com/documentation/storekit/supporting-monthly-subscriptions-with-a-12-month-commitment
https://developer.apple.com/documentation/storekit/supporting-multiseat-purchases-in-your-app
https://developer.apple.com/documentation/storekit/transaction
https://developer.apple.com/documentation/storekit/transaction/currententitlements
https://developer.apple.com/documentation/storekit/transaction/finish()
https://developer.apple.com/documentation/storekit/transaction/ownershiptype-swift.struct/assigned
https://developer.apple.com/documentation/storekit/transaction/revocationreason-swift.struct/upgradedtobundle
https://developer.apple.com/documentation/storekit/transaction/updates
https://developer.apple.com/documentation/storekit/verificationresult

## Purpose

Reference index for Apple's StoreKit 2 async/await documentation, scoped
to this domain: loading `Product` instances via
`Product.products(for:)`; initiating a purchase via
`product.purchase(options:)` and handling every `Product.PurchaseResult`
case; verifying a `VerificationResult<Transaction>` and reading
`Transaction.currentEntitlements`; finishing a transaction via
`transaction.finish()`; the `Transaction.updates` listener task and
`AppStore.sync()` restore mechanism; and subscription status via
`Product.SubscriptionInfo.Status`/`RenewalInfo`/`renewalState`, including
same-subscription-group upgrade/downgrade behavior. Since 2026-12-24 also
group purchases, access for group members and organization assignees,
subscription bundles and suites, and monthly plans with a 12-month commitment.

Out of scope: retention messaging; legacy StoreKit 1 (`SKPaymentQueue`, `SKProduct`,
`SKPaymentTransaction`); server-side receipt validation and the App
Store Server API; StoreKit Configuration file test setup in Xcode. The
App Review compliance angle — the requirement to use IAP to unlock
content, prohibited alternative unlock mechanisms, loot-box odds
disclosure, the requirement to implement a restore mechanism, and the
non-expiration rule for purchased currencies — is owned by the
`app-store-review-guidelines` domain, not this one; this domain owns the
API implementation angle only.

## Primary Topics

- Product loading and purchase initiation
- Transaction verification and entitlements
- Transaction updates and restoring purchases
- Subscription status and renewal info
- Multiseat subscriptions
- Subscription bundles and suites
- Monthly subscriptions with a 12-month commitment

## Used By

- knowledge/storekit/product-loading-and-purchase.md ([[knowledge/storekit/product-loading-and-purchase]])
- knowledge/storekit/transaction-verification-and-entitlements.md ([[knowledge/storekit/transaction-verification-and-entitlements]])
- knowledge/storekit/transaction-updates-and-restoring-purchases.md ([[knowledge/storekit/transaction-updates-and-restoring-purchases]])
- knowledge/storekit/subscription-status-and-renewal-info.md ([[knowledge/storekit/subscription-status-and-renewal-info]])
- knowledge/storekit/group-purchases.md ([[knowledge/storekit/group-purchases]])
- knowledge/storekit/group-access-and-seat-changes.md ([[knowledge/storekit/group-access-and-seat-changes]])
- knowledge/storekit/subscription-bundles-and-suites.md ([[knowledge/storekit/subscription-bundles-and-suites]])
- knowledge/storekit/monthly-commitment-plans.md ([[knowledge/storekit/monthly-commitment-plans]])
