# Group Access and Seat Changes

Status: Approved
Version: 1.0.0

## Metadata

``` yaml
id: knowledge.storekit.group-access-and-seat-changes
artifact_type: knowledge
title: Group Access and Seat Changes
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines granting access to group purchasers, invited members and organization assignees from their own transactions, both invitation models, and handling added, removed and refunded seats.
domain: StoreKit
tags:
  - storekit
  - entitlements
  - multiseat
  - refunds
references:
  - https://developer.apple.com/documentation/storekit/supporting-multiseat-purchases-in-your-app
  - https://developer.apple.com/documentation/storekit/managing-the-life-cycle-of-multiseat-subscriptions
  - https://developer.apple.com/documentation/storekit/transaction/ownershiptype-swift.struct/assigned
depends_on:
  - knowledge.storekit.transaction-verification-and-entitlements
related:
  - knowledge.storekit.group-purchases
  - knowledge.age-assurance.age-range-request
last_updated: 2026-12-24
```

## Intent

This contract defines how an AI coding agent decides who has access to a multiseat
subscription, and keeps that correct as members and seats change.

## Scope

### Included

-   Transactions with an `ownershipType` of `assigned`, for groups and organizations
-   Apple-hosted and developer-hosted invitations, as far as they decide access
-   Seat additions, reductions, refunds, billing issues, group visibility

### Excluded

-   Pricing and buying seats — see `group-purchases`
-   App Store Server API seat endpoints — out of this domain's scope

## Rules

### Rule 1

Agents MUST grant access from `currentEntitlements` to every verified transaction,
including those with an `ownershipType` of `assigned`. Invited members of an
Apple-hosted group and people who get a seat from an organization have `assigned`;
the group purchaser has `purchased`. Code that accepts only `purchased` locks out
paying groups. This applies even to apps that never sell seats themselves, because
organizations buy in Apple Business and Apple School Manager.

### Rule 2

Agents MUST "decide each person's access from their own transaction, not from the
group purchaser's." An assigned transaction has its own `originalID` and no
`appAccountToken`, so agents MUST NOT require a token match before granting access.

### Rule 3

Agents MUST read `invitationManagement` from the transaction's `multiSeatInfo`, not
assume the current App Store Connect setting: existing groups "retain their original
invitation model". `multiSeatInfo` needs iOS, iPadOS or macOS 27.3; `revocationType`
needs 26.4. Granting access from `currentEntitlements` needs neither.

### Rule 4

With developer-hosted invitations, members "receive no App Store transaction, so
your server is the source of truth for their access." Agents MUST NOT choose this
model without a server. It obliges the developer to keep the App Store's seat record
current, to check invited people's age (at a minimum with the Declared Age Range API
on Apple platforms), and to revoke access when a parent chooses Don't Allow.

### Rule 5

When a member leaves or is removed, their transaction gets a `revocationType` of
`assignmentRevocation`. Agents MUST end that person's access only. "The removal
isn't a refund: the group purchaser's transaction doesn't change."

### Rule 6

Agents MUST count paid seats as the sum of `purchasedQuantity` over the group
purchaser's unrevoked transactions in the period. Members' transactions repeat the
same value and MUST NOT be added. Adding seats creates a second transaction for the
added seats only. `price` is the average per seat; for the total add up each tier's
`price` × `quantity`. For added seats this exceeds the prorated charge.

### Rule 7

Agents MUST keep access after a partial refund. The transaction stays valid and
`revokedSeatQuantity` reports the lost seats. The purchaser stays entitled "until
every transaction in the period is revoked." Agents MUST NOT offer
`beginRefundRequest(in:)` for a group subscription; it returns an error.

### Rule 8

Agents MUST keep access for the whole group while the purchaser's subscription is
in a billing grace period. Invited members cannot resolve the billing issue.

### Rule 9

Agents MUST NOT use group membership to decide access; it serves shared features
only. Check `multiSeatDataSharingConsentEligibility(originalTransactionID:)` each
time before presenting the data sharing consent sheet, or the sheet throws.

## Compliant Example

```swift
func hasAccess(to productIDs: Set<String>) async -> Bool {
    for await result in Transaction.currentEntitlements {
        guard case .verified(let transaction) = result else { continue }
        // .purchased, .familyShared and .assigned all grant access.
        if productIDs.contains(transaction.productID) { return true }
    }
    return false
}
```
Uses each person's own entitlements. (Rules 1, 2)

## Non-Compliant Example

```swift
if transaction.ownershipType == .purchased,
   transaction.appAccountToken == currentUser.token {
    unlock()
}
```
Locks out invited members and organization assignees: their type is `assigned`
(Rule 1) and they have no `appAccountToken` (Rule 2).

## Dependencies

- `knowledge.storekit.transaction-verification-and-entitlements` — same checks apply.

## References

-   [Apple Developer — Supporting multiseat purchases in your app](https://developer.apple.com/documentation/storekit/supporting-multiseat-purchases-in-your-app)
-   [Apple Developer — Managing the life cycle of multiseat subscriptions](https://developer.apple.com/documentation/storekit/managing-the-life-cycle-of-multiseat-subscriptions)
-   [Apple Developer — Transaction.OwnershipType.assigned](https://developer.apple.com/documentation/storekit/transaction/ownershiptype-swift.struct/assigned)
