# Skill Specification

Status: Approved
Version: 1.1.0

## Purpose

Defines the normative specification for every Skill in Apple Agent Kit.

A Skill routes a task to the minimum set of Knowledge Contracts it needs. It holds no
domain knowledge and no orchestration.

For a Skill's lifecycle — when one is created, how it grows, when it splits, how it is
retired — see skill-management.md [[skill-management]].

## Goals

- Deterministic routing
- Zero domain knowledge
- Minimal token consumption

## Location

    skills/<domain>[-<facet>]/SKILL.md

Always flat. Never nested. Claude Code derives a Skill's invocable name from its
directory name, so `skills/<domain>/<facet>/SKILL.md` would not be discoverable as
`/<domain>-<facet>`. No nested Skill exists in this repository.

Metadata is real YAML frontmatter — `---` at byte offset 0, before any other content —
not a fenced code block under a heading. This is what the Claude Code skill loader
parses for `name` and `description`.

Codex CLI loads these same `SKILL.md` files directly — `.codex-plugin/plugin.json`'s
`skills` field points at this repo's `skills/` directory as a whole, not per domain.
No per-Skill Codex file exists or is needed; see `.codex/INSTALL.md` for how a Codex
user installs this repo.

## Identity

The id is `skill.<domain>.<facet>`.

The facet is derivable from the directory name by stripping the domain prefix, and the
two MUST agree: `skills/swiftui-interaction/` carries `skill.swiftui.interaction`.

`foundations` is the default facet for a domain's primary Skill. It is not mandatory —
a more descriptive facet is valid where it reads better, as in `skill.style-guide.writing`
and `skill.app-store-review-guidelines.submission`. Ids are immutable
(../../schemas/metadata.schema.md [[metadata.schema]]), so an existing facet is never
renamed for consistency alone.

## Required Metadata

Common base: `id`, `artifact_type`, `title`, `version`, `status`, `last_updated`

Skill extension: `domain`, `name`, `description`, `routes`, `related`

`artifact_type` is `skill`.

### Description

Every description is loaded into every session, whether or not the Skill runs, and
it is what the agent matches a task against.

- It MUST NOT exceed 220 characters. Claude Code gives all descriptions together 1%
  of the context window and drops the ones past that.
- It MUST start with the subject, then `Use when` with the tasks and the few API names
  that tell this Skill from its neighbours. Full API lists belong in `## Routing` and
  `skills/index.md`.
- It MUST be quoted if it contains ` #` or `: `. YAML reads the first as a comment and
  rejects the second in a plain value.

## Required Sections

1. Purpose
2. Routing
3. Stop Conditions

An optional `Review Output Format` section (severity table plus verdict) may be added
by any Skill whose task includes auditing existing text or code against the domain's
rules, rather than only routing implementation guidance.

## Scope Statements

`## Stop Conditions` tells an agent what this Skill will not answer. That is three
different facts wearing one phrase, and collapsing them is how a Skill comes to say
"not yet built" about a domain with six Knowledge Contracts in it.

Every statement of what a Skill does not cover MUST be exactly one of:

| Kind | Marker | Means |
|---|---|---|
| Hand-off | ``owned by `<domain>` `` | Another domain owns it, and that domain exists |
| Deferred | `Deferred` | This domain will own it; it is not built yet |
| Excluded | `Excluded` | No domain will own it; this is a decision, not a backlog |

Rules:

- A hand-off MUST name a domain that exists. Enforced by `prose-domain-resolves`.
- A Skill MUST NOT describe an existing domain as `future`, `unbuilt`, or `not yet
  built`. Suppressing a domain that exists is worse than pointing at one that does
  not: the agent falls back to general knowledge while the answer sits on disk.
- A `Deferred` topic MUST appear as a gap against that domain in
  ../architecture/domain-map.md [[domain-map]].
- An `Excluded` topic MUST NOT appear there as a gap. A permanent decision recorded as
  an unbuilt gap is how the map came to list `uikit`'s Storyboard/XIB support as
  outstanding work three months after it was ruled out.

The marker's presence is checked mechanically. Whether the marker is the *right* one
is a Level 4 judgment, like every other question about whether prose means what it
says — see ../validation-model.md [[validation-model]].

## Rules

- A Skill MUST NOT contain implementation guidance.
- A Skill MUST NOT duplicate Knowledge Contracts.
- A Skill routes Knowledge Contracts only. A Skill never routes to another Skill —
  composing Skills is a Workflow's job, see workflow-spec.md [[workflow-spec]].
- A Skill's `related` MAY name another Skill; its `depends_on` may not.
- A Skill should load the minimum required artifacts.
- Every id in `routes` MUST exist and MUST also appear in `## Routing`. A routed
  Contract with no routing line is unreachable.

## Splitting

A domain gets one Skill by default. It gets more on **topical coherence**: when its
Knowledge divides into task families that a single `## Routing` section cannot
discriminate cleanly.

Size is not the trigger. The 80-line cap below is a hard ceiling that has never bound —
the largest Skill in this repository is 56 lines. Procedure: skill-management.md.

## Size Limit

A Skill MUST NOT exceed 80 lines. If routing logic does not fit, split by topic —
never raise this limit.

## Routing Rules

- Routing must be explicit.
- Contract paths are written from the Skill's own directory, as
  `../../knowledge/<domain>/`. The agent's working directory is the user's project.
- Routing order must be deterministic.
- All routed artifacts must exist.
- Missing artifacts must stop execution and be reported.

## Validation Checklist

- Metadata complete and valid against the schema
- Directory layout flat; facet agrees with id
- No implementation knowledge
- Every routed id exists and appears in `## Routing`
- No routing to another Skill
- Minimum artifact set
