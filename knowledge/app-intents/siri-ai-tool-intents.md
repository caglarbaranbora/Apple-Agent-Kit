# Siri AI Tool Intents

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.app-intents.siri-ai-tool-intents
artifact_type: knowledge
title: Siri AI Tool Intents
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how a custom app intent and custom app entities become usable by Siri AI in the 27.3 Developer Preview - the @AppIntent(.tool) macro and ToolIntent, when not to add it, the schema form, required titles and descriptions, the effect on App Shortcuts, entity authentication and visibility, @AppEntity(.generable), findability, availability annotations and app skills.
domain: App Intents
tags:
  - app-intents
  - siri-ai
references:
  - https://developer.apple.com/documentation/appintents/bringing-custom-actions-and-content-to-siri
  - https://developer.apple.com/documentation/appintents/toolintent
  - https://developer.apple.com/documentation/appintents/appintent(_:)
  - https://developer.apple.com/documentation/appintents/appintent(_:schema:)
  - https://developer.apple.com/documentation/appintents/app-schema-domains
  - https://developer.apple.com/documentation/appintents/generableentity
  - https://developer.apple.com/documentation/appintents/intentvisibility
  - https://developer.apple.com/documentation/appintents/orchestrating-complex-actions-with-app-skills
depends_on:
  - knowledge.app-intents.app-intent-declaration-and-parameters
  - knowledge.app-intents.siri-ai-preview-availability
related:
  - knowledge.app-intents.app-entities-and-queries
  - knowledge.app-intents.app-shortcuts-and-siri-phrases
last_updated: 2026-12-25
```

## Intent

This contract defines how an AI coding agent lets Siri AI perform an app's custom action and understand its custom content, when no app schema domain covers them. This is a Developer Preview that may change: per Apple, "During the preview, the App Intents API and Siri functionality may change." The cited pages were read on 2026-12-25 and the code was compiled with Xcode 27.3; read the pages again before relying on a detail.

## Scope

### Included

-   `@AppIntent(.tool)`, `ToolIntent`, `@AppIntent(.tool, schema:)`, and which intents must not be tools
-   Titles, descriptions, authentication policy and visibility; `@AppEntity(.generable)`; findable entities
-   The effect on the app's App Shortcuts, availability annotations, app skills

### Excluded

-   Which builds and devices run the preview, and how to verify it — see `siri-ai-preview-availability`
-   Declaring an `AppIntent`, `AppEntity` or `AppShortcut` — see `app-intent-declaration-and-parameters`, `app-entities-and-queries`, `app-shortcuts-and-siri-phrases`
-   The requirements of each app schema; card snippets; onscreen context; donations

## Rules

### Rule 1

Agents MUST make a custom action available to Siri AI by adding `@AppIntent(.tool)` to its intent, and MUST first check whether an app schema fits. Per Apple's documentation, "Siri can only perform actions you make explicitly available", and "The macro adds conformance to the `ToolIntent` protocol, which makes the intent available as a tool to Siri." Where a schema fits, Apple says to conform types "to system-defined schemas whenever possible".

### Rule 2

Agents MUST NOT add the tool trait to an intent whose schema already supports Siri: "Schemas in primary domains, such as `.messages.sendMessage`, are already handled by Siri, and using one here is an error." Agents MUST NOT add it to an intent with no action in `perform()`, usually a `WidgetConfigurationIntent`, which "can't be a tool intent because there's no action for Siri to perform." Apple also says that these "don't make good tools": "Intents that serve as a single step among others within a shortcut" and "Intents with side effects that a person needs to start explicitly, such as placing an order and paying for it".

### Rule 3

Agents MUST use `@AppIntent(.tool, schema:)` in place of `@AppIntent(schema:)` when the intent conforms to a schema that supports Shortcuts but not Siri, such as `.journal.createEntry`. Per Apple's documentation, "Only schemas available exclusively in Shortcuts are supported."

### Rule 4

Agents MUST give every tool intent a `title` and a `description`, and every `@Parameter` a `title` and a `description`. Per Apple's documentation, "To understand what your intent does and disambiguate from other intents, Siri relies on its `title` and `description`." Agents MUST "Write each description for someone who doesn't know your app", with the format of a string, the range of a number or its units.

### Rule 5

Agents MUST tell the developer that the first tool intent takes the app's App Shortcuts away from Siri, and MUST NOT delete the App Shortcuts. Per Apple's documentation, "Adding any tool intent to your app makes your App Shortcuts unavailable to Siri." Phrases that stop working in Siri after that are documented behavior, not a bug. Apple gives both parts of the fix: "make sure they bring the functionality to Siri that your App Shortcuts previously enabled", so each action that had a phrase needs its own tool intent; and "Don't remove the App Shortcuts from your app because people rely on them for these other system experiences", such as Spotlight and the Action button. Apple says that the system ignores the preview API in App Store and external TestFlight builds, so the phrases should keep working in Siri there. That is an inference: Apple does not say it about App Shortcuts. It is one more reason to keep them.

### Rule 6

Agents MUST pass a `description` as well as a `title` to each `@Property`, `@DeferredProperty` and `@ComputedProperty` that Siri should understand. Agents MUST also decide who may see each value, because "By default, app entities don't require authentication before Shortcuts or Siri present entity information." To ask for authentication, declare `static let authenticationPolicy: IntentAuthenticationPolicy` on the entity, or pass `authenticationPolicy:` to one property. A property policy "only applies to responses Siri provides", so it does not protect the value in Shortcuts. "If your app intent returns sensitive information as its intent result, set the policy on the intent-level to require authentication." To hide a value from Siri, pass `visibility: .internal`. "Siri, Shortcuts, and other system features don't surface or read internal entity properties." Agents MUST NOT combine it with `indexingKey` or `customIndexingKey`, "because the keys make the property discoverable from Spotlight."

### Rule 7

Agents MUST choose how Siri gets each entity parameter. For content that already exists in the app, use a regular `AppEntity` and make it findable: "To enable Siri to find your app entities, make them available to Spotlight", and without an index "the system can also retrieve them from an `EnumerableEntityQuery` object you provide." When Siri can fill every property from the request itself, such as search criteria, declare the type with `@AppEntity(.generable)` and `TransientAppEntity`. Each of its properties MUST be a plain value type, an `AppEnum`, another `GenerableEntity`, or an array of these; the build fails otherwise.

### Rule 8

Agents MUST add availability when the app supports systems earlier than 27.3. The macros exist on iOS, iPadOS, Mac Catalyst, macOS and visionOS 27.3, not on watchOS or tvOS. With an earlier deployment target, Xcode 27.3 rejects a bare `@AppIntent(.tool)`, although Apple's `AppIntent(_:)` page says that the macro then uses "the availability of `ToolIntent`":

-   New intent: put `@available(iOS 27.3, *)` on the type, above the macro (add `macOS 27.3` or `visionOS 27.3` for those platforms). The whole intent then exists only on 27.3 and later.
-   Existing intent that must keep working on earlier systems: do not mark the type. Declare the conformance that the macro adds in an extension: `@available(iOS 27.3, *) extension AddToCart: ToolIntent {}`. A test build with an iOS 17 target recorded `ToolIntent` in the app's App Intents metadata for both forms. This form is our compile result, not Apple's documentation, and was not tried with Siri.
-   Entity: `description:`, `authenticationPolicy:` and `visibility:` on `@Property` also need 27.3, and Swift does not allow `@available` on a stored property. Mark the whole entity type, or keep `@Property(title:)`.

### Rule 9

Agents SHOULD add an app skill only when a request needs several tool intents, and MUST NOT rely on it for order: "You can't use app skills to enforce deterministic behavior." Skills live in one `Skills.skillsbundle` per app target, as `Skills/<name>/SKILL.md` with no other files. `name` has 1-64 lowercase letters, digits and hyphens (none at the start or end, no `--`), matches its folder, and is unique across the app, its extensions and embedded frameworks; `description` is a single line of at most 1024 characters; the body is "limited to 10,000 characters". Siri supports no other frontmatter field.

## Compliant Example

```swift
import AppIntents

