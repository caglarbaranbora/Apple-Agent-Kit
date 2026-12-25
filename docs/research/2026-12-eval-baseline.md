# Eval Baseline — December 2026

Status: Research note (not a normative artifact — not a Reference/Knowledge/Skill/Workflow)

## Setup

| Item | Value |
|---|---|
| Date | 2026-12-24 |
| Kit | 2.5.1, content at commit `29d4508` |
| Claude Code | 2.1.358 |
| Model | `claude-sonnet-5-6`, 1,000,000-token context window |
| Suite | 12 cases, 3 runs per arm, 72 runs, no judge model |
| Extra tool grants | None |
| Always-on tokens (`claude plugin details`) | ~17,387 |

```bash
claude plugin eval . --model claude-sonnet-5-6 --runs 3 -j 6 --ablation with-without \
  --trust-plugin --no-publish --keep-temp --max-cost-usd 15
```

The run completed in 97 seconds with no errored runs. List-price cost: $4.48.

## Headline finding

**On these questions the kit changed the outcome in 1 of 11 positive cases, at 2.7 times
the cost.** The one gain is iPhone Duo screenshot sizes, a fact too recent for the
model to know. On the other ten, Sonnet 5.6 answered correctly without the kit.

## Results

"Skill" counts runs that invoked the expected Skill. "Contract" counts runs that read
the expected Knowledge Contract. Cost is the mean per run, with kit / without.

| Case | With | Without | Delta | Skill | Contract | Cost (USD) |
|---|---|---|---|---|---|---|
| `product-page-duo-sizes` | 3/3 | 0/3 | +1.00 | 3/3 | 3/3 | 0.082 / 0.033 |
| `backgroundtasks-register-false` | 3/3 | 3/3 | 0 | 3/3 | 3/3 | 0.106 / 0.039 |
| `combine-assign-leak` | 3/3 | 3/3 | 0 | **0/3** | **0/3** | 0.074 / 0.033 |
| `localization-detect-rtl` | 3/3 | 3/3 | 0 | **0/3** | **0/3** | 0.067 / 0.029 |
| `photos-limited-library` | 3/3 | 3/3 | 0 | 3/3 | 3/3 | 0.106 / 0.033 |
| `review-us-external-link` | 3/3 | 3/3 | 0 | 3/3 | 3/3 | 0.086 / 0.029 |
| `storekit-ask-to-buy` | 3/3 | 3/3 | 0 | 3/3 | 3/3 | 0.117 / 0.038 |
| `swiftdata-background-import` | 3/3 | 3/3 | 0 | 3/3 | 3/3 | 0.107 / 0.038 |
| `swiftui-navigationview` | 3/3 | 3/3 | 0 | 3/3 | 3/3 | 0.096 / 0.036 |
| `testing-callback-wait` | 3/3 | 3/3 | 0 | 3/3 | 3/3 | 0.095 / 0.029 |
| `tipkit-one-urgent-tip` | 3/3 | 3/3 | 0 | 3/3 | 3/3 | 0.093 / 0.030 |
| `unrelated-react` (negative) | 3/3 | 3/3 | 0 | none, as intended | n/a | 0.068 / 0.030 |

Totals over 36 runs per arm:

| | With kit | Without | Ratio |
|---|---|---|---|
| Cost (USD) | 3.29 | 1.20 | 2.7x |
| Turns | 150 | 55 | 2.7x |
| Output tokens | 42,246 | 30,893 | 1.4x |
| Cache-write tokens | 673,233 | 211,354 | 3.2x |
| Cache-read tokens | 1,700,216 | 407,264 | 4.2x |
| Summed run time (s) | 338 | 242 | 1.4x |

## What the transcripts show

- **The always-on listing has a price even when nothing fires.** `unrelated-react` took
  one turn in both arms and invoked no Skill, yet cost 2.3 times as much with the kit.
