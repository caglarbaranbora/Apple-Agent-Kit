# Errors and Guardrails

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.foundation-models.errors-and-guardrails
artifact_type: knowledge
title: Errors and Guardrails
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines which errors to catch -- LanguageModelError, SystemLanguageModel.Error and LanguageModelSession.Error (iOS 27, Xcode 27) versus the deprecated GenerationError -- plus guardrail violations, refusals, permissive guardrails, acceptable use, and re-testing prompts when the OS model changes.
domain: Foundation Models
tags:
  - foundation-models
references:
  - https://developer.apple.com/documentation/foundationmodels/languagemodelsession/generationerror
  - https://developer.apple.com/documentation/foundationmodels/languagemodelsession/generationerror/decodingfailure(_:)
  - https://developer.apple.com/documentation/foundationmodels/languagemodelerror
  - https://developer.apple.com/documentation/foundationmodels/languagemodelerror/refusal(_:)
  - https://developer.apple.com/documentation/foundationmodels/languagemodelsession/error
  - https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel/error
  - https://developer.apple.com/documentation/foundationmodels/privatecloudcomputelanguagemodel/error
  - https://developer.apple.com/documentation/foundationmodels/adding-server-side-intelligence-with-private-cloud-compute
  - https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output
  - https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel/guardrails/permissivecontenttransformations
  - https://developer.apple.com/documentation/foundationmodels/supporting-languages-and-locales-with-foundation-models
  - https://developer.apple.com/documentation/foundationmodels/updating-prompts-for-new-model-versions
  - https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models
  - https://developer.apple.com/documentation/updates/foundationmodels
  - https://developer.apple.com/support/terms/acceptable-use-requirements-for-the-foundation-models-framework
depends_on: []
related:
  - knowledge.foundation-models.sessions-and-context-window
  - knowledge.foundation-models.tool-calling
last_updated: 2026-12-24
```

## Intent

How an agent handles what a request throws, and what a model declines to do.

## Scope

### Included

-   Session and model errors, guardrails, refusals, acceptable use

### Excluded

-   Recovery — see `sessions-and-context-window`; `ToolCallError` — see `tool-calling`

## Rules

### Rule 1

Agents MUST catch the new types in an app built with Xcode 27: the framework
"throws `LanguageModelError`, `SystemLanguageModel.Error`, or
`LanguageModelSession.Error` instead" of `GenerationError`, which is deprecated in
27.0. Keep the old `catch` too if the app supports version 26. An app built with
Xcode 26 still receives `GenerationError`.

| Before 27: `GenerationError` | 27.0 |
|---|---|
| `exceededContextWindowSize` | `LanguageModelError.contextSizeExceeded` |
| `guardrailViolation`, `refusal`, `rateLimited`, `unsupportedLanguageOrLocale` | The same name in `LanguageModelError` |
| `unsupportedGuide` | `LanguageModelError.unsupportedGenerationGuide` |
| `concurrentRequests` | `LanguageModelSession.Error.concurrentRequests` |
| `assetsUnavailable` | `SystemLanguageModel.Error.assetsUnavailable` |
| `decodingFailure` | `GeneratedContent.ParsingError` |
| None | `LanguageModelError`: `timeout`, `unsupportedCapability`, `unsupportedTranscriptContent` |

### Rule 2

Agents MUST also handle `PrivateCloudComputeLanguageModel.Error` when a session
uses that model: `quotaLimitReached` (don't retry), `serviceUnavailable`, and
`networkFailure`, which means PCC is unreachable although a network is available.

### Rule 3

Agents MUST treat a refusal and a guardrail violation as different results. A
refusal "can happen for prompts that do not violate any guardrail policy".

-   Typed response: throws `refusal`. Its `explanation` can fail; have a fixed message.
-   `String` response: nothing is thrown; the refusal is the text.

### Rule 4

Agents MUST NOT present `.permissiveContentTransformations` as turning safety off.
For string responses the session skips the guardrail checks and only the model's own
refusals remain; typed responses keep the default guardrails. PCC has no such setting.

### Rule 5

Agents MUST NOT rely on guardrails alone: they "are only for supported languages and
locales." For open input, limit the output to an enumeration, or add a deny list.

### Rule 6

Agents MUST tell the developer when a feature falls under Apple's prohibited uses,
including "inaccurate or dangerous outputs", or unsupervised decisions with a material
impact on individual rights, "in high-risk domains, including in employment, medical,
legal, or finance". MUST NOT circumvent guardrails.

### Rule 7

Agents MUST re-test every prompt when the model changes. The on-device model changed in
26.4 and 27; the PCC model can change at any time. Keep prompt versions behind
`if #available`; on 27 read `SystemLanguageModel.default.variant` to tell models apart.

## Compliant Example

```swift
import FoundationModels

enum Failure { case tooLong, declined, other }
func classify(_ error: any Error) -> Failure {
    if #available(iOS 27.0, macOS 27.0, visionOS 27.0, *) {
        switch error as? LanguageModelError {
        case .contextSizeExceeded: return .tooLong
        case .guardrailViolation, .refusal: return .declined
        default: return .other
        }
    }
    switch error as? LanguageModelSession.GenerationError {   // Version 26.
    case .exceededContextWindowSize: return .tooLong
    case .guardrailViolation, .refusal: return .declined
    default: return .other
    }
}
```
Handles the errors of both versions. (Rule 1)

## Non-Compliant Example

```swift
do { answer = try await session.respond(to: prompt).content }
catch LanguageModelSession.GenerationError.exceededContextWindowSize { startNewSession() }
```
Built with Xcode 27, this never matches on iOS 27. (Rule 1)

## Dependencies

None

## References

-   [Apple Developer Support — Acceptable use requirements](https://developer.apple.com/support/terms/acceptable-use-requirements-for-the-foundation-models-framework)
