# Significant Update Consent

Status: Approved Version: 1.0.1

## Metadata

``` yaml
id: knowledge.age-assurance.significant-update-consent
artifact_type: knowledge
title: Significant Update Consent
version: 1.0.1
status: Approved
owner: Apple Agent Kit
summary: Defines the two significant-change flows -- parental consent for a minor with SignificantAppUpdateTopic and AskCenter, and acknowledgment for an adult with showSignificantUpdateAcknowledgment -- when each applies, blocking access until consent arrives, a specific description, and AskError.notAvailable for adults.
domain: Age Assurance
tags:
  - age-assurance
  - permissionkit
  - parental-consent
references:
  - https://developer.apple.com/documentation/permissionkit/significantappupdatetopic
  - https://developer.apple.com/documentation/permissionkit/askcenter/ask(_:in:)-8ks48
  - https://developer.apple.com/documentation/declaredagerange/agerangeservice/showsignificantupdateacknowledgment(in:updatedescription:)
  - https://developer.apple.com/documentation/declaredagerange/significantupdateaction
  - https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app
  - https://developer.apple.com/documentation/declaredagerange/implementing-age-assurance-and-permissions
  - https://developer.apple.com/documentation/storekit/testing-age-assurance-in-sandbox
  - https://developer.apple.com/support/age-assurance/
depends_on:
  - knowledge.age-assurance.regional-obligations
related:
  - knowledge.age-assurance.age-range-request
  - knowledge.age-assurance.consent-revocation-and-testing
  - knowledge.age-assurance.in-person-approval-and-results
last_updated: 2026-12-25
```

## Intent

This contract defines what an agent builds for a significant change: parental
consent for a minor, acknowledgment for an adult, and no access before either.

## Scope

### Included

-   Parental consent (26.2), adult acknowledgment (26.4), and blocking access

### Excluded

-   Reading `requiredRegulatoryFeatures` — see `regional-obligations`
-   Consent withdrawn later — see `consent-revocation-and-testing`
-   Whether a change is significant — the developer decides: "You determine
    what constitutes a significant app update based on applicable laws"
-   PermissionKit's communication topics — not covered

## Rules

### Rule 1

Agents MUST choose the flow from the required features and the age range:

-   Minor, `significantAppChangeRequiresParentalConsent`: the PermissionKit
    question.
-   Adult, `significantAppChangeRequiresAdultNotification`: the acknowledgment.
    Apple's sample shows it to "verified adults" and blocks an unverified one
    "until the person verifies their account in Settings"; ask the developer.
-   iOS 26.2 and 26.3, without `requiredRegulatoryFeatures`: use
    "`isEligibleForAgeFeatures` and `requestAgeRange(ageGates:_:_:in:)` rather
    than `significantAppChangeApprovalRequired`".

### Rule 2

Agents MUST block access first: "Until the parent provides consent, the child
must be prevented from accessing the significant update, which may include all
app and account data or specific features." An adult is notified "before they
continue using your app." New installs are exempt in Apple's sample: they "don’t
need to acknowledge it."

### Rule 3

Agents MUST take consent from `AskCenter.shared.responses(for:)`, only when
`response.choice.answer == .approval` and `response.question` is the pending
question. A return from `ask(_:in:)` means asked, not answered. The one exception
is `approveInPerson(approved: true)` on 27.0 — see `in-person-approval-and-results`.

### Rule 4

Agents MUST NOT send the PermissionKit question for an adult. "Calling
`AskCenter.ask(_:)` for an adult user throws this error", `AskError.notAvailable`.

### Rule 5

Agents MUST spell the adult API `showSignificantUpdateAcknowledgment`, not
"Acknowledgement" as the support page prints it. In SwiftUI it is an environment
value of type `SignificantUpdateAction`. The reference lists both for iOS, iPadOS,
and Mac Catalyst only, so agents MUST NOT offer them for macOS.

### Rule 6

Agents MUST name what changed in "concise, understandable language". Apple labels
"We've made improvements to the app." as vague.

## Compliant Example

```swift
@available(iOS 26.4, *) @MainActor
func askParent(about change: String, from controller: UIViewController) async throws {
    gate.block()   // An error leaves the gate closed; offer a retry.
    let required = try await AgeRangeService.shared.requiredRegulatoryFeatures
    guard required.contains(.significantAppChangeRequiresParentalConsent) else { return gate.open() }
    let topic = SignificantAppUpdateTopic(description: change)
    let question = PermissionQuestion(significantAppUpdateTopic: topic)
    gate.pendingID = question.id   // Persist it: an answer can arrive after a relaunch.
    try await AskCenter.shared.ask(question, in: controller)   // Still blocked.
}

@available(iOS 26.2, *) @MainActor
func listenForAnswers() async {   // Started when the app launches.
    for await response in AskCenter.shared.responses(for: SignificantAppUpdateTopic.self) {
        guard response.question.id == gate.pendingID else { continue }
        if response.choice.answer == .approval { gate.open() } else { gate.block() }
    }
}
```
For a minor, on 26.4 or later; only the pending question opens the gate. (Rules 1–4)

## Non-Compliant Example

```swift
let topic = SignificantAppUpdateTopic(description: "We've made improvements to the app.")
try await AskCenter.shared.ask(PermissionQuestion(significantAppUpdateTopic: topic), in: controller)
gate.open()
```
Vague (Rule 6), and access opens before a parent answers (Rules 2, 3).

## Dependencies

-   `knowledge.age-assurance.regional-obligations`

## References

-   [Apple Developer — SignificantAppUpdateTopic](https://developer.apple.com/documentation/permissionkit/significantappupdatetopic)
-   [Apple Developer — ask(_:in:)](https://developer.apple.com/documentation/permissionkit/askcenter/ask(_:in:)-8ks48)
-   [Apple Developer — showSignificantUpdateAcknowledgment(in:updateDescription:)](https://developer.apple.com/documentation/declaredagerange/agerangeservice/showsignificantupdateacknowledgment(in:updatedescription:))
-   [Apple Developer — SignificantUpdateAction](https://developer.apple.com/documentation/declaredagerange/significantupdateaction)
-   [Apple Developer — Requesting people’s age range information in your app](https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app)
-   [Apple Developer — Implementing age assurance and permissions](https://developer.apple.com/documentation/declaredagerange/implementing-age-assurance-and-permissions)
-   [Apple Developer — Testing age assurance in sandbox](https://developer.apple.com/documentation/storekit/testing-age-assurance-in-sandbox)
-   [Apple Developer Support — Age assurance frameworks and updates](https://developer.apple.com/support/age-assurance/)