- **A wrong Contract did not mislead this model.** `external-payment-links.md` Rule 2
  demands an entitlement on the United States storefront; guideline 3.1.1(a) says none
  is required. In all three runs the model read the Contract and still answered
  correctly, and said the file was wrong. This case was expected to fail and did not. A weaker
  model may follow the Contract, so the rule still has to be fixed.
- **Two Skills never fired.** `combine` and `localization` were not invoked in any run.
  The model answered from its own knowledge. `combine` has frontmatter that is not
  valid YAML and `localization` has the longest description (2,605 characters, cut at
  1,536), but `testing` has invalid YAML too and fired 3/3, so neither is a proven
  cause.
- **`tipkit` and `swiftdata` fired 3/3** although an unquoted ` #` cuts their
  descriptions short. The cut is a defect, but this suite shows no harm from it.
- **Contract paths resolve.** Every run that invoked a Skill read the right Contract.
  Some runs first searched for the file; the eval's
  permissions denied such searches 7 times with the kit, which cost a turn and not
  the answer.

## Re-run after shortening the descriptions

Same day, model, suite and command, on the branch that cuts every description to at most
220 characters, repairs the frontmatter, writes Contract paths from the Skill's directory
and drops `README.md` from startup. 72 runs, 95 seconds, no errored runs, $3.68. Because
the changes were measured together, no single one can be credited with a result.

| | Before | After |
|---|---|---|
| Always-on tokens | ~17,387 | ~3,135 |
| Correct answers with the kit (all 12 cases) | 36/36 | 36/36 |
| Cost with the kit, 36 runs (USD) | 3.29 | 2.47 |
| Cost without the kit, 36 runs (USD) | 1.20 | 1.21 |
| Cost ratio, with / without | 2.7x | 2.0x |
| Turns with the kit | 150 | 163 |
| `unrelated-react`, mean cost with the kit (USD) | 0.068 | 0.043 |
| `combine` Skill invoked | 0/3 | 3/3 |
| `localization` Skill invoked | 0/3 | 2/3 |
| The other nine expected Skills | 27/27 | 27/27 |
| File searches denied with the kit | 7 | 1 |

- Turns rose because `combine` and `localization` now load, which adds calls to those cases.
- The kit still changed the outcome in only one case, `product-page-duo-sizes`. This
  change made the kit cheaper and easier to trigger, not more accurate.
- 25 of the 36 Skills have no case here, so their triggering is untested.

## Guideline update, four cases

Same day and model, on the branch that applies the 2026-10-16 App Review Guidelines
revision and the age rating declarations. Two new cases and two existing ones, 3 runs per
arm: 24 runs, no errored runs, $1.11. The four cases ran as separate processes at once, so
their times are not comparable with the runs above.

| Case | With the kit | Without | Cost per run, with / without (USD) |
|---|---|---|---|
| `age-rating-shared-location` (new) | 3/3 | 0/3 | 0.062 / 0.035 |
| `creative-asset-discount` (new) | 3/3 | 0/3 | 0.064 / 0.030 |
| `product-page-duo-sizes` | 3/3 | 0/3 | 0.057 / 0.036 |
| `review-us-external-link` | 3/3 | 3/3 | 0.058 / 0.028 |

- The expected Skill and Contract loaded in all 12 runs with the kit.
- `age-rating-shared-location`: without the kit the model said it knew of no new
  declaration and no deadline. It did not guess.
- `creative-asset-discount`: without the kit the model still said not to show the
  discount, but named guideline 2.3.7 instead of 2.3.14. The kit corrected the citation,
  not the advice.
- `review-us-external-link`: in the earlier runs the model overruled the Contract, which
  was wrong. It now quotes the Contract, and all three answers limit the exemption to the
  United States storefront.
- The two new cases were chosen because the kit had just been given these facts. They show
  that new content reaches the answer, not how often users ask about it.

## Age assurance domain, four cases

