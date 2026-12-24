![Apple Agent Kit](docs/assets/readme-banner.svg)

**Apple Agent Kit turns Apple's official documentation into Skills your coding agent actually routes to — so it stops guessing platform conventions and stops re-reading entire doc sets on every task.**

[![npm version](https://img.shields.io/npm/v/apple-agent-kit)](https://www.npmjs.com/package/apple-agent-kit)
[![License](https://img.shields.io/badge/license-PolyForm%20Strict-blue)](LICENSE)
[![Changelog](https://img.shields.io/badge/changelog-CHANGELOG.md-blue)](CHANGELOG.md)

Status: Stable
Version: 2.7.0

## See it route

```
You: Add a tab bar to my SwiftUI app for the main navigation.

Claude → loads skill.human-interface-guidelines.components
       → routes to knowledge/human-interface-guidelines/tab-bars.md
       → Rule 1: use a tab bar for top-level navigation, not in-view actions
       → Rule 5: SF Symbols icons + one-word labels
       → Rule 7: reserve badges for genuinely critical state, not routine updates

"I'll use a TabView with SF Symbols and short labels — here's the layout..."
```

No repo-wide search, no re-reading the whole HIG. One Skill, one Knowledge Contract,
traceable back to the Apple page that justifies each rule.

## What it doesn't do (yet)

Tier 1 (needed by nearly every app) and Tier 2 (common but not universal) are fully
built — 30 domains, from SwiftUI and UIKit to StoreKit, WidgetKit, and App Intents.
Tier 3 — vertical/niche frameworks like ARKit, HealthKit, GameKit, MapKit, HomeKit —
is mostly unbuilt; only Photos and Core Location have shipped so far. If your task
needs one of those, this kit won't have a Skill for it yet. Full build order:
[docs/architecture/domain-map.md](docs/architecture/domain-map.md).

## Installation

```bash
npx apple-agent-kit
```

Adds this repo as a Claude Code plugin marketplace and installs the `apple-agent-kit`
plugin — Skills, Knowledge Contracts, and routing become available inside Claude Code
sessions. Requires the `claude` CLI.

Or install from inside Claude Code (2.1.275 or later) in one step:

```
/plugin install apple-agent-kit --marketplace caglarbaranbora/Apple-Agent-Kit
```

Claude Code does not update plugins from third-party marketplaces on its own. Turn on
auto-update for `apple-agent-kit-marketplace` under `/plugin` → **Marketplaces**, or run
both commands; the second one alone does not see a new release:

```bash
claude plugin marketplace update apple-agent-kit-marketplace
claude plugin update apple-agent-kit@apple-agent-kit-marketplace
```

### Other AI tools

Every tool reads the same `skills/` directory; there is no separate edition per model.

| Tool | Install | Update |
|---|---|---|
| Codex CLI | See [.codex/INSTALL.md](.codex/INSTALL.md) | `codex plugin marketplace upgrade apple-agent-kit-marketplace` |
| Antigravity CLI | `agy plugin install https://github.com/caglarbaranbora/Apple-Agent-Kit` | Run the install command again |
| Gemini CLI | `gemini extensions install https://github.com/caglarbaranbora/Apple-Agent-Kit` | `gemini extensions update apple-agent-kit`, or add `--auto-update` when installing |
| Copilot CLI | `copilot plugin marketplace add caglarbaranbora/Apple-Agent-Kit`, then `copilot plugin install apple-agent-kit@apple-agent-kit-marketplace` | `copilot plugin marketplace update apple-agent-kit-marketplace`, then `copilot plugin update apple-agent-kit` |
| OpenCode, Cursor | `git clone https://github.com/caglarbaranbora/Apple-Agent-Kit ~/.agents/skills/apple-agent-kit` | `git -C ~/.agents/skills/apple-agent-kit pull` |

- **Gemini CLI** installs from the latest GitHub release, so it needs version 2.7.0
  or later. It asks for consent again when an update changes a Skill.
- **OpenCode and Cursor** need a real clone in that folder, not a symlink: Cursor CLI does not
  search the subdirectories of a linked folder. Codex, Gemini CLI and Copilot CLI read
  `~/.agents/skills/` too, so do not also install the plugin there, or Skills load twice.
- **What was tested:** on macOS, 2026-12-24, that each tool installs all 37 Skill files and
  that every Knowledge Contract directory they point to is there. Antigravity, Gemini CLI and
  Copilot CLI were tested with 2.7.0 from GitHub, Codex CLI and OpenCode from a local copy.
  Cursor was not run, because it needs an account; its steps follow its documentation and CLI
  code. Answers from
  the models behind Antigravity, Gemini CLI, Copilot CLI, OpenCode and Cursor were not
  evaluated.
- **Do not use `npx skills add`** or copy single folders out of `skills/`. A Skill reads its
  rules from `knowledge/` next to it, so a copy without that directory loads but has no rules.

## Why this exists, and how it works

AI coding agents working on Apple platform apps tend to either hallucinate platform
conventions or burn tokens re-reading entire doc sets on every task. Apple Agent Kit
pre-digests official Apple documentation into small, atomic, traceable Knowledge
Contracts, and routes an agent to exactly the ones a task needs via deterministic
Skills — never semantic search over the whole repo.

```
Apple Documentation → References → Knowledge Contracts → Skills → Workflows
```

A **Workflow** composes several Skills for a task no single domain owns. Routing
tries Workflows first — if a task spans more than one Skill a Workflow names, that
Workflow loads and sequences them; otherwise exactly one Skill loads.

- **`authentication`** — sign-in end to end: wording, form accessibility, Sign in with Apple, biometric re-auth, Keychain storage. → [WORKFLOW.md](workflows/authentication/WORKFLOW.md)
- **`app-store-submission`** — review-guideline compliance and privacy declaration, gated ahead of signing, archive, and export. → [WORKFLOW.md](workflows/app-store-submission/WORKFLOW.md)
- **`add-widget`** — widget surface, its intents, and the background refresh that keeps its timeline current. → [WORKFLOW.md](workflows/add-widget/WORKFLOW.md)

## Skills

Invoke a Skill with the concrete thing you're doing ("check this screen's layout
against HIG"), not a broad topic request ("tell me about HIG"). A sample across
framework areas:

- **`human-interface-guidelines`** — visual design: layout, color, typography, dark mode, motion. → [SKILL.md](skills/human-interface-guidelines/SKILL.md)
- **`swiftui`** — view composition, navigation, layout, state management. → [SKILL.md](skills/swiftui/SKILL.md)
- **`uikit`** — screen scaffolding: view controllers, Auto Layout, navigation. → [SKILL.md](skills/uikit/SKILL.md)
- **`accessibility`** — labels, traits, Dynamic Type, VoiceOver, audits. → [SKILL.md](skills/accessibility/SKILL.md)
- **`app-store-review-guidelines`** — submission compliance: metadata, IAP, privacy, ratings. → [SKILL.md](skills/app-store-review-guidelines/SKILL.md)
- **`app-store-product-page`** — screenshots, app previews, header and search creative assets. → [SKILL.md](skills/app-store-product-page/SKILL.md)
- **`age-assurance`** — age range requests, parental consent, significant updates, consent withdrawal. → [SKILL.md](skills/age-assurance/SKILL.md)
- **`storekit`** — StoreKit 2: purchase, entitlements, subscriptions. → [SKILL.md](skills/storekit/SKILL.md)
- **`widgetkit`** — declaration, timelines, interactivity, refresh. → [SKILL.md](skills/widgetkit/SKILL.md)
- **`app-intents`** — intent authoring, entities, App Shortcuts, Siri. → [SKILL.md](skills/app-intents/SKILL.md)

36 Skills total, covering everything from networking and testing to StoreKit and
Core Location. Full catalogue and routing tables: [skills/index.md](skills/index.md).

## What's New

- 2026-12-24 — **More AI tools.** The kit now also installs into Antigravity, Gemini CLI and Copilot CLI. See [Other AI tools](#other-ai-tools).
- 2026-12-24 — **Age assurance landed.** A new `age-assurance` Skill covers the Declared Age Range API, parental consent for significant app updates and consent withdrawal, in time for California's January 1, 2027 change.
- 2026-12-24 — **App Review Guidelines revision of 2026-10-16 applied (Section 5 excepted).** External payment links corrected, creative asset rules (2.3.14), hidden features (2.5.19) and AI content moderation (1.2). Also new: the age rating declarations due January 12, 2027.

Only the 3 most recent entries live here — see [CHANGELOG.md](CHANGELOG.md) for the full release history.

## Contributing

Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md) for how to open a PR and what a good Knowledge Contract or Skill submission looks like. Repo dev conventions (validation scripts, naming, layer order) are in [CLAUDE.md](CLAUDE.md).

## License

Source-available under the [PolyForm Strict License 1.0.0](LICENSE). You may download and use this software; you may not copy, redistribute, republish, or resell it. See [LICENSE](LICENSE) for the full terms.
