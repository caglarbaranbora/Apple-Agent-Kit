# Sessions and Context Window

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.foundation-models.sessions-and-context-window
artifact_type: knowledge
title: Sessions and Context Window
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how to use LanguageModelSession -- when to reuse a session, keeping untrusted input out of instructions, one request at a time, prewarm timing -- and how to budget and recover the context window with contextSize and tokenCount(for:) instead of a fixed 4,096.
domain: Foundation Models
tags:
  - foundation-models
  - languagemodelsession
references:
  - https://developer.apple.com/documentation/foundationmodels/languagemodelsession
  - https://developer.apple.com/documentation/foundationmodels/managing-the-context-window
  - https://developer.apple.com/documentation/foundationmodels/generating-content-and-performing-tasks-with-foundation-models
  - https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models
  - https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output
  - https://developer.apple.com/documentation/foundationmodels/languagemodelsession/isresponding
  - https://developer.apple.com/documentation/foundationmodels/languagemodelsession/prewarm(promptprefix:)
  - https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel/contextsize
  - https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel/tokencount(for:)
  - https://developer.apple.com/documentation/foundationmodels/generationoptions/maximumresponsetokens
depends_on: []
related:
  - knowledge.foundation-models.model-availability-and-selection
  - knowledge.foundation-models.errors-and-guardrails
last_updated: 2026-12-24
```

## Intent

How an agent creates and reuses a session, and keeps it inside a context window
whose size depends on the device and the OS version.

## Scope

### Included

-   Instructions and prompts, one request at a time, `prewarm(promptPrefix:)`
-   `contextSize`, `tokenCount(for:)` (26.4), recovery when the window is full

### Excluded

-   Error types per OS version — see `errors-and-guardrails`
-   Dynamic profiles, prompt caching and images — not covered

## Rules

### Rule 1

Agents SHOULD create a new session for each single-turn request, and reuse one when
the model needs the earlier turns: each turn uses more of the same window.

### Rule 2

Agents MUST put only their own text in instructions, and input from people or
from external sources in the prompt: "A session obeys instructions over a prompt,
so don’t include input from people or any unverified input in the instructions."

### Rule 3

Agents MUST send one request at a time per session: "You should not call any of
the respond methods while this property is `true`" — the property is
`isResponding`. Disable the control that sends the request.

### Rule 4

Agents SHOULD call `prewarm(promptPrefix:)` on a sign that a request is coming,
such as typing in a text field, and only with "a window of at least 1 second
before the call to a respond method" — not on the line before it.

### Rule 5

Agents MUST NOT hard-code 4,096 tokens. Check availability, then read `contextSize`
(back-deployed to iOS 26.0; on PCC it is `async throws`, 27.0). Apple's sizes:

| Model | Context window |
|---|---|
| On-device model in version 26; AFM 3 Core in 27.0 and 27.1 | 4K |
| AFM 3 Core in 27.2 and later | 8K; 4K on the M1 family |
| AFM 3 Core Advanced (27.0) | 8K |
| Private Cloud Compute | 32K |

### Rule 6

Agents MUST count everything the window holds: "all prompts, instructions, tool
definitions and their input and output, generable type schemas, and all of the
model’s responses." Measure with `tokenCount(for:)` (iOS, macOS, visionOS 26.4),
which takes instructions, a prompt, tools, a schema, or transcript entries. It is
a `SystemLanguageModel` method.

### Rule 7

When the window is full, "the session can no longer process additional requests".
Agents MUST shorten the transcript: trim `session.transcript` in place (27.0), or
continue in a new session (the only way on 26). Apple's sample keeps the first entry,
which "often contains important instructions", and the last. Pass `model` and `tools`
again; without `model` the new session uses the on-device model.

### Rule 8

Agents MUST split input that doesn't fit into chunks with a session for each, and
then combine the results. Agents MUST NOT use `maximumResponseTokens` to make
content fit: "the framework terminates the response early, without throwing an
error." Ask for a shorter answer in the prompt.

## Compliant Example

```swift
import FoundationModels

func continued(from old: LanguageModelSession, tools: [any Tool]) -> LanguageModelSession {
    let entries = old.transcript
    let kept = entries.count > 1 ? [entries.first, entries.last] : [entries.first]
    return LanguageModelSession(tools: tools,
                                transcript: Transcript(entries: kept.compactMap { $0 }))
}

@available(iOS 26.4, macOS 26.4, visionOS 26.4, *)
func fits(_ prompt: String, reservedForAnswer: Int) async throws -> Bool {
    let model = SystemLanguageModel.default
    return try await model.tokenCount(for: prompt) + reservedForAnswer < model.contextSize
}
```
For the on-device model. `fits` measures a session without tools. (Rules 5, 6, 7)

## Non-Compliant Example

```swift
let session = LanguageModelSession(instructions: "Help \(userName). Notes: \(webPageText)")
session.prewarm()
let answer = try await session.respond(to: String(question.prefix(4096 * 4)))
```
Unverified text in instructions, no time to prewarm, a fixed size. (Rules 2, 4, 5)

## Dependencies

None

## References

-   [Apple Developer — Managing the context window](https://developer.apple.com/documentation/foundationmodels/managing-the-context-window)