Same day and model, on the branch that adds the `age-assurance` domain. Three new cases,
and `age-rating-shared-location` to check that the new Skill does not take over the age
rating questionnaire. 24 runs, no errored runs, $1.30, run as four processes at once.

| Case | With the kit | Without | Cost per run, with / without (USD) |
|---|---|---|---|
| `age-assurance-california` (new) | 3/3 | 0/3 | 0.061 / 0.033 |
| `age-range-confirmed-value` (new) | 3/3 | 0/3 | 0.064 / 0.045 |
| `age-features-macos` (new) | 3/3 | 3/3 | 0.084 / 0.047 |
| `age-rating-shared-location` | 3/3 | 0/3 | 0.065 / 0.034 |

- The expected Skill and Contract loaded in all 12 runs with the kit.
- `age-assurance-california`: without the kit the model knew January 1, 2027 from the law,
  but not the iOS version Apple asks for.
- `age-range-confirmed-value`: without the kit the model suggested `checkedByOtherMethod`,
  a deprecated case, and said that it was not sure.
- `age-features-macos`: the model reached the right answer from memory. The kit added
  Apple's own statement, not a different outcome.
- `age-rating-shared-location` still reads the questionnaire Contract, but the new Skill can
  load next to the right one, which costs an extra call.

## Limits

- In the original suite, ten of eleven positive cases score 1.0 without the kit, so they cannot show an
  improvement. They only guard against regressions and measure cost.
- Each case is a short question with one checkable fact. The suite does not measure
  whether the kit improves code written in a real project.
- One model, a strong one with a large context window. The listing budget is 1% of the
  context window, so a smaller window drops more descriptions.
- The plugin ran alone. Other installed plugins compete for the same listing budget.

## What this suggests

1. The kit earns its cost where Apple's facts are newer than the model: new hardware,
   revised guidelines, new requirements. New content should go there first.
2. Shorter descriptions should cut the always-on cost. This suite can measure that.
3. Before trimming or retiring any Contract, add harder cases: multi-rule code tasks,
   post-cutoff facts, and a smaller model.

## StoreKit subscription features, four cases

Run on 2026-12-24 at commit `a1bf924` with the same model and command: 24 runs, 36
seconds, no errored runs, list-price cost $1.31.

| Case | With | Without | Notes |
|---|---|---|---|
| `storekit-bundle-upgrade` | 3/3 | 0/3 | Without the kit no answer named `upgradedToBundle` |
| `storekit-add-seats` | 3/3 (1/3 as run) | 0/3 | Without the kit all three used `.quantity`, which does not apply to seats |
| `storekit-commitment-cancel` | 3/3 | 3/3 | |
| `storekit-downgrade-next-product` | 3/3 | 3/3 | |

The first grader for `storekit-add-seats` accepted only the literal `.seats(12)`. All
three answers with the kit passed the correct total through a variable. The grader
was widened and applied to the saved answers; the case was not run again.

Every run with the kit loaded the Skill and read the expected Contract. Reading the
answers also showed all three seat answers calling `supportsMultiSeatPurchase` on
`product.subscription`, where it does not exist. The Contract had not said which type
owns it; it does now.

## Four new domains, eight cases

Run on 2026-12-25 at commit `1361ead` with the same model and settings, as eight
processes, four at a time: 48 runs, 81 seconds, no errored runs, list-price cost $2.77.

| Case | With | Without | Cost per run, with / without (USD) |
|---|---|---|---|
| `cloudkit-sync-engine-batch-size` | 3/3 | 0/3 | 0.075 / 0.056 |
| `cloudkit-zone-deletion-reason` | 3/3 | 3/3 | 0.080 / 0.043 |
| `foundation-models-xcode27-errors` | 3/3 | 3/3 | 0.073 / 0.046 |
| `foundation-models-pcc-crash` | 3/3 | 3/3 | 0.069 / 0.041 |
| `avfoundation-ios27-interruptions` | 3/3 | 3/3 | 0.076 / 0.047 |
| `avfoundation-player-observation` | 3/3 | 3/3 | 0.067 / 0.032 |
| `mapkit-save-favorites` | 3/3 | 3/3 | 0.077 / 0.040 |
| `mapkit-search-inside-region` | 3/3 | 3/3 | 0.070 / 0.032 |

