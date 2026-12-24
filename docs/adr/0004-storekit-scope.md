# ADR-0004: StoreKit Domain Scope

Status: Approved
Version: 1.0.0

## Metadata

```yaml
id: adr.0004
artifact_type: adr
title: StoreKit Domain Scope
version: 1.0.0
status: Approved
domain: StoreKit
related: []
last_updated: 2026-12-24
```

## Context

The domain shipped with four Contracts on the client-side StoreKit 2 API, as its
row in `domain-map.md` states. In 2026 Apple added monthly plans with a 12-month
commitment (iOS 26.4), subscription bundles and suites (iOS 27), group purchases
(December 14, 2026, iOS 27.3) and retention messaging. Each was considered for the
domain. The maintainer approved the selection on 2026-12-24.

## Decision

The domain covers what an app's own code does with StoreKit 2. The first three
additions are in scope because they change purchase or entitlement code. They stay
in the existing Skill as four Contracts. Retention messaging is Excluded.

## Consequences

- Retention messages are set in App Store Connect or chosen by a server through the
  Retention Messaging API. An app has no code to write for them.
- The App Store Server API and App Store Server Notifications stay Deferred. The
  new Contracts name server duties, such as those of developer-hosted invitations,
  but do not describe endpoints.
- Where Apple's articles and API pages disagree, the Contracts follow the API pages
  and say so: the invitation sheet's parameter and the 27.3 deprecations on
  `PricingTerms`.
- Regional availability of commitment plans is dated in the Contract and goes stale.

## Verification Log

- 2026-12-24: scope recorded; four Contracts added. `subscription-status-and-renewal-info`
  corrected: it named `currentProductID` as the next product, left access during a
  grace period to app policy, and did not say to check every status in the group.
