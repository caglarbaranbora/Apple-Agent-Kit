---
name: storekit
description: StoreKit 2 rules. Use when loading products, purchasing, verifying a Transaction, unlocking entitlements, restoring purchases, or handling subscriptions, renewals, group seats, bundles and commitment plans.
id: skill.storekit.foundations
title: StoreKit — Foundations
version: 1.1.0
status: Approved
artifact_type: skill
domain: StoreKit
routes: [knowledge.storekit.product-loading-and-purchase, knowledge.storekit.transaction-verification-and-entitlements, knowledge.storekit.transaction-updates-and-restoring-purchases, knowledge.storekit.subscription-status-and-renewal-info, knowledge.storekit.group-purchases, knowledge.storekit.group-access-and-seat-changes, knowledge.storekit.subscription-bundles-and-suites, knowledge.storekit.monthly-commitment-plans]
related: []
last_updated: 2026-12-24
---

# StoreKit — Foundations Skill

## Purpose

Route StoreKit 2 in-app purchase implementation tasks to the minimum
required StoreKit Knowledge Contracts. Scope is the modern StoreKit 2
async/await API surface only — no legacy StoreKit 1, no server-side
receipt validation or App Store Server API, no StoreKit Configuration
file test setup in Xcode.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/storekit/`, from this file's directory.

-   Loading products with `Product.products(for:)`, initiating a purchase with `product.purchase()`, or handling `Product.PurchaseResult` (`.success`/`.userCancelled`/`.pending`) -> product-loading-and-purchase.md
-   Checking a `VerificationResult` for `.verified`/`.unverified`, reading `Transaction.currentEntitlements`, or calling `transaction.finish()` -> transaction-verification-and-entitlements.md
-   The `Transaction.updates` listener task or calling `AppStore.sync()` to restore purchases -> transaction-updates-and-restoring-purchases.md
-   Reading `Product.SubscriptionInfo.Status`/`RenewalInfo`/`renewalState`, or same-subscription-group upgrade/downgrade behavior -> subscription-status-and-renewal-info.md
-   Selling or adding seats for a group (`seats(_:)`, `supportsMultiSeatPurchase`, price tiers), or presenting the invitation sheet -> group-purchases.md
-   Access for invited members or people with a seat from an organization (`ownershipType` `.assigned`), seat removal, seat refunds -> group-access-and-seat-changes.md
-   Subscription bundles or suites, `bundleProductID`, `willUnbundle`, a standalone subscriber who upgrades into a bundle -> subscription-bundles-and-suites.md
-   Monthly billing with a 12-month commitment, `billingPlanType(.monthly)`, `commitmentInfo` -> monthly-commitment-plans.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge
Contract in knowledge/storekit/ — do not guess or fall back to general
knowledge.

-   Legacy StoreKit 1 (`SKPaymentQueue`, `SKProduct`,
    `SKPaymentTransaction`) — Deferred
-   Server-side receipt validation and the App Store Server API — Deferred
-   StoreKit Configuration file test setup — Deferred
-   Retention messages: App Store Connect settings and the server-to-server Retention Messaging API — Excluded
-   The App Review compliance angle — the requirement to use IAP to unlock
    content, prohibited alternative unlock mechanisms, loot-box odds
    disclosure, the restore-mechanism requirement, and the non-expiration
    rule for purchased currencies — owned by `app-store-review-guidelines`