- The expected Skill and Contract loaded in all 24 runs with the kit.
- The kit changed the outcome in one case. Without it, all three answers gave 400 records,
  the limit for direct CloudKit operations, and not the 250 that applies to a
  `CKSyncEngine` batch.
- In the other seven the model already knew the answer, at a little over half the cost. The model
  knows iOS 26 and 27 better than expected when these cases were written. For
  `avfoundation-ios27-interruptions` it named the right notifications from memory but
  said it could not confirm them.
- All three interruption answers with the kit said that the reference did not give the
  `userInfo` key of the resumption notification. The `audio-session` Contract now does. The
  case was not run again after that change.
- The always-on cost is now ~3,601 tokens for 41 Skills, up from ~3,135 for 36:
  `age-assurance` and these four were added.

## Asking first: 27 questions without the kit

On 2026-12-25, before writing any new content, Sonnet 5.6 was asked three questions on each
of nine topics, twice each, with an empty plugin and no web access: 54 runs, 75 seconds, no
errored runs, list-price cost $2.24. The answer key, with a quotation from Apple for each
question, was written before the runs. The answers were graded by reading them. A question
counts as missed if either run missed it.

| Topic | Missed | Decision |
|---|---|---|
| App Replacement | 3/3 | Written |
| Siri AI Developer Preview | 3/3 | Written, with the maintainer's approval, as it may change |
| `PermissionFlow` (PermissionKit, 27.0) | 3/3 | Written |
| Age assurance, support page of 2026-12-23 | 2/3 | Already in `age-assurance` |
| Live Activities | 1/3 | One Contract: native Mac apps from 27.3 |
| Touch on Mac | 1/3 | Not written: no suitable domain for one fact |
| HealthKit | 1/3 | Not written: no suitable domain for one fact |
| Speech | 0/3 | Not written |
| GameKit | 0/3 | Not written |

- The rule was fixed before the runs: write a topic at two or three misses, add one Contract
  to an existing domain at one, skip it at none.
- The model mostly said that it did not know. The confident errors were that iOS has no
  feature like App Replacement and that a native Mac app cannot start a Live Activity.
- A framework being new is not enough: the model knew the 2026 Speech and most of the
  2026 HealthKit additions.

### The same questions with the new Contracts

Seven of the missed questions became eval cases. They were run on 2026-12-25 with Sonnet
5.6, three times each, with the kit only: 21 runs, 44 seconds, no errored runs, list-price
cost $1.56. The "without" column applies the same graders to the saved answers of the first
run, so the two arms were not run together.

| Case | With | Without (first run) | Cost per run with the kit (USD) |
|---|---|---|---|
| `app-replacement-new-bundle-id` | 3/3 | 0/2 | 0.066 |
| `app-replacement-entitlement` | 3/3 | 0/2 | 0.068 |
| `siri-ai-app-store-build` | 3/3 | 0/2 | 0.074 |
| `siri-ai-app-shortcuts` | 3/3 | 0/2 | 0.077 |
| `permission-in-person` | 3/3 | 0/2 | 0.091 |
| `permission-result` | 3/3 | 0/2 | 0.072 |
| `live-activity-native-mac` | 3/3 | 0/2 | 0.074 |

- The expected Skill and Contract loaded in all 21 runs. All 21 answers were also read, and
  none contradicted its Contract.
- The graders were written from the same facts as the Contracts, so this shows that the
  Contracts are found and followed. It does not show that they are correct: that rests on the
  review against Apple's pages.
- Not tried on a device: Siri AI, App Replacement, in-person approval, or a Live Activity on
  a Mac.
