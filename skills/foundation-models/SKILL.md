---
name: foundation-models
description: Foundation Models rules. Use when calling Apple's on-device or Private Cloud Compute LLM with LanguageModelSession, SystemLanguageModel, @Generable or a Tool, or handling its availability, context window or errors.
id: skill.foundation-models.foundations
title: Foundation Models — Foundations
version: 1.0.0
status: Approved
artifact_type: skill
domain: Foundation Models
routes: [knowledge.foundation-models.model-availability-and-selection, knowledge.foundation-models.sessions-and-context-window, knowledge.foundation-models.guided-generation, knowledge.foundation-models.tool-calling, knowledge.foundation-models.errors-and-guardrails]
related: [skill.app-intents.foundations, skill.app-store-review-guidelines.submission]
last_updated: 2026-12-24
---

# Foundation Models — Foundations Skill

## Purpose

Route Foundation Models tasks to the minimum required Foundation Models
Knowledge Contracts. v1 scope is model availability and choice, sessions and
the context window, guided generation, tool calling, and errors and guardrails.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/foundation-models/`, from this file's directory.

-   Checking availability, unavailable reasons, language support, fallback UI, choosing on-device, Private Cloud Compute or another LanguageModel, the PCC entitlement and quota -> model-availability-and-selection.md
-   Creating or reusing a session, instructions versus prompts, isResponding, prewarm, contextSize, tokenCount, a full context window -> sessions-and-context-window.md
-   Generating Swift types with @Generable and @Guide, streaming partial results, runtime schemas -> guided-generation.md
-   Writing a Tool, forcing or preventing a tool call with toolCallingMode, a tool that throws -> tool-calling.md
-   Catching LanguageModelError or GenerationError, guardrail violations, refusals, acceptable use, prompts that behave differently after an OS update -> errors-and-guardrails.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge Contract in
knowledge/foundation-models/ — do not guess or fall back to general knowledge.

-   Dynamic profiles and dynamic instructions, beyond ending a required tool call — Deferred
-   Image input (multimodal prompting) — Deferred
-   Prompt caching, the Foundation Models instrument and the Evaluations framework — Deferred
-   Writing a LanguageModel provider or exporting a Core AI model — Deferred
-   Private Cloud Compute reasoning levels, the contentTagging use case, sampling and temperature options — Deferred
-   Custom adapters for the on-device model (obsoleted in 27.0) — Excluded
-   App Intents and exposing app actions to Siri — owned by `app-intents`
-   App Review rules for apps that generate content with AI — owned by `app-store-review-guidelines`
