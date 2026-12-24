# Age Range Declaration

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.age-assurance.age-range-declaration
artifact_type: knowledge
title: Age Range Declaration
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how to read ageRangeDeclaration -- selfDeclared, guardianDeclared and confirmed, the six deprecated 26.2 cases, what Apple says about when they stop being returned (iOS 26.5), and how to branch for earlier OS versions.
domain: Age Assurance
tags:
  - age-assurance
  - declaredagerange
  - agerangedeclaration
references:
  - https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerangedeclaration
  - https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerangedeclaration/confirmed
  - https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app
  - https://developer.apple.com/support/age-assurance/
depends_on:
  - knowledge.age-assurance.age-range-request
related:
  - knowledge.age-assurance.regional-obligations
  - knowledge.age-assurance.consent-revocation-and-testing
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent reads `ageRangeDeclaration`: who set the age
range, and whether it was confirmed. It says nothing about how old the person
is; the bounds do that.

## Scope

### Included

-   `selfDeclared` and `guardianDeclared` (introduced in 26.0) and `confirmed`
    (26.5)
-   The six deprecated cases (introduced in 26.2) and earlier OS versions

### Excluded

-   Requesting the range and reading its bounds — see `age-range-request`
-   Which declaration a law accepts — a question for the developer's counsel

## Rules

### Rule 1

Agents MUST read the three current cases by Apple's definitions:

| Case | Apple's definition |
|---|---|
| `selfDeclared` | "the person signed in to iCloud to set their own age range" |
| `guardianDeclared` | "a parent, guardian, or Family Organizer in a Family Sharing group set the age range" |
| `confirmed` | "a person confirmed their age-range declaration" |

The property is optional, so agents MUST also handle `nil`: the system provides
the declaration "when available."

### Rule 2

Agents MUST NOT read `confirmed` as "adult". The system returns it "for any age
range that someone confirmed with one of these methods, including ranges for
people under 18." The methods are a selfie, a credit card, and a government ID.

### Rule 3

Agents MUST NOT build a feature that needs to know the confirmation method. "On
iOS 26.5 and iPadOS 26.5, or later, the API no longer reports which specific
method was used to confirm the age range, so the paymentChecked and
governmentIDChecked values are not returned for these people." Rule 2's sentence
covers ranges a parent or guardian confirmed. Apple makes no such statement
about the two `ByOtherMethod` cases, so agents MUST NOT claim one.

### Rule 4

Agents MUST handle `confirmed` when they update code that checks the older
cases: "Update your app to handle the new value, and rebuild against the iOS
26.5 and iPadOS 26.5 SDKs, or later." Apple lists six as deprecated:
`paymentChecked`, `governmentIDChecked`, `checkedByOtherMethod`,
`guardianPaymentChecked`, `guardianGovernmentIDChecked`, and
`guardianCheckedByOtherMethod`.

### Rule 5

Agents MUST put `confirmed` behind an iOS 26.5 or macOS 26.5 availability check
and keep a default path for earlier versions. Apple's sample handles only
`selfDeclared` and `guardianDeclared` there, while the API reference introduces
the deprecated cases in 26.2.

### Rule 6

Agents MUST ask the developer which declarations are enough for a feature, and
MUST NOT choose a legal threshold. Apple's guidance is "Apply appropriate
controls based on the declaration method." Its sample blocks an adult without a
verified account; see `significant-update-consent`.

## Compliant Example

```swift
import DeclaredAgeRange

enum AgeSource { case person, guardian, confirmed, unknown }

func source(of declaration: AgeRangeService.AgeRangeDeclaration?) -> AgeSource {
    if #available(iOS 26.5, macOS 26.5, *), declaration == .confirmed {
        return .confirmed
    }
    switch declaration {
    case .selfDeclared: return .person
    case .guardianDeclared: return .guardian
    default: return .unknown   // nil, or a deprecated case before 26.5.
    }
}
```
Handles the new value, `nil`, and earlier versions. (Rules 1, 4, 5)

## Non-Compliant Example

```swift
if ageRange.ageRangeDeclaration == .governmentIDChecked {
    unlockAdultContent()
}
```
Never true on iOS 26.5 or later for a government ID check (Rule 3), and it
takes a declaration as proof of adulthood without reading `lowerBound`
(Rule 2).

## Dependencies

-   `knowledge.age-assurance.age-range-request`

## References

-   [Apple Developer — AgeRangeService.AgeRangeDeclaration](https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerangedeclaration)
-   [Apple Developer — AgeRangeDeclaration.confirmed](https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerangedeclaration/confirmed)
-   [Apple Developer — Requesting people’s age range information in your app](https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app)
-   [Apple Developer Support — Age assurance frameworks and updates](https://developer.apple.com/support/age-assurance/)
