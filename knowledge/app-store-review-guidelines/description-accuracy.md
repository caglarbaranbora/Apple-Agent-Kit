# Description Accuracy

Status: Approved Version: 1.1.0

## Metadata

``` yaml
id: knowledge.app-store-review-guidelines.description-accuracy
artifact_type: knowledge
title: Description Accuracy
version: 1.1.0
status: Approved
owner: Apple Agent Kit
summary: Defines requirements for accurate, non-misleading App Store descriptions, review notes, and keywords per guidelines 2.3.1(a) and 2.3.7, and prohibits hidden, dormant, or undocumented features, including hiding them in the app binary, per guideline 2.5.19.
domain: App Store Review Guidelines
tags:
  - app-store-review-guidelines
  - description
  - metadata
  - keywords
references:
  - https://developer.apple.com/app-store/review/guidelines/#2.3
  - https://developer.apple.com/app-store/review/guidelines/#2.5.19
depends_on: []
related:
  - knowledge.app-store-review-guidelines.screenshots-accuracy
last_updated: 2026-12-24
```

## Intent

This contract defines the bar for telling users and App Review what an app
does: no hidden features (guideline 2.5.19), specific review notes and no
misleading marketing (2.3.1(a)), and no keyword-stuffing (2.3.7).

## Scope

### Included

-   Prohibition on hidden, dormant, or undocumented features, including
    hiding them in the app binary
-   Review-notes specificity requirement for new features
-   Prohibition on misleading marketing claims
-   App name/keyword accuracy and length limits

### Excluded

-   Screenshot/preview content accuracy — see `screenshots-accuracy`
-   Code obfuscation that hides no undocumented feature — not addressed by
    2.5.19

## Rules

### Rule 1

Agents MUST NOT ship hidden, dormant, or undocumented features. Guideline
2.5.19: "Don’t include any hidden, dormant, or undocumented features in your
app; your app’s functionality should be clear to end users and App Review."

### Rule 2

Agents MUST NOT hide an undocumented feature in the binary. "Attempting to
hide undocumented features in your app binary, such as through code
obfuscation or other methods, is grounds for removal of your app from the App
Store and termination of your developer account." The violation is hiding
an undocumented feature, not obfuscation as such.

### Rule 3

Agents MUST describe new features and changes specifically in App Store Connect and keep
it reachable for the reviewer. "All new features, functionality, and product
changes must be described with specificity in the Notes for Review section of
App Store Connect (generic descriptions will be rejected) and accessible for
review."

### Rule 4

Agents MUST NOT market the app in a misleading way, inside or outside the App
Store, "such as by promoting content or services that it does not actually
offer" or "promoting a false price".

### Rule 5

Agents MUST choose a unique app name of 30 characters or fewer and accurate
keywords. Apple: "don’t try to pack any of your metadata with trademarked
terms, popular app names, pricing information, or other irrelevant phrases
just to game the system."

## Compliant Example

-   ✓ App description matches shipped functionality exactly; review notes explain a newly added feature in specific, testable terms. (Rules 1, 3, 4)

## Non-Compliant Example

-   ✗ A remote flag unlocks a feature after approval, and its code is obfuscated so review does not find it. (Rules 1, 2)
-   ✗ App description advertises "AI-powered virus scanning" that the app doesn't perform. (Rule 4)
-   ✗ Keyword field is stuffed with competitor brand names. (Rule 5)

## Dependencies

None.

## References

-   [Apple App Review Guidelines — 2.3 Accurate Metadata](https://developer.apple.com/app-store/review/guidelines/#2.3)
-   [Apple App Review Guidelines — 2.5.19](https://developer.apple.com/app-store/review/guidelines/#2.5.19)
