# ADR-0003: Age Assurance Domain Scope

Status: Approved
Version: 1.1.0

## Metadata

```yaml
id: adr.0003
artifact_type: adr
title: Age Assurance Domain Scope
version: 1.1.0
status: Approved
domain: Age Assurance
related: []
last_updated: 2026-12-25
```

## Context

Apple's age assurance page
(https://developer.apple.com/support/age-assurance/), updated on 2026-12-23,
says age categories are shared automatically for new Apple Accounts in California
from January 1, 2027. This repository had no coverage of it.

The rules span four Apple surfaces: the Declared Age Range framework,
PermissionKit, App Store Server Notifications and the StoreKit Sandbox. Apple's
pages disagree on some points, such as OS versions, and refer legal questions to
the developer's counsel. The maintainer approved the scope on 2026-12-24.

## Decision

Create `age-assurance` as one Tier 2 domain with five Contracts and one Skill,
organised by task rather than by framework, as `domain-map.md`'s row states. The
name is Apple's own term for the whole subject. The domain covers implementation
rules only.

## Consequences

- PermissionKit is split: the significant app update topic is built here, its
  communication topics are Deferred.
- `RESCIND_CONSENT` is owned here although it is an App Store server
  notification; endpoint setup and signature verification are not covered.
- The version that introduced an API and the version Apple's support page asks for
  in a region are recorded separately and are not reconciled.
- Regional status is dated in `regional-obligations` and goes stale. It must be
  re-read against the support page whenever Apple updates it.
- Legal interpretation is Excluded. No Contract says that an app complies.
- The App Store Connect age rating questionnaire stays with
  `app-store-review-guidelines`.

## Verification Log

- 2026-12-24: initial scope recorded; 5 Knowledge Contracts and
  `skill.age-assurance.foundations` shipped. The iOS 27.0 additions to
  PermissionKit and `AgeRangeService` (such as `PermissionFlow`) are not covered.
- 2026-12-25: `PermissionFlow` and `PermissionResult` are now covered by
  `in-person-approval-and-results`, because a model without the kit missed all
  three questions about them. The iOS 27.0 additions to `AgeRangeService` other
  than `declinedOnboarding` are still not covered.
