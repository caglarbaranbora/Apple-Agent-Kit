# Tool Calling

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.foundation-models.tool-calling
artifact_type: knowledge
title: Tool Calling
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how to write and offer a Tool -- arguments, output, concurrent calls, how many tools to pass, GenerationOptions.ToolCallingMode (iOS 27) and the exit condition required mode needs, ToolCallError, and what happens to the transcript when a tool throws.
domain: Foundation Models
tags:
  - foundation-models
  - tool-calling
references:
  - https://developer.apple.com/documentation/foundationmodels/expanding-generation-with-tool-calling
  - https://developer.apple.com/documentation/foundationmodels/tool
  - https://developer.apple.com/documentation/foundationmodels/tool/call(arguments:)
  - https://developer.apple.com/documentation/foundationmodels/tool/includesschemaininstructions
  - https://developer.apple.com/documentation/foundationmodels/generationoptions/toolcallingmode-swift.struct
  - https://developer.apple.com/documentation/foundationmodels/transcripterrorhandlingpolicy
  - https://developer.apple.com/documentation/foundationmodels/managing-the-context-window
depends_on:
  - knowledge.foundation-models.guided-generation
related:
  - knowledge.foundation-models.sessions-and-context-window
  - knowledge.foundation-models.errors-and-guardrails
last_updated: 2026-12-24
```

## Intent

How an agent lets a model call the app's code, and handles a call that fails.

## Scope

### Included

-   The `Tool` protocol, `ToolCallError`, and tool calling modes (27.0)

### Excluded

-   Arguments' types and guides — see `guided-generation`
-   Dynamic profiles, except as the exit from `.required` — not covered

## Rules

### Rule 1

Agents MUST give a tool a unique `name`, a short `description`, and a `@Generable`
`Arguments` type, and return a `PromptRepresentable` value, typically a `String` or
a `@Generable` type. Leave `includesSchemaInInstructions` at `true`, unless the model
was trained on the tool.

### Rule 2

Agents MUST make a tool safe to run in parallel: `call(arguments:)` "may be invoked
concurrently with itself or with other tools." `Tool` requires `Sendable`.

### Rule 3

Agents SHOULD pass "no more than three to five tools per request": each definition
and output uses the context window.

### Rule 4

Agents MUST NOT use a tool for data every request needs: "If the model always needs
specific information, retrieve it directly and include it in your prompt rather
than relying on tool calling."

### Rule 5

Agents MUST NOT rely on the prompt to force or prevent a call. Set
`GenerationOptions(toolCallingMode:)` on 27.0; on 26 the model decides.

| Mode | Apple's definition |
|---|---|
| `.allowed` (default) | "The model may call tools." |
| `.required` | "The model must call one or more tools before it can respond." |
| `.disallowed` | "The model can’t call any tools and responds using only its own knowledge." |

### Rule 6

Agents MUST give `.required` an exit. One call doesn't end it: "you must define an
exit condition by either throwing an error from a tool’s `call(arguments:)` method
or by changing the mode dynamically using a `LanguageModelSession.DynamicProfile`;
otherwise, the model continues to call the tool."

### Rule 7

Agents MUST choose how a tool fails. Throw to stop the request: the session throws
`LanguageModelSession.ToolCallError` with your error in `underlyingError`. To let
the model continue, return a short string such as “Cannot access the database.”

### Rule 8

Agents MUST NOT expect the failed turn in the transcript: after a tool throws, "the
framework rolls back the transcript to a previously known valid state." To keep
it, set `LanguageModelSession.transcriptErrorHandlingPolicy`, or the modifier of that
name on a dynamic profile, to `.preserveTranscript` (27.0).

## Compliant Example

```swift
import FoundationModels

struct RecipeSearch: Tool {
    let name = "searchRecipes"
    let description = "Searches the person's saved recipes."
    @Generable struct Arguments { var term: String }
    func call(arguments: Arguments) async throws -> [String] { ["Rye", "Sourdough"] }
}

@available(iOS 27.0, macOS 27.0, visionOS 27.0, *)
extension SessionPropertyValues {
    @SessionPropertyEntry var searchCount: Int = 0
}
@available(iOS 27.0, macOS 27.0, visionOS 27.0, *)
struct SearchFirst: LanguageModelSession.DynamicProfile {
    @SessionProperty(\.searchCount) var searchCount
    var body: some LanguageModelSession.DynamicProfile {
        Profile { RecipeSearch() }
            .toolCallingMode(searchCount < 1 ? .required : .allowed)
            .onToolCall { searchCount += 1 }
    }
}
```
Use `LanguageModelSession(profile: SearchFirst())`: one forced search. (Rules 1, 5, 6)

## Non-Compliant Example

```swift
let session = LanguageModelSession(tools: [RecipeSearch()])
let options = GenerationOptions(toolCallingMode: .required)
let answer = try await session.respond(to: "What's a good rye recipe?", options: options)
```
Nothing throws or changes the mode, so the model keeps calling the tool. (Rule 6)

## Dependencies

-   `knowledge.foundation-models.guided-generation`

## References

-   [Apple Developer — Expanding generation with tool calling](https://developer.apple.com/documentation/foundationmodels/expanding-generation-with-tool-calling)
