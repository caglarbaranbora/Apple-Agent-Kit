# Age Range Request

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.age-assurance.age-range-request
artifact_type: knowledge
title: Age Range Request
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how to call requestAgeRange -- the declared-age-range entitlement, up to three age gates with ranges of at least two years, the SwiftUI, UIKit and AppKit forms, reading lowerBound and upperBound when the system may override the gates, and handling a person who declines to share.
domain: Age Assurance
tags:
  - age-assurance
  - declaredagerange
references:
  - https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app
  - https://developer.apple.com/documentation/declaredagerange/agerangeservice/requestagerange(agegates:_:_:in:)-2go8c
  - https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerange/upperbound
  - https://developer.apple.com/documentation/declaredagerange/agerangeservice/error/notavailable
  - https://developer.apple.com/documentation/declaredagerange/agerangeservice/error/declinedonboarding
  - https://developer.apple.com/documentation/storekit/testing-age-assurance-in-sandbox
depends_on: []
related:
  - knowledge.age-assurance.age-range-declaration
  - knowledge.age-assurance.regional-obligations
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent asks for a person's age range and reads the
answer, including where the range does not follow the gates the app asked for.

## Scope

### Included

-   The entitlement, the age gates, and the SwiftUI, UIKit, and AppKit forms
    (iOS, iPadOS, Mac Catalyst, and macOS 26.0)
-   `lowerBound`, `upperBound`, regional override, declining, cached ranges

### Excluded

-   How the age was set — see `age-range-declaration`
-   Whether the app has to ask — see `regional-obligations`
-   `activeParentalControls` and communication limits — not covered

## Rules

### Rule 1

Agents MUST enable the capability before calling the API: "add the
`com.apple.developer.declared-age-range` entitlement to your app by enabling
the Declared Age Range capability on your target in Xcode."

### Rule 2

Agents MUST pass one to three gates: "You can specify up to three age gates,
which create up to four possible age ranges. Each range must be at least two
years in duration."

### Rule 3

Agents MUST use the `requestAgeRange` environment action in SwiftUI, or
`AgeRangeService.shared.requestAgeRange(ageGates:_:_:in:)` with a
`UIViewController` in UIKit or an `NSWindow` in AppKit.

### Rule 4

Agents MUST grant access by comparing `lowerBound` with a number: "Use the
`lowerBound` value to enforce minimum ages in your app." When it is `nil`, "the
person is below your lowest age gate"; when `upperBound` is `nil`, "the person
meets or exceeds your highest age gate."

### Rule 5

Agents MUST NOT assume the bounds match the requested gates: "The system may
return age ranges that override the age gates you specify based on the person’s
location and applicable regulations." So after a request with one gate of 18, a
non-`nil` `lowerBound` does not prove the person is an adult.

### Rule 6

Agents MUST decide adulthood from `lowerBound`, never from the `else` branch of
`upperBound < 18`. The `upperBound` page says the value "equals the highest age
gate that exceeds the person’s declared age", so a minor can return 18, while
the Sandbox cases return 12, 15, and 17. Apple's samples use `<`; where
`upperBound` is needed, use `<=`, which holds under both descriptions.

### Rule 7

Agents MUST handle every way of declining, and MUST NOT read any as an age: the
response `declinedSharing` in a nonregulated region; the error `notAvailable`,
thrown "when the system prompts a person and they decide not to share their age
range with your app"; and, from 27.0, the error `declinedOnboarding`, "when the
person dismisses or opts out of the system onboarding interface".

### Rule 8

Agents MUST NOT promise that a birthday changes the range at once: "the API
continues returning the previous range until the anniversary of their original
declaration", unless the person updates it in Settings.

## Compliant Example

```swift
// In a SwiftUI view that imports DeclaredAgeRange:
@Environment(\.requestAgeRange) private var requestAgeRange

func canShowAdultContent() async -> Bool {
    guard let response = try? await requestAgeRange(ageGates: 18),
          case let .sharing(ageRange) = response,
          let lowerBound = ageRange.lowerBound else {
        return false   // Unknown or below the gate: hide it, but assume no age.
    }
    return lowerBound >= 18
}
```
The comparison still holds when a region returns 13–15 or 16–17. (Rules 2–5, 7)

## Non-Compliant Example

```swift
let response = try await requestAgeRange(ageGates: 17, 18)
if case let .sharing(ageRange) = response, ageRange.lowerBound != nil {
    unlockAdultContent()
}
```
The range from 17 to 18 is shorter than two years (Rule 2), and any non-`nil`
`lowerBound` unlocks adult content, including a regional 13 (Rules 4, 5).

## Dependencies

None.

## References

-   [Apple Developer — Requesting people’s age range information in your app](https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app)
-   [Apple Developer — requestAgeRange(ageGates:_:_:in:)](https://developer.apple.com/documentation/declaredagerange/agerangeservice/requestagerange(agegates:_:_:in:)-2go8c)
-   [Apple Developer — upperBound](https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerange/upperbound)
-   [Apple Developer — AgeRangeService.Error.notAvailable](https://developer.apple.com/documentation/declaredagerange/agerangeservice/error/notavailable)
-   [Apple Developer — AgeRangeService.Error.declinedOnboarding](https://developer.apple.com/documentation/declaredagerange/agerangeservice/error/declinedonboarding)
-   [Apple Developer — Testing age assurance in sandbox](https://developer.apple.com/documentation/storekit/testing-age-assurance-in-sandbox)
