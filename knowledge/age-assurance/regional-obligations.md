# Regional Obligations

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.age-assurance.regional-obligations
artifact_type: knowledge
title: Regional Obligations
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how to find out at run time whether a person needs age features -- isEligibleForAgeFeatures and requiredRegulatoryFeatures instead of a hard-coded region list, the false value on macOS, automatic sharing in Texas and California, and the two kinds of version requirement Apple publishes.
domain: Age Assurance
tags:
  - age-assurance
  - regulatoryfeature
  - california
  - texas
references:
  - https://developer.apple.com/support/age-assurance/
  - https://developer.apple.com/documentation/declaredagerange
  - https://developer.apple.com/documentation/declaredagerange/agerangeservice/iseligibleforagefeatures
  - https://developer.apple.com/documentation/declaredagerange/agerangeservice/requiredregulatoryfeatures
  - https://developer.apple.com/documentation/declaredagerange/agerangeservice/regulatoryfeature
depends_on: []
related:
  - knowledge.age-assurance.age-range-request
  - knowledge.age-assurance.significant-update-consent
  - knowledge.app-store-review-guidelines.age-rating-questionnaire
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent finds out which age-related obligations
Apple's API reports for a person. It never interprets a law.

## Scope

### Included

-   `isEligibleForAgeFeatures`, `requiredRegulatoryFeatures`, macOS
-   Regional sharing and version requirements, as of December 23, 2026

### Excluded

-   Acting on a significant change — see `significant-update-consent`
-   App Store Connect's age rating — see `age-rating-questionnaire`

## Rules

### Rule 1

Agents MUST ask the API whether obligations may apply, and MUST NOT hard-code a
list of regions. The values "are based on the person’s location and account
settings, so your app doesn’t need to maintain its own list of regions."

### Rule 2

Agents MUST use `requiredRegulatoryFeatures` (introduced in 26.4) to learn what
to do, and `isEligibleForAgeFeatures` (26.2) on earlier versions:

| `RegulatoryFeature` case | Apple's definition |
|---|---|
| `declaredAgeRangeRequired` | "the person is required to share their age range with your app" |
| `significantAppChangeRequiresParentalConsent` | "a parent or guardian is required to acknowledge and consent to a significant app change" |
| `significantAppChangeRequiresAdultNotification` | "adult users must acknowledge your app’s significant change" |

### Rule 3

Agents MUST NOT treat a thrown error as proof that nothing applies. Both
properties throw `AgeRangeService.Error.notAvailable` when the service is
unavailable.

### Rule 4

Agents MUST NOT skip age features on macOS only because the check is false. "In
macOS, `isEligibleForAgeFeatures` returns `false` because the system doesn’t
require Age Assurance for the person or device. However, you can still call
`requestAgeRange` in macOS to get the declared age range." The support page
still lists macOS 27.3 for California. Tell the developer that the two differ.

### Rule 5

Agents MUST date any regional status and check the support page before relying
on it. As of December 23, 2026:

| Region | Age category sharing | Support page requirement |
|---|---|---|
| California | Automatic when requested, for accounts created on or after January 1, 2027 | "iOS, iPadOS, or macOS 27.3 or later" |
| Texas | Automatic when requested, for accounts created on or after June 4, 2026 | "iOS or iPadOS 27.4 or later"; for significant changes (new minor accounts only), "iOS or iPadOS 26.2 or later" |
| Brazil | When the user, or a parent or guardian, agrees | "iOS or iPadOS 27.1 or later" |
| Alabama, Utah, Louisiana | "Coming soon"; Alabama's rollout is paused | None given |
| Indonesia, UAE | Account requirements "will soon apply in both countries" | None given |

In Texas and California only accounts created from those dates share
automatically, so keep handling a declined request.
The last column is not the version that introduced the API (Rule 2), which an
availability check uses. Quote both; do not derive one from the other.

### Rule 6

Agents MUST NOT tell a developer that using these APIs makes an app compliant.
"You are solely responsible for ensuring compliance with associated laws or
regulations that may apply to your app." Refer legal questions to counsel.

### Rule 7

Agents MUST NOT treat an 18+ rating as a substitute: "In regions where legally
required, you need to check the age of the people using your app with the
Declared Age Range API."

## Compliant Example

```swift
@available(iOS 26.4, *)   // Apple does not state the macOS result.
func mustRequestAgeRange() async throws -> Bool {
    try await AgeRangeService.shared.requiredRegulatoryFeatures
        .contains(.declaredAgeRangeRequired)   // The caller handles errors.
}
```
No region list, and an error is not turned into `false`. (Rules 1–3)

## Non-Compliant Example

```swift
let regulated = ["US-TX", "US-CA"].contains(storedRegion)
let eligible = (try? await AgeRangeService.shared.isEligibleForAgeFeatures) ?? false
```
Hard-codes regions (Rule 1), and turns an unavailable service into `false`
(Rule 3).

## Dependencies

None.

## References

-   [Apple Developer Support — Age assurance frameworks and updates](https://developer.apple.com/support/age-assurance/)
-   [Apple Developer — Declared Age Range](https://developer.apple.com/documentation/declaredagerange)
-   [Apple Developer — isEligibleForAgeFeatures](https://developer.apple.com/documentation/declaredagerange/agerangeservice/iseligibleforagefeatures)
-   [Apple Developer — requiredRegulatoryFeatures](https://developer.apple.com/documentation/declaredagerange/agerangeservice/requiredregulatoryfeatures)
-   [Apple Developer — AgeRangeService.RegulatoryFeature](https://developer.apple.com/documentation/declaredagerange/agerangeservice/regulatoryfeature)
