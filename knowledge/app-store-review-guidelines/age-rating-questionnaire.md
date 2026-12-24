# Age Rating Questionnaire

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.app-store-review-guidelines.age-rating-questionnaire
artifact_type: knowledge
title: Age Rating Questionnaire
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines guideline 2.3.6 -- answer App Store Connect's age rating questionnaire honestly -- and the Shared Location and Dating and Relationships declarations every app must complete by January 12, 2027, with the ratings they produce (18+ minimum for Dating and Relationships, A16 and A18 in Brazil).
domain: App Store Review Guidelines
tags:
  - app-store-review-guidelines
  - age-rating
  - app-store-connect
  - metadata
references:
  - https://developer.apple.com/app-store/review/guidelines/#2.3.6
  - https://developer.apple.com/news/?id=yxkh08us
  - https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions
  - https://developer.apple.com/help/app-store-connect/release-notes/
depends_on: []
related:
  - knowledge.app-store-review-guidelines.metadata-age-rating
  - knowledge.app-store-review-guidelines.user-generated-content-moderation
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent answers the age rating questionnaire in
App Store Connect. The rating is generated from the answers, so the answers
must follow what the app does, not the rating the developer wants. It covers
the two newest content descriptors, Shared Location and Dating and
Relationships, in detail because every app has to declare them.

## Scope

### Included

-   Honest answers to the questionnaire (2.3.6)
-   What Shared Location and Dating and Relationships mean
-   The declaration deadline, and the resulting ratings, including Brazil's

### Excluded

-   4+ suitability of icons, screenshots, previews — see `metadata-age-rating`
-   The other content descriptors and regional rating tables — not covered;
    Apple's values and definitions page lists them
-   Local content ratings for films, music, and games (2.3.6) — not covered

## Rules

### Rule 1

Agents MUST answer the questionnaire from the app's actual features. "Answer
the age rating questions in App Store Connect honestly so that your app aligns
properly with parental controls."

### Rule 2

Agents MUST declare Shared Location when the app lets a user share a
real-world location with someone else: "Sharing of real-world location with
another person or group." It may include "live or background sharing, and
precise or approximate location", so a coarse location counts too.

### Rule 3

Agents MUST declare Dating and Relationships for "Features that enable dating
or relationship connections between real people and/or a virtual companion that
engages a user in sexual or romantic content." A companion that does so is in
scope with no second person involved, "whether scripted or generated"; one that
does not, such as a tutor, is not.

### Rule 4

Agents MUST complete both declarations for every app, including one that has
neither feature: "you’ll need to declare whether your app includes" them. They
are due "when submitting an app update or making changes to your age rating
questionnaire", and "All apps must have these declarations completed by
January 12, 2027."

### Rule 5

Agents MUST tell the developer which rating a declaration produces before
submitting it. "Apps that include Dating and Relationships receive a minimum
age rating of 18+." Shared Location "may not have an impact on their minimum
age rating in some regions", but in Brazil "local regulations require an A16
rating for Shared Location and an A18 rating for Dating and Relationships."

### Rule 6

Agents MUST NOT drop a declaration to avoid Brazil's rating. A developer who
believes the app qualifies for a lower one "can request an official rating
directly from Brazil’s Ministry of Justice and Public Security".

## Compliant Example

-   ✓ A friend-finder app declares Shared Location, and its developer is told
    to expect A16 in Brazil. (Rules 2, 5)
-   ✓ A calculator app with neither feature completes both declarations before
    January 12, 2027. (Rule 4)

## Non-Compliant Example

-   ✗ A romantic AI companion app leaves Dating and Relationships undeclared
    because it never connects two people. (Rule 3)
-   ✗ A family locator denies sharing location to keep a lower rating in
    Brazil. (Rules 1, 6)

## Dependencies

None.

## References

-   [Apple App Review Guidelines — 2.3.6](https://developer.apple.com/app-store/review/guidelines/#2.3.6)
-   [Apple Developer News — New age rating content descriptors in App Store Connect](https://developer.apple.com/news/?id=yxkh08us)
-   [App Store Connect Help — Age ratings values and definitions](https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions)
-   [App Store Connect Help — Release notes](https://developer.apple.com/help/app-store-connect/release-notes/)