@available(iOS 27.3, *)
@AppIntent(.tool) // New intent: the macro form.
struct SearchFlights: AppIntent {
    static let title: LocalizedStringResource = "Search Flights"
    static let description = IntentDescription("Finds flights for an airport and a date.")
    @Parameter(title: "Search", description: "The departure airport and date to search") var search: FlightSearch
    func perform() async throws -> some IntentResult { .result() }
}

@available(iOS 27.3, *)
@AppEntity(.generable) // Siri fills this from the request; there is no query.
struct FlightSearch: TransientAppEntity {
    static let typeDisplayRepresentation: TypeDisplayRepresentation = "Flight Search"
    @Property(title: "Origin", description: "IATA code of the departure airport") var origin: String
    @Property(title: "Date", description: "The day to depart") var date: Date
    var displayRepresentation: DisplayRepresentation { "Flight Search" }
    init() {}
}
```

## Non-Compliant Example

```swift
@AppIntent(.tool, schema: .messages.sendMessage) // Build error: Siri already handles it (Rule 2).
struct SendMessage {}

@AppIntent(.tool) // A person must start a payment explicitly (Rule 2).
struct PlaceOrder: AppIntent {
    static let title: LocalizedStringResource = "Order" // No intent description (Rule 4).
    @Parameter(title: "Code") var code: String // No parameter description (Rule 4).
    func perform() async throws -> some IntentResult { .result() }
}
// AppShortcutsProvider deleted "because Siri ignores it now" (Rule 5).
```

## Dependencies

-   `knowledge.app-intents.app-intent-declaration-and-parameters` — a tool intent is an `AppIntent` first.
-   `knowledge.app-intents.siri-ai-preview-availability` — a tool intent does nothing for App Store customers during the preview.

## References

-   [Apple Developer — Bringing custom actions and content to Siri](https://developer.apple.com/documentation/appintents/bringing-custom-actions-and-content-to-siri)
-   [Apple Developer — ToolIntent](https://developer.apple.com/documentation/appintents/toolintent)
-   [Apple Developer — AppIntent(_:schema:)](https://developer.apple.com/documentation/appintents/appintent(_:schema:))
-   [Apple Developer — App schema domains](https://developer.apple.com/documentation/appintents/app-schema-domains)
-   [Apple Developer — GenerableEntity](https://developer.apple.com/documentation/appintents/generableentity)
-   [Apple Developer — IntentVisibility](https://developer.apple.com/documentation/appintents/intentvisibility)
-   [Apple Developer — Orchestrating complex actions with app skills](https://developer.apple.com/documentation/appintents/orchestrating-complex-actions-with-app-skills)
