# Model Availability and Selection

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.foundation-models.model-availability-and-selection
artifact_type: knowledge
title: Model Availability and Selection
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how to check that a Foundation Models model can run -- each unavailable reason and what changed in iOS 27, locale support, fallback UI -- and how to choose between SystemLanguageModel, PrivateCloudComputeLanguageModel (iOS 27, managed entitlement, daily quota) and other LanguageModel types.
domain: Foundation Models
tags:
  - foundation-models
  - private-cloud-compute
references:
  - https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models
  - https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel
  - https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel/supportslocale(_:)
  - https://developer.apple.com/documentation/foundationmodels/supporting-languages-and-locales-with-foundation-models
  - https://developer.apple.com/documentation/foundationmodels/adding-server-side-intelligence-with-private-cloud-compute
  - https://developer.apple.com/private-cloud-compute/
  - https://developer.apple.com/documentation/foundationmodels/running-a-core-ai-model-in-a-foundation-models-session
  - https://developer.apple.com/documentation/foundationmodels/languagemodelcapabilities
depends_on: []
related:
  - knowledge.foundation-models.sessions-and-context-window
  - knowledge.foundation-models.errors-and-guardrails
last_updated: 2026-12-24
```

## Intent

How an agent picks a feature's model, and what the app shows when it can't run.

## Scope

### Included

-   `SystemLanguageModel` (iOS, iPadOS, macOS, visionOS 26.0; Apple lists no
    watchOS or tvOS version)
-   `PrivateCloudComputeLanguageModel`, "PCC" (iOS, iPadOS, macOS, visionOS,
    watchOS 27.0) and other `LanguageModel` types (27.0, watchOS and tvOS too)

### Excluded

-   Context sizes and token counts — see `sessions-and-context-window`
-   Errors thrown during a request — see `errors-and-guardrails`

## Rules

### Rule 1

Agents MUST check `availability` before offering the feature, and handle each
reason, with a default branch for reasons added later:

| Reason | Model | What to do |
|---|---|---|
| `deviceNotEligible` | Both | Alternative UI that mentions settings and free storage, or another model (Rule 7) |
| `modelNotReady` | System | Say it is temporarily unavailable; ask to try later |
| `systemNotReady` | PCC | The same |
| `appleIntelligenceNotEnabled` | System | Version 26 only: ask to turn it on in Settings |

### Rule 2

Agents MUST NOT tell people on version 27 to turn on Apple Intelligence: "In iOS
27, iPadOS 27, macOS 27, and visionOS 27 or later, Apple Intelligence is on by
default and can no longer be turned off."

### Rule 3

Agents MUST check the language with `supportsLocale(_:)`, not by searching
`supportedLanguages`, because it "also takes language fallbacks into
consideration." On PCC it is `async throws`. On `false`, explain it and disable the
feature. Outside US English, put "The person's locale is \(locale.identifier)." in the
instructions; Apple trained the model on that phrase.

### Rule 4

Agents MUST start with the on-device model, except on watchOS, and move to PCC only on
evidence: "If you determine your feature needs more reasoning capability or context
size, then use PCC." PCC needs a network and has a daily limit.

### Rule 5

Agents MUST NOT treat PCC's `.available` as permission to use it. It "returns
`.available` even if your app isn’t permitted to run the model", and "Without the
PCC entitlement, your app crashes with a fatal error when you send the model a
prompt for the first time." Before writing PCC code, agents MUST tell the
developer about the managed entitlement `com.apple.developer.private-cloud-compute`
and Apple's conditions: enrollment in the App Store Small Business Program and
"fewer than 2 million first-time app downloads from any of their apps on the App
Store." PCC apps ship only on the App Store; test with TestFlight or ad hoc builds.

### Rule 6

Agents MUST check `quotaUsage.isLimitReached` as well as `availability`, and fall back
to the on-device model without a network or before version 27. watchOS has no on-device
model: show an alternative UI there. The watch needs a paired iPhone with Apple
Intelligence. Keep one shared PCC instance "for the best performance".

### Rule 7

Agents SHOULD offer another `LanguageModel` type where Apple Intelligence can't run,
such as `CoreAILanguageModel` from Apple's `coreai-models` package (27.0). Check
`capabilities.contains(_:)` before using guided generation or tools with it.

## Compliant Example

```swift
import FoundationModels

enum Feature { case ready, askForSettings, tryLater, unsupported }

func onDeviceFeature() -> Feature {
    let model = SystemLanguageModel.default
    switch model.availability {
    case .available:
        return model.supportsLocale() ? .ready : .unsupported
    case .unavailable(.appleIntelligenceNotEnabled): return .askForSettings   // iOS 26.
    case .unavailable(.modelNotReady): return .tryLater
    case .unavailable: return .unsupported
    }
}
```
One outcome per reason, including later ones. (Rules 1, 3)

## Non-Compliant Example

```swift
let model = PrivateCloudComputeLanguageModel()
if model.isAvailable {
    let session = LanguageModelSession(model: model)
    summary = try await session.respond(to: text).content
}
```
Without the entitlement this crashes at `respond` (Rule 5). It also ignores the
quota and has no on-device fallback (Rule 6).

## Dependencies

None

## References

-   [Apple Developer — Detecting available Apple Foundation Models](https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models)
