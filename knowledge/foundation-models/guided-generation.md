# Guided Generation

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.foundation-models.guided-generation
artifact_type: knowledge
title: Guided Generation
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how to generate typed output -- @Generable types and @Guide constraints, why property order matters, streaming snapshots with PartiallyGenerated and GenerationID, schemas in the prompt, and runtime schemas with DynamicGenerationSchema.
domain: Foundation Models
tags:
  - foundation-models
  - generable
references:
  - https://developer.apple.com/documentation/foundationmodels/generating-swift-data-structures-with-guided-generation
  - https://developer.apple.com/documentation/foundationmodels/generationguide
  - https://developer.apple.com/documentation/foundationmodels/generationid
  - https://developer.apple.com/documentation/foundationmodels/languagemodelsession/responsestream
  - https://developer.apple.com/documentation/foundationmodels/languagemodelsession/streamresponse(to:generating:includeschemainprompt:options:)
  - https://developer.apple.com/documentation/foundationmodels/prompting-an-on-device-foundation-model
  - https://developer.apple.com/documentation/foundationmodels/dynamicgenerationschema
  - https://developer.apple.com/documentation/foundationmodels/dynamicgenerationschema/null
  - https://developer.apple.com/documentation/foundationmodels/generationschema/schemaerror
  - https://developer.apple.com/documentation/foundationmodels/languagemodelerror/unsupportedgenerationguide(_:)
depends_on: []
related:
  - knowledge.foundation-models.sessions-and-context-window
  - knowledge.foundation-models.tool-calling
last_updated: 2026-12-24
```

## Intent

How an agent gets Swift values from a model, and shows them as they arrive.

## Scope

### Included

-   `@Generable`, `@Guide`, streaming, and schemas built at runtime

### Excluded

-   Refusals — see `errors-and-guardrails`; tools — see `tool-calling`

## Rules

### Rule 1

Agents MUST ask for a `@Generable` type with `respond(to:generating:)` when code
uses the answer, and MUST NOT ask for JSON in the prompt and decode it. Use
`@Generable` on structures and enumerations (the compiler rejects actors, although
Apple's article lists them), and `@Guide` only on stored properties.

### Rule 2

Agents MUST declare properties in the order the model needs to produce them:
"The model generates `Generable` properties in the order they’re declared." A
property that explains or plans goes before the answer.

### Rule 3

Agents MUST use a guide for a limit the code relies on, not a sentence in the
prompt: `.range`, `.minimum`, `.maximum` for numbers; `.count`, `.minimumCount`,
`.maximumCount` for arrays; `.anyOf`, `.constant`, `.pattern` for strings. A model
can reject a guide: "many models don’t support certain guides using certain regex
patterns."

### Rule 4

Agents SHOULD add a description only where the property name isn't clear. The model
receives the type as a JSON schema, which uses the context window.

### Rule 5

When streaming, agents MUST replace the shown value with each snapshot, not append
it: a `ResponseStream` is "An async sequence of snapshots of partially generated
content." Properties of the type's `PartiallyGenerated` form can still be `nil`.

### Rule 6

Agents MUST identify streamed list items with `var id = GenerationID()`, not a `UUID`,
and write it exactly so: with the type annotation of Apple's sample it does not
compile. The ID is stable only among one response's partial values; never save it.

### Rule 7

Agents MUST use `respond`, not `streamResponse`, when running in the background,
"to reduce the likelihood of encountering `LanguageModelError.rateLimited(_:)`
errors."

### Rule 8

Agents SHOULD leave `includeSchemaInPrompt` at `true`, unless the model knows the
format from training or "exhaustive examples during this session."

### Rule 9

Agents MUST use `DynamicGenerationSchema` only when the choices are known at
runtime. `GenerationSchema(root:dependencies:)` throws for duplicate names,
undefined references, and an empty `anyOf` list. Read `response.content` with
`GeneratedContent.value(_:forProperty:)`. For an optional value, use a choice such as
`anyOf: [person, .null]` (26.4).

## Compliant Example

```swift
import FoundationModels

@Generable struct Review {
    var reasoning: String
    @Guide(description: "Score for the recipe", .range(1...5))
    var score: Int
    @Guide(.maximumCount(3))
    var tips: [Tip]
    @Generable struct Tip {
        var id = GenerationID()
        var text: String
    }
}

func stream(_ recipe: String, into show: (Review.PartiallyGenerated) -> Void) async throws {
    let session = LanguageModelSession()
    for try await snapshot in session.streamResponse(to: recipe, generating: Review.self) {
        show(snapshot.content)
    }
}
```
Reasoning first, limits as guides, snapshots replaced. (Rules 2, 3, 5, 6)

## Non-Compliant Example

```swift
let answer = try await session.respond(to: "Rate 1 to 5. Reply only with JSON: \(recipe)")
let review = try JSONDecoder().decode(Review.self, from: Data(answer.content.utf8))
```
Nothing forces the reply to be JSON or the score to be in range. (Rules 1, 3)

## Dependencies

None

## References

-   [Apple Developer — Generating Swift data structures with guided generation](https://developer.apple.com/documentation/foundationmodels/generating-swift-data-structures-with-guided-generation)
