# AI Session Handoff — AFK Journey Tracker

> **READ THIS FILE FIRST after every context loss, Retry, new chat, or resumed work.**
>
> This is the operational restart document. It is not a replacement for source data, technical specifications, or detailed work logs. It tells the next assistant what the project is actually about, which records are authoritative, what must not be repeated, and how to resume without restarting completed work.

**Repository:** `ShifterAFK/smackdown-tracker`  
**Working branch:** `development`  
**Production branch:** `main` — do not modify unless the user explicitly authorizes it  
**Last repository audit recorded here:** 2026-11-25 (historical audit snapshot; later state reconciled in ACTION 0008)  
**Last confirmed development HEAD before ACTION 0024:** `d12fd655a1ecf39fb8522e9ef9640689a25b0bc1`  
**Current task family:** empirical evaluation of 3v3 Showdown match outcomes, separating hero baselines, teammate effects, ability-derived relations and opponent/context effects  
**Current analysis artifacts:** the approved ability-analysis pilot and second batch cover 10 heroes; these remain supporting evidence only. The approximately 50 unrecorded matches are reserved as an independent test set and must remain unused until model freeze.  
**Current stage:** M0–M3 evaluation, robustness/sensitivity, diagnostics, calibration, practical decision-value analysis, M4–M6 feasibility, complete-order exclusion, player-identifiability/context audit, M3 vs M3+Phantimal comparison, sparse-category/map-time sensitivity, descriptive fold/map stability, and map/time identifiability audit are complete on the 1,421-match complete-order sample (910 OOF predictions across three expanding chronological folds). Validation map support is nearly separated by time: fold 1 is Fierce Duel only, fold 2 has both maps on Nov 22–23, and fold 3 is Tactical Grounds only. The only same-day overlap is Nov 22 (144 Fierce Duel, 37 Tactical Grounds); category/side cells on Tactical Grounds are sparse. A defensible independent map-adjusted Phantimal effect cannot be identified from the current split. M3+Phantimal remains experimental and statistically inconclusive; M3 remains weak/provisional. No model freeze, recalibration or production implementation is approved. The approximately 50 unrecorded matches remain reserved and untouched.  
**Current draft rules confirmed by the user:** Blue picks 1 hero, Red picks 2, Blue picks 2, Red picks 1; the random 20-hero pool is not an available/savable model input and must not be assumed  
**Current model direction:** compare a Blue-side baseline, context, class composition and regularized hero effects first (M0–M3); test ability functions, directed teammate interactions and directed opponent interactions only when coverage supports them (M4–M6). Use chronological walk-forward validation and ablation; distinguish association from causation.  
**Current implementation status:** fixed-penalty offline model fitting has been performed for evaluation only. No production model, scoring weights, prediction, UI, application code, schema, RPC, migration or Supabase write is approved or implemented.

---

## 1. First rule: recover context before doing work

When a session starts, context is missing, or the user presses Retry:

1. Fetch the **current** `docs/AI_SESSION_HANDOFF.md` directly from GitHub on branch `development`; do not rely on a prior-chat copy, attachment, or memory summary.
2. Check the current `development` branch HEAD SHA and record it for the session.
3. Read this Handoff from top to bottom, including the latest ACTION entries and restart point.
4. Read only the current source-of-truth documents and data files needed for the active task, as directed by this Handoff.
5. Identify the last **confirmed completed** action and the first **not completed** action.
6. Verify whether an action marked STARTED/INTERRUPTED actually changed anything before retrying it.
7. Continue from that exact point. Do not restart a phase, batch, extraction, audit, or analysis that is already complete.
8. If GitHub cannot be read, report a BLOCKER with the last confirmed HEAD; do not assume any local or previous-chat copy is current.

**Retry is not permission to replay the whole workflow.** It means recover the state, verify the last operation, and resume only the unfinished part.

If the current repository contradicts this file, the repository's current contents and commit history take precedence. Update this file with the discrepancy before proceeding.

## 2. What we are trying to build

The target is a **new and independent indicator/analysis of team composition based on the actual functions and effects of heroes' abilities**.

The intent is to move beyond treating official class labels or raw hero win-rate correlations as an explanation of what a team can do.

The analysis should be grounded in evidence about ability behavior, for example:

- damage profile: burst, sustained, area, single-target, execute/finisher;
- control and disruption: interruption, disable, silence, crowd control, displacement, ultimate denial;
- support: ally buffs, attack/speed amplification, energy/ultimate support, healing, shielding;
- durability and protection: damage reduction, self-sustain, peel, resurrection/survival effects;
- specialist mechanics: summons, marks/focus targets, anti-heal, anti-shield, anti-summon, conditional/counter effects;
- triggers, targets, conditions, duration, range, cooldowns and restrictions where the source provides them;
- interactions between abilities and whether team members can exploit another hero's effects.

These are examples of candidate descriptive dimensions from the project plan, **not a final approved taxonomy, score, or weighting system**.

A hero can perform multiple functions. Do not force every hero into one exclusive role. Official class is metadata, not a substitute for kit analysis.

Keep three kinds of output distinct:

1. **Descriptive:** what abilities and functions are present in a team.
2. **Predictive:** whether derived team features improve out-of-sample prediction against honest baselines.
3. **Explanatory:** which interactions may help explain observed results, with confounders and uncertainty stated.

A correlation is not automatically a synergy, counter, cause, or guaranteed advantage.

### Important ambiguity to preserve

The current plan describes analysis derived from ability descriptions and effects. It does **not** establish that the tracker has frame-by-frame combat logs or telemetry of actions actually executed during matches. Do not claim that such telemetry exists. Inspect the available data before deciding whether the indicator can use actual in-match action events or must initially infer functional capabilities from documented abilities.

## 3. Keep these workstreams separate

### A. Hero Knowledge Base — supporting data work

This is the long historical effort to collect, normalize, reconcile and validate hero ability knowledge.

It is a supporting data foundation. It is **not itself the new indicator**, and completing data normalization does not mean the composition model exists.

### B. New Hero/Composition Analysis — actual target

The current planning document is:

- `docs/HERO_KNOWLEDGE_AND_COMPOSITION_ANALYSIS_PLAN.md`

Its recorded status is:

- **Proposed — planning only; implementation not started.**
- It proposes a knowledge layer followed by read-only composition feature extraction, exploratory analysis, chronological predictive evaluation, and only later a separate experimental UI.
- Its next action says Phase 0: inspect the hero catalogue, sources and patch/version handling, then prepare a schema proposal and coverage checklist.
- It explicitly says not to change existing indicators, Tier List or TOP Picks.

Do not silently promote proposed phases or candidate features into approved requirements. Confirm decisions with the user when approval is required.

### C. Existing indicators — protected, not the target

Existing Match Indicator and Showdown Draft Indicator are separate, already-existing workstreams.

Do not:
- rename the old indicator and call it the new model;
- reuse its formula as if it were the action-based model;
- alter its code, RPCs, UI, weights or behavior as part of this task;
- change Tier List or TOP Picks;
- assume that the old Draft Indicator roadmap is the current task.

Relevant existing implementation files include:
- `assets/js/modules/08-draft-indicator-rules-v1.js`
- `assets/js/modules/09-showdown-draft-indicator-v1.js`

These paths are context only. Do not edit them without a separately approved reason.

## 4. Verified repository state at the last audit

The following facts were read from `development` on 2026-11-25. They are a dated snapshot and must be rechecked before relying on them after the branch advances.

### Hero knowledge progress

Source of truth:
- `docs/HERO_KNOWLEDGE_PROGRESS.md`

At the audited revision, its latest restart instruction is **Stage 2AD4**:
- try alternate retrieval routes for 20 profiles whose direct Stargazer page fetches were unavailable;
- verify source version and patch applicability per hero;
- expand AFK.global cross-checks beyond the five reviewed profiles;
- preserve Season Skill separately from Season Charm;
- only then consider an import schema/dry-run.

This Stage 2AD4 instruction belongs to the **hero-source verification workstream**. It is not permission to restart the extraction or to import data.

### Consolidated V4 dry run

Canonical index:
- `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN.json`

Validation:
- `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_VALIDATION.json`

Audit:
- `docs/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_AUDIT.md`

Recorded V4 state:
- 131 tracker heroes represented; no missing or unexpected hero IDs;
- 237 capture records;
- 1,329 section evidence records;
- 1,032 unique logical sections;
- 301 sections with consistent explicit per-section tags;
- 731 sections with unknown per-section tags;
- zero tag conflicts;
- zero unresolved section-type conflicts;
- zero source/locale/provenance mismatches;
- 20 profiles pending direct page retrieval;
- 131 profiles pending patch verification;
- 126 profiles pending broader secondary-source review;
- five profiles cross-checked against a secondary source;
- three AFK.global Season Skill observations kept separate from Stargazer Season Charm.

**Critical limitation:** V4 is explicitly `consolidated_dry_run_not_for_import`. It must not be imported into Supabase. Descriptions are paraphrased summaries, not verbatim source text. No source patch/version was verified for any of the 131 profiles. Unknown tags must remain unknown; they do not mean that an ability has no mechanic.

The V4 shards are:
- `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_V4_PART_01.json`
- `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_V4_PART_02.json`
- `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_V4_PART_03.json`
- `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_V4_PART_04.json`

The canonical index, not an old V1/V2/V3 shard or a chat summary, identifies the current consolidated data set.

### New analysis plan

Source of truth:
- `docs/HERO_KNOWLEDGE_AND_COMPOSITION_ANALYSIS_PLAN.md`

This plan was created on 2026-11-25 and is marked planning only. It says:
- do not equate official class with practical function;
- record ability facts, conditions, targets, durations and limitations;
- permit multiple functions per hero;
- keep facts separate from hypotheses;
- version knowledge by patch;
- preserve provenance and confidence;
- do not claim causation from correlation;
- begin composition analysis only after adequate, verified knowledge coverage;
- test hypotheses against match data with sample sizes, uncertainty and opponent context;
- evaluate predictive value chronologically/out of sample;
- only consider a separate UI after the analytical gates pass.

Initial Lily May + Ravion observations are explicitly illustrative and based on only three matches. They are not established synergy rules and must not be hard-coded.

## 5. What is not established or approved

Unless a newer source document or explicit user decision proves otherwise, treat these as OPEN / NOT APPROVED:

- final scoring formula and weights for the action/ability model;
- final indicator formula and all weights;
- any fixed hero role or one-role-per-hero assignment;
- any hard-coded synergy or counter bonus;
- whether match-level combat action telemetry is available;
- minimum sample thresholds and shrinkage settings;
- whether high-rank matches should receive extra weight;
- whether the eventual output should be a single score, multiple dimensions, or both;
- whether/when to create a UI;
- any Supabase schema, RPC, table, or data import;
- any change to existing indicators or other production-facing features.

Do not invent answers to these questions. Search the repository and available data first; ask the user only when the decision genuinely requires their approval.

## 6. Mandatory operating rules

### One active task

- Work on one explicitly identified task at a time.
- Do not expand scope into unrelated tracker features.
- Before a tool operation, know which task and phase it belongs to.

### Before touching code or data

- Identify the active file, function, call path and script/module load order.
- Inspect the existing implementation in place.
- Prefer modifying an existing implementation in place only when the change is approved.
- Do not add duplicate functions, overrides, CSS/JS files, or script/link tags without explicit approval.
- Do not touch Supabase, `main`, migrations, production RPCs or existing indicators unless explicitly authorized and justified.

### Evidence and status language

Every claim must be labelled correctly:
- **PROPOSAL** — suggested, not approved;
- **APPROVED** — user accepted the decision;
- **EXECUTED** — a tool confirmed the operation;
- **TESTED** — a named test ran and its result is recorded;
- **BLOCKED** — cannot proceed, with the reason;
- **SUPERSEDED** — replaced by a newer decision/result, with a pointer to it.

Never describe a plan as implementation, a code write as a passing test, a static inspection as runtime verification, or a rendered layout as visually approved. Visual appearance is not verified until the user confirms it in Live Preview.

### Small, recoverable operations

- Break long tasks into small batches with explicit boundaries.
- Before each meaningful operation, record what is about to be done and its exact target.
- After each operation, record the actual result, including errors, counts, file paths, commit IDs, query/RPC names, test commands and test output as applicable.
- Do not leave a 30-minute chain of uncheckpointed work.
- Do not launch multiple dependent writes in parallel.
- Keep the last known-good state and the next single action explicit.



### Mandatory Handoff update after every project interaction

- Treat every user turn about this project as an interaction that must be reflected in this file before the response is considered complete.
- Record user decisions, approvals, scope changes, corrections, blockers and next-step instructions in the action log, even when the interaction does not trigger a repository or database operation.
- Record each meaningful tool operation and its actual result. For a discussion-only interaction, add a concise interaction/action entry stating what was decided or clarified and whether repository state changed.
- Update the current-state and restart-point blocks whenever the status, constraints, completed work or next action changes.
- Do not end a project task response while this handoff is stale. If an operation is interrupted or blocked, record that state and the verification/next action before ending the turn.

### Retry / timeout / interruption protocol

If a tool call times out, a response is truncated, the model is interrupted, or the user presses Retry:

1. Mark the operation `INTERRUPTED/UNKNOWN`, not FAILED, unless the tool explicitly confirms failure.
2. Do not immediately repeat it.
3. Inspect the target resource: fetch the file, check the branch HEAD/commit history, query the relevant read-only state, or inspect the operation's status.
4. Decide whether the operation:
   - completed despite the lost response;
   - did not happen;
   - partially completed;
   - remains genuinely unknown.
5. If it completed, record the confirmed result and continue with the next action.
6. If it did not happen, retry only that operation.
7. If it partially completed, reconcile the partial result before doing anything else.
8. For non-idempotent actions (commits, inserts, migrations, imports, file creation), never blindly replay. Check for the created artifact/commit/row first.
9. Preserve the original action ID and add a retry attempt entry. Do not erase the failed/interrupted attempt.

**Never restart a whole batch or phase because the conversation context was lost.**

## 7. Required action log format

Append a record for every meaningful operation: repository/file read, search, data query, analysis run, code edit, document edit, test, commit, deployment, or external mutation.

Use this format:

```md
### ACTION <monotonic-id> — <short verb + target>
- Started: <date/time + timezone, if known>
- Task / phase: <one active task and phase>
- Status: STARTED | COMPLETED | FAILED | INTERRUPTED/UNKNOWN | BLOCKED
- Purpose: <why this operation is necessary>
- Exact target: <repo, branch, path, function, query, RPC, dataset, or test>
- Inputs / prior state: <commit SHA, file SHA, row count, parameters, source refs>
- Operation: <what was actually called or changed>
- Result: <measured output, exact error, counts, or explicit no-change>
- Evidence: <tool result, commit SHA, test output, file path>
- Decision: <what this result means; separate fact from interpretation>
- Next single action: <one precise next operation>
```

Rules:
- Never write `done` without describing what was done and the evidence.
- Never overwrite an earlier action record. Append a correction or superseding record and link to the old ID.
- If an operation has several independent substeps, log each substep separately.
- If work is interrupted before the result is known, leave the action open as INTERRUPTED/UNKNOWN and make verification the next action.
- Keep a concise current-state block near the top of this file updated after each completed stage. The detailed action history remains append-only.

## 8. Required checkpoint after every stage

At the end of each coherent stage, update the relevant progress document and this handoff file with:

1. what was executed;
2. exact files/data/functions touched;
3. what was tested and exact result;
4. what was not done;
5. decisions approved by the user;
6. blockers and unresolved questions;
7. exact next action;
8. commit SHA / migration ID / test artifact, if any.

Commit one coherent documentation or code change at a time on `development`. Before committing, show the user the exact paths and a minimal diff. Do not commit unrelated changes.

## 9. Resume checklist — use this verbatim

- [ ] Read `docs/AI_SESSION_HANDOFF.md` first.
- [ ] Check current `development` HEAD; compare with the recorded SHA.
- [ ] Read `docs/HERO_KNOWLEDGE_AND_COMPOSITION_ANALYSIS_PLAN.md`.
- [ ] Read `docs/HERO_KNOWLEDGE_PROGRESS.md` and identify its latest restart point.
- [ ] Read the canonical V4 index and validation only if hero-data state is relevant to the next action.
- [ ] Inspect the action log for STARTED or INTERRUPTED/UNKNOWN operations.
- [ ] Verify whether the last operation took effect before retrying anything.
- [ ] State the one active task, current phase, last confirmed result and next single action.
- [ ] Do not edit code or Supabase until the exact target and approval are clear.

## 10. Current restart point after ACTION 0039

**M3 day-level robustness analysis (2026-11-27; read-only):**
- Re-extracted and validated the same 1,421 approved matches with six distinct heroes and complete order for both sides. Reconstructed global slots Blue 1, Red 1, Red 2, Blue 2, Blue 3, Red 3; generated 910 OOF predictions across the established expanding chronological folds (511/270, 781/366, 1,147/274 train/validation).
- Refit the fixed M3 specification with training-only map, official class-by-global-slot and hero-identity-by-global-slot features; L2 lambda=0.1 under the established average-loss regularization scale; unpenalized intercept. The corrected fit reproduced the established pooled M0/M3 metrics and fold M3 metrics to reported precision. Each optimizer reached the 1,000-iteration cap; maximum gradient residuals were approximately 2.40e-7, 1.03e-6 and 2.36e-6. Treat this as a consistency check, not as all fits meeting the strict 1e-7 tolerance.
- Pooled OOF M0 remained log loss/Brier 0.692305/0.249568; M3 remained 0.6879996/0.2473894 (accuracy 54.51%, AUC 0.5539). M3-minus-M0 differences were -0.004305 log loss and -0.002178 Brier.
- Per validation day, M3-minus-M0 log loss/Brier differences were: Nov 20 (n=152) +0.000677/+0.000308; Nov 21 (n=118) -0.006506/-0.003301; Nov 22 (n=181) -0.005648/-0.002749; Nov 23 (n=185) -0.005140/-0.002729; Nov 24 (n=188) -0.003513/-0.001774; Nov 25 (n=86) -0.007205/-0.003533. Negative values favor M3. Thus M3 improved both primary metrics on five of six days; Nov 20 was a small deterioration.
- Leave-one-day-out pooled differences remained in M3's favor for all six omitted-day cases. Across the six cases, log-loss differences ranged from -0.005305 to -0.003972 and Brier differences from -0.002677 to -0.002011.
- A paired day-cluster bootstrap resampled the six observed validation days with replacement (20,000 replicates, preserving each sampled day's match count weighting). Conditional 95% percentile intervals for M3-minus-M0 were [-0.006074, -0.002188] for log loss and [-0.003070, -0.001145] for Brier. These intervals are conditional on fixed OOF predictions and do not refit models inside resamples. With only six day clusters, uncertainty about generalization across future periods remains substantial. The exact one-sided sign test for improvement on at least five of six days is p=0.109.
- Interpretation: the pooled M3 advantage is not driven by one unusually favorable validation day; it persists when any single day is omitted. This strengthens the within-sample robustness evidence but does not establish reliable future-period performance or justify freezing/deploying M3.
- Transient analysis corrections: early offline fitting attempts failed to reproduce the established M3 metrics because of regularization scaling / L-BFGS two-loop implementation issues and were discarded. After correcting the optimizer and using the established regularization scale, M0/M3 pooled metrics and fold M3 metrics reproduced the recorded values. No faulty prototype output was accepted as an analysis result.
- The approximately 50 reserved unrecorded matches were not accessed, entered or used. No Supabase writes, code changes, prediction-row changes or persistent analysis artifacts occurred.

**M3 calibration analysis (2026-11-27; read-only):**
- Re-extracted the same 1,421 approved complete-order matches and reconstructed the established global slots Blue 1, Red 1, Red 2, Blue 2, Blue 3, Red 3. Generated 910 OOF predictions across the same expanding chronological folds: 511/270, 781/366 and 1,147/274 (train/validation).
- Refit the fixed M3 specification: training-only map, official class-by-global-slot and hero-identity-by-global-slot features; L2 lambda=0.1; unpenalized intercept. The corrected objective reproduced the previously recorded OOF metrics to reported precision. The final optimizer run reached its 1,000-iteration cap; maximum gradient residuals by fold were approximately 5.2e-8, 1.03e-6 and 2.36e-6. Treat this as a metric/prediction consistency check, not as all fits meeting the earlier strict gradient tolerance.
- Calibration-in-the-large (mean predicted Blue probability minus observed Blue win rate): fold 1 +3.00 percentage points (57.45% vs 54.44%); fold 2 +4.14 pp (56.33% vs 52.19%); fold 3 -1.65 pp (53.09% vs 54.74%); pooled +2.06 pp (55.69% vs 53.63%).
- Pooled M3 metrics remained log loss 0.6879996, Brier 0.2473894, accuracy 54.51% and AUC 0.5539. Equal-count reliability deciles showed non-monotonic observed rates and local prediction/observation deviations.
- Intercept-only logistic recalibration used only earlier OOF outcomes to adjust the next fold. Fold 2 used fold 1 outcomes (offset -0.12294 logit): log loss/Brier changed from 0.690504/0.248615 to 0.687265/0.247040. Fold 3 used folds 1+2 outcomes (offset -0.14903): metrics changed from 0.683992/0.245435 to 0.689212/0.248031.
- Paired 2,000-resample bootstrap 95% percentile intervals for adjusted-minus-raw metrics included zero in both folds: fold 2 log loss [-0.00990, 0.00320], Brier [-0.00489, 0.00163]; fold 3 log loss [-0.00334, 0.01406], Brier [-0.00166, 0.00695]. Intercept adjustment leaves AUC/ranking unchanged but can change threshold-based accuracy.
- Interpretation: calibration direction changes over time. The prior-fold intercept-only correction did not transfer consistently; no recalibration method or parameter is approved. M3 remains weak/provisional, with no model freeze or deployment.
- Transient issues: an initial prototype used incorrect L2 scaling and was discarded; a subsequent tool execution timed out without persistent effects; the corrected objective was rerun. No tuning or alternative model was performed.
- The approximately 50 reserved unrecorded matches were not accessed, entered or used. No Supabase writes, code changes, prediction-row changes, persistent analysis artifacts or production implementation occurred.

**Player-identifiability and Phantimal context audit (2026-11-27; read-only):**
- Re-fetched the current `development` branch, `main`, and this full Handoff before the audit/update. At the start of the documentation stage, development HEAD was `d18eef27ebacaa2f03c7d2342eda01644d07dbd7`, main HEAD was `35fc677aa099265aaa89083d97a40254a1f4587d`, and the Handoff blob was `bbde96e1472452623883d56def7ca2a990e05092`.
- Inspected the public table schemas and queried only approved, complete-order match records and associated hero/map metadata. No write operation was issued.
- The match schema has no player/account identifier fields. `submitter_name` is populated for only 13 of 1,421 complete-order matches and has seven distinct non-empty values; it is not a usable player identifier or control.
- Both side Phantimal fields are populated throughout the 1,421-match sample. Five common categories appear across all five maps. Celestial and Hypogean observations are confined to Tranquil Grounds on Nov 11–12 and have very small support; their effects cannot be separated from that map/time slice using these data.
- There are 1,420 distinct exact ordered matchups among 1,421 records; only one exact matchup is repeated. The historical sample is therefore not dominated by repeated identical matchups.
- Interpretation: player-skill confounding cannot be controlled with the current schema. Phantimal is a candidate contextual feature block not included in M0–M3, but its incremental predictive value must be tested out of sample and with map/time support limitations explicit. Raw category win rates are not causal evidence.
- The approximately 50 reserved unrecorded matches were not accessed, entered or used. No Supabase writes/schema changes, application code, prediction rows, persistent analysis artifacts, reserved test set, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- **Superseded by ACTION 0036:** the fixed-split M3 vs M3+side-specific-Phantimal comparison has been completed. See the latest block below for results and the next sensitivity check.

**M3 vs M3 + side-specific Phantimal comparison (2026-11-27; read-only):**
- Re-fetched development HEAD, main HEAD and the complete Handoff before analysis/update. The analysis started from development HEAD `11316233f54e78e51ee428376f3fa38998f8d7b8`, main HEAD `35fc677aa099265aaa89083d97a40254a1f4587d`, and Handoff blob `7fa885b1b2e609bbd818fea298a61d4d53d151cb`.
- Re-extracted and validated the same 1,421 approved matches with complete order on both sides and six distinct hero picks. Generated 910 OOF predictions using the established expanding chronological folds (511/270, 781/366, 1,147/274 train/validation).
- Baseline M3 specification was unchanged: training-only map, official class-by-global-slot and hero-identity-by-global-slot indicators; full one-hot categorical encoding; L2 lambda=0.1 under the established average-loss regularization scale; unpenalized intercept. M3+Phantimal added separate training-only full one-hot categorical indicators for `blue_phantimal` and `red_phantimal`. No hyperparameter or feature tuning was performed.
- The corrected implementation reproduced the established first-fold M3 log loss/Brier (0.688672/0.247710), confirming the full one-hot parameterization used by the earlier M3 fits. Earlier execution attempts timed out or used an incompatible reference-category encoding and were discarded; no results from those attempts were accepted. The final comparison used the matching parameterization and converged to maximum gradient residual below approximately 1.1e-7.
- Pooled OOF metrics: M3 log loss 0.687999, Brier 0.247389, accuracy 54.51%, AUC 0.5539; M3+Phantimal log loss 0.685838, Brier 0.246332, accuracy 55.38%, AUC 0.5608. Point estimates for both primary proper scores improved in all three chronological folds.
- A per-match paired bootstrap (10,000 resamples) and a validation-day cluster bootstrap (six days, 20,000 resamples) produced 95% intervals that included zero for both log-loss and Brier differences. Point improvements remained when omitting any one validation day; both primary metrics improved on five of six days, with one day showing deterioration. These conditional resamples use fixed OOF predictions and do not refit models inside bootstrap samples.
- Five common Phantimal categories are represented across all five maps. Celestial and Hypogean are rare and confined to Tranquil Grounds on Nov 11–12; neither appears in the validation period. No unseen Phantimal category occurred in validation. The rare-category effects are therefore not independently validated and remain confounded with that narrow map/time slice.
- Interpretation: adding side-specific Phantimal indicators yields a consistent point-estimate improvement across folds, but neither paired-match nor day-cluster bootstrap excludes no improvement. Treat this as a promising but inconclusive incremental signal, not proof of predictive value, causation or a deployable feature.
- The approximately 50 reserved unrecorded matches were not accessed, entered or used. No Supabase writes/schema changes, application code, prediction rows, persistent analysis artifacts, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- **Next single action:** stop category-level Phantimal effect estimation on this dataset because map/time overlap is insufficient. Continue only with a read-only audit of other recorded-data limitations or model-validity questions that do not reuse the unsupported category-by-map/time comparison. Keep the approximately 50 unrecorded matches reserved. Do not tune, freeze, recalibrate, deploy or implement production changes without separate authorization.


**Sparse Phantimal category / map-time concentration sensitivity (ACTION 0037; 2026-11-27; read-only):**
- Re-fetched development HEAD `cabe22b7b77a6876e9ad0544f0a69aace1a203a9`, main HEAD `35fc677aa099265aaa89083d97a40254a1f4587d`, and the complete Handoff (blob `dc10633b92459587d8f3df1e2fcd2a1177af9cf8`) before analysis and documentation update. Read Section 10 and ACTION 0036.
- Revalidated 1,421 approved complete-order matches with six distinct hero picks; generated 910 OOF predictions across the same expanding chronological folds (511/270, 781/366, 1,147/274 train/validation). The unchanged M3 specification and fixed L2 lambda=0.1 were retained; no tuning.
- Phantimal support: Blue had 12 Celestial and 9 Hypogean observations; Red had 8 Celestial and 5 Hypogean. There were 27 matches with at least one rare-category observation. All rare observations were in Tranquil Grounds on Nov 11–12; the slice contained 53 matches, of which 27 had a rare category. Five common categories occur across all five maps; no rare category appeared in validation.
- Common-category-only Phantimal features (dropping Celestial/Hypogean feature levels but retaining all matches) produced log loss/Brier 0.68584073/0.24633359, accuracy 55.38%, AUC 0.560834, versus unchanged M3 0.68799957/0.24738945. The common-only result is nearly identical to full M3+Phantimal (0.685838/0.246332); rare levels contribute negligibly to pooled scores.
- Excluding the 27 rare-category matches from training only (validation unchanged; fold training sizes 484/754/1,120) yielded M3 log loss/Brier 0.68777502/0.24728079 and common-Phantimal 0.68563812/0.24624228. Both primary metrics improved in all three folds.
- Excluding all 53 Tranquil Grounds Nov 11–12 matches from training only (validation unchanged; fold training sizes 458/728/1,094) yielded M3 log loss/Brier 0.68751127/0.24715402 and common-Phantimal 0.68535596/0.24610666. Both primary metrics improved in all three folds.
- Paired-match bootstrap (10,000 resamples; conditional on fixed OOF predictions, no refit) 95% intervals for augmented-minus-M3 differences all included zero:
  - Common-only, all training rows: log loss [-0.0053980, 0.0011774], Brier [-0.0026392, 0.0005718].
  - Exclude 27 rare-category training matches: log loss [-0.0054482, 0.0010858], Brier [-0.0026542, 0.0005429].
  - Exclude 53 early Tranquil Grounds training matches: log loss [-0.0053571, 0.0010633], Brier [-0.0026134, 0.0005331].
- Interpretation: the small Phantimal point-estimate improvement is not driven by rare Celestial/Hypogean levels or solely by the narrow early Tranquil Grounds slice. It remains directionally consistent when these rows are removed from training, but uncertainty remains inconclusive because every paired-bootstrap interval includes zero. This is not causal evidence and does not justify feature freeze, recalibration or deployment.
- Transient issues corrected/discarded before accepting results: a log-loss edge case with probabilities rounded to 0/1 was corrected using stable clipping; a bootstrap extraction with incorrect Red pick ordering was discarded and re-extracted by `pick_order`; an AUC denominator error in a preliminary diagnostic was discarded and recomputed correctly.
- The approximately 50 reserved unrecorded matches were not accessed, entered or used. No Supabase writes/schema changes, code, prediction rows, persistent analysis artifacts, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- **Next single action:** continue read-only evaluation of the same approved empirical model using already-recorded data only; investigate whether side-specific Phantimal associations are consistent across chronological folds / map support without changing the feature specification or tuning. Keep the reserved independent test set untouched; do not freeze, recalibrate, deploy or implement production changes without separate authorization.



**Side-specific Phantimal association stability audit (ACTION 0038; 2026-11-27; descriptive/read-only):**
- Re-fetched development HEAD `6d8fbb8012e8d0e0e54c5f3eaf46899a30097fc5`, main HEAD `35fc677aa099265aaa89083d97a40254a1f4587d`, and the full Handoff (blob `4144ef8aa6cd03a19a231a578f0513b999d58039`) before analysis and this update. Read Section 10 and ACTION 0037.
- Read the Supabase skill and used read-only SELECTs only against approved complete-order records. Revalidated 1,421 approved matches and reconstructed the existing validation rows (910 matches) across folds 511/270, 781/366 and 1,147/274 train/validation. No model refit, feature change, tuning or bootstrap was performed.
- Descriptive category win rates and deviations from each side's fold baseline were aggregated by fold and side. For Blue, Graveborn deviations were +4.81, +12.68 and +6.37 percentage points across folds 1–3; Lightbearer deviations were -14.44, -2.19 and -15.35 pp; Mauler deviations were -6.44, -1.12 and -4.74 pp. These are unadjusted descriptive differences, not estimates of independent category effects.
- For Red, direction was less stable: Graveborn deviations were +5.87, -7.81 and +0.90 pp; Mauler -0.91, +2.19 and +4.74 pp; Wedge of Matter +7.33, +3.64 and +1.06 pp; Wilder -12.22, -2.23 and +1.80 pp. Fold-specific support varies, so small-cell rates are noisy.
- Map-stratified results demonstrate additional variation. In fold 2, Blue Lightbearer was -16.23 pp vs the local fold/map/side baseline on Fierce Duel but +6.97 pp on Tactical Grounds. Red Graveborn was -25.00 pp on Fierce Duel and +3.75 pp on Tactical Grounds. These are unadjusted category outcome differences within small strata, not causal effects.
- Critical identification limitation: fold 1 validation contains only Fierce Duel; fold 2 contains both Fierce Duel and Tactical Grounds; fold 3 contains only Tactical Grounds. Map and calendar period overlap poorly, so map-specific associations and temporal drift cannot be separated robustly. Several category-by-map-fold cells have modest sample counts.
- Interpretation: the descriptive evidence does not support a universal, side-independent Phantimal category effect. Some Blue associations have a consistent direction across folds, while Red associations vary; even within fold 2, category deviations differ materially by map. These results do not isolate an incremental predictive contribution and do not replace the ACTION 0036/0037 fixed-split model comparisons. The M3+Phantimal point-estimate improvement remains inconclusive; no causal claim, feature freeze, recalibration or deployment is approved.
- Scope: no Supabase writes, no model fitting/refit, no schema/code/prediction-row changes, no persistent analysis artifact, and no use of the approximately 50 reserved unrecorded matches. V4/hero JSON, existing indicators, Tier List, TOP Picks and `main` were not modified.
- **Next single action:** assess whether the existing chronological folds have enough overlapping map/time support for any defensible map-adjusted Phantimal comparison; if not, document that this dataset cannot identify the effects and stop extending category-level inference. Use recorded matches only; keep the reserved independent test set untouched.



**Map/time overlap and Phantimal identifiability audit (ACTION 0039; 2026-11-27; read-only):**
- Re-fetched development HEAD `1ccd96f03f18a06324feccd67c762f5222990e50`, main HEAD `35fc677aa099265aaa89083d97a40254a1f4587d`, and the complete Handoff (blob `613ee7edf20007066b1be25aecad53c861b2894d`) before this documentation update. Read Section 10 and ACTION 0038.
- Read the Supabase skill and used read-only SELECTs only against approved complete-order records in project `rwnbxhrkjjlfuljhwdpt`. Revalidated the 1,421-match sample and grouped match counts by chronological position, date and map. No model was fitted/refitted and no feature or fold was changed.
- Validation fold 1 (Nov 20–21; 270 matches) contains only Fierce Duel. Fold 2 (Nov 22–23; 366 matches) contains 144 Fierce Duel and 222 Tactical Grounds matches. Fold 3 (Nov 24–25; 274 matches) contains only Tactical Grounds. Therefore map is nearly separated from calendar period across validation folds.
- The only same-day validation overlap between the two maps is Nov 22: 144 Fierce Duel matches (ordered positions 782–925) and 37 Tactical Grounds matches (positions 926–962). Nov 23 onward in fold 2 is Tactical Grounds only; folds 1 and 3 each have a single map.
- On Nov 22, category-by-side support in Tactical Grounds is sparse: Blue counts include Graveborn 5, Lightbearer 4, Mauler 2, Wilder 5 and Wedge of Matter 21; Red counts include Graveborn 4, Lightbearer 6, Mauler 3, Wilder 7 and Wedge of Matter 17. Same-day Fierce Duel cells are larger but remain observational. These counts do not support stable category-specific map-adjusted estimates.
- Interpretation: the current chronological split does not provide sufficient map/time overlap to identify a defensible map-adjusted Phantimal effect. The same-day overlap is narrow and several category/side cells contain only 2–7 matches. A more complex model on these data would risk fitting sparse cells and conflating map effects with temporal drift. Stop extending category-level Phantimal inference on this dataset; retain only the earlier fixed-split comparisons as inconclusive predictive evidence, not causal effects.
- Evidence: read-only date/map/fold counts and Nov 22 side/category counts. No model fit, inferential test, bootstrap or causal estimate was performed.
- Scope: no Supabase writes/schema changes, code, prediction rows, persistent analysis artifacts or production implementation. The approximately 50 reserved unrecorded matches were not accessed, entered or used. V4/hero JSON, existing indicators, Tier List, TOP Picks and `main` were not modified.
- **Next single action:** stop category-level Phantimal effect estimation on this dataset. Continue only with a read-only audit of other recorded-data limitations or model-validity questions that do not rely on unsupported category-by-map/time comparisons. Keep the reserved independent test set untouched.


**Task:** evaluate 3v3 Showdown match outcomes empirically, separating individual hero performance from teammate-dependent effects and testing whether ability-derived relations add value beyond hero identity, official class and match context. empirically, separating individual hero performance from teammate-dependent effects and testing whether ability-derived relations add value beyond hero identity, official class and match context.

**Approved model-design direction (analysis design only; no implementation approved):**
- **M0 — side baseline:** observed Blue win baseline is 784/1,425 (55.02%); on the 1,421-match complete-order sample it is 782/1,421 (55.03%). For every validation fold, calculate the baseline from that fold's training data only.
- **M1 — match context:** map, side and exact pick-order context are available, but map is strongly confounded with calendar period. The event field has only one observed value and adds no variation. The global pick sequence is fixed (Blue 1, Red 2, Blue 2, Red 1); only the selected heroes' slot assignments vary.
- **M2 — official classes:** class composition is sufficiently varied for an initial ablation: 54/56 possible three-hero class compositions occur for Blue and 55/56 for Red; 44 Blue and 43 Red compositions occur at least 10 times.
- **M3 — hero identity:** 110 observed heroes. Median overall appearances per hero: 72. In the first training window all 110 are represented, median 25.5 appearances; 93 have at least 10 appearances. Use regularized or hierarchical hero effects, not unpooled independent estimates.
- **M4 — ability-derived team functions:** test only when hero-profile coverage is adequate; unknown or missing profile information must remain unknown, not be encoded as absence of a mechanic.
- **M5 — teammate interactions:** estimate incremental teammate contribution beyond both heroes' individual baselines. Keep A→B and B→A directions separate; raw pair win rates are not proof of synergy.
- **M6 — opponent interactions:** test candidate kit-derived relations as hypotheses, not as proof that an ability triggered or caused a result.
- Compare feature blocks with nested ablations on identical splits. Prefer a transparent regularized logistic or hierarchical model over a black-box first model.

**Read-only feasibility findings (2026-11-26):**
- 1,425 approved historical matches have six distinct hero selections, a 3v3 split, a winner and map context. All 1,425 have a non-null played_at; timestamps are unique, so chronology has no timestamp ties.
- Both sides' exact draft order is complete in 1,421 matches. Four matches have neither side's order complete; no partial-order cases were observed. The proposed common M0–M3 evaluation sample is therefore 1,421 matches.
- Five maps are represented. Map occurrence is strongly time-segmented in the recorded period: Tranquil Grounds appears Nov 11–13, Top Defender Nov 14–16, Siegebreaker Nov 17–19, Fierce Duel Nov 20–22, and Tactical Grounds Nov 22–25. The first fold has no Fierce Duel training examples; the second has no Tactical Grounds training examples. Map effects therefore cannot be cleanly separated from calendar-period effects in these data.
- The event field has one observed value (showdown-current), so it cannot explain between-match variation in this sample.
- The official class catalogue has six classes, with 15–23 heroes per class. Three-hero class composition has broad support: 54/56 possible Blue combinations and 55/56 Red combinations appear; 44 Blue and 43 Red combinations have at least 10 observations.
- Hero frequency is sufficient for a regularized first identity model but remains uneven: 110 observed heroes, 9–174 appearances overall, median 72; in the first training window median appearances are 25.5, four heroes have fewer than five appearances, and 93 have at least ten.
- The existing ss_match_predictions rows are not a prospective benchmark: all 1,425 historical prediction rows were calculated with the outcome already known. Do not use them as out-of-sample predictions.
- created_at is not a substitute for match chronology: 1,046 records have played_at < created_at. The chronology must use played_at. At each proposed fold cutoff, all training matches were already created before that cutoff, so the selected expanding-window training sets do not include records first created after their cutoff.
- The reserved approximately 50 unrecorded matches were not accessed, entered or used.

**Proposed common chronological expanding-window splits (UTC cutoffs; complete-order sample only):**

| Fold | Training matches | Validation matches | Validation period |
|---|---:|---:|---|
| 1 | 511 | 270 | Nov 20–21 |
| 2 | 781 | 366 | Nov 22–23 |
| 3 | 1,147 | 274 | Nov 24–25 |

The three validation windows are disjoint and cover 910 matches. In fold 1, the training-only Blue baseline is 294/511 (57.53%); validation Blue rates are 147/270 (54.44%), 191/366 (52.19%) and 150/274 (54.74%) in the three successive validation windows. These are descriptive baselines, not fitted model results.

**Leakage-safe feature rules:**
- Use played_at for chronological ordering. For each fold, fit all parameters, class/hero effects, encoders and any historical aggregates on training rows only.
- Calculate the Blue-side baseline separately from the training portion of each fold; do not use the global 55.02% baseline as a fold prediction.
- For any future rolling hero/class/map win-rate feature, use only matches strictly earlier than the target match and ensure the data record was available by the prediction cutoff. Exclude the target match itself.
- Treat map as an available categorical input but flag the period confounding and unseen-map problem in folds 1 and 2. Do not interpret its fitted coefficient as a causal map effect.
- The fixed global pick sequence is not a varying feature. If testing draft-order effects, use hero/class identity by pick slot and only matches with complete order.
- Compare M0–M3 on identical folds and identical rows. No model has been fitted or tuned in this feasibility stage.

**Validation and test-set rules:**
- Use chronological walk-forward / expanding-window splits and prevent future leakage.
- Compare feature blocks on identical splits. Primary metrics remain log loss and Brier score; secondary metrics accuracy and AUC. Inspect calibration and uncertainty.
- Match-level associations cannot establish that an ability interaction actually occurred or caused a win.
- Approximately 50 unrecorded matches remain reserved as an independent test set. Do not enter, inspect for tuning, or otherwise use them before a model version is frozen.
- Do not alter existing indicators, Tier List, TOP Picks, application code, Supabase schema/data, migrations, V4 data or hero JSON artifacts without separate approval.

**Offline M0–M3 backtest results (2026-11-26; fixed exploratory specification):**
- Common sample: 1,421 approved matches with all six distinct picks and complete order on both sides. Three disjoint expanding-window validation folds: 511/270, 781/366 and 1,147/274 (train/validation), totaling 910 out-of-fold validation predictions.
- Global pick slots encoded in the order Blue 1, Red 1, Red 2, Blue 2, Blue 3, Red 3. M0: training-only Blue win-rate intercept. M1: map categorical effects. M2: M1 plus official class indicators by global pick slot. M3: M2 plus hero-identity indicators by global pick slot. L2 penalty lambda=0.1 on non-intercept coefficients, fixed for this run; no hyperparameter tuning. All fitted models reached the gradient tolerance.
- Pooled out-of-fold metrics (log loss / Brier primary; accuracy / AUC secondary):
  - M0: 0.692305 / 0.249568; accuracy 53.63%; AUC 0.4987.
  - M1: 0.692916 / 0.249869; accuracy 53.63%; AUC 0.4908.
  - M2: 0.690742 / 0.248753; accuracy 53.52%; AUC 0.5318.
  - M3: 0.687999 / 0.247389; accuracy 54.51%; AUC 0.5539.
- M1 did not improve on M0. M2 showed small point improvements over M1/M0, but paired bootstrap intervals for M2 versus M1 and M0 included zero. M3 improved on M2 in each fold; paired bootstrap for M3 minus M2 gave log-loss difference -0.002743 (95% interval -0.004643 to -0.000767) and Brier difference -0.001364 (-0.002286 to -0.000405). M3 versus M0 was directionally better (log-loss -0.004290; Brier -0.002140), but both paired intervals included zero.
- Interpretation: the hero-identity-by-pick-slot block contains incremental predictive signal beyond official class in this sample. The evidence does not yet establish a reliable improvement over the side-only baseline, nor does it justify freezing or deploying M3.
- Caveats: map is confounded with calendar period and is unseen in validation folds 1 and 2; no player identifiers or execution telemetry are available. Bootstrap intervals are conditional on the generated out-of-fold predictions and do not refit models inside each resample. Match-level associations are not causal evidence.
- The reserved approximately 50 unrecorded matches were not accessed, entered or used. No database writes, code changes, prediction-row changes or production implementation occurred.

**Robustness/sensitivity analysis (2026-11-26; read-only):**
- Re-fetched and validated the same 1,421 approved complete-order matches with six distinct heroes and complete per-side pick order; 910 out-of-fold validation rows remained split across the same three expanding chronological folds (511/270, 781/366, 1,147/274 train/validation).
- Reproduced the original M1–M3 pooled metrics at the original fixed L2 penalty lambda=0.1, including M3 log loss 0.687999 and Brier 0.247389. The M0 baseline was unchanged.
- Refit M1, M2 and M3 at lambda values 0.01, 0.03, 0.1, 0.3 and 1.0, using the same training-only encoders, chronological folds and non-intercept L2 penalty. No value was selected and no tuning was performed.
- Pooled M3 log loss / Brier by lambda: 0.01 = 0.699725 / 0.251548; 0.03 = 0.689791 / 0.247983; 0.1 = 0.687999 / 0.247389; 0.3 = 0.689649 / 0.248250; 1.0 = 0.691274 / 0.249059. M3 improved over M2 on both primary metrics at all five penalties. Relative to M0 (0.692305 / 0.249568), M3 improved at 0.03–1.0 but not at 0.01.
- Ablation without map effects (class-by-slot plus hero-by-slot) slightly outperformed M3 with map effects on pooled log loss and Brier at all five penalties. At lambda=0.1, no-map M3 was 0.687342 / 0.247070 versus 0.687999 / 0.247389 with map effects. This is a small observational difference, not proof that maps have no predictive value; map/calendar confounding and unseen validation maps remain.
- At lambda=0.1, M3 with map effects improved on M0 and M2 in each of the three validation folds. The fold-level direction was consistent with the original backtest.
- Sensitivity findings are conditional on this dataset and fixed chronological folds. No paired bootstrap was rerun for every lambda/ablation; do not infer statistical significance for those new comparisons. The earlier paired bootstrap result for M3 versus M2 at lambda=0.1 remains the only interval estimate recorded in ACTION 0026.
- An initial SQL filter used lowercase side/winner values and returned zero rows; the filter was corrected to the stored uppercase enum values, then the expected 1,421 records were retrieved and validated before analysis. No source data was changed.
- The approximately 50 reserved unrecorded matches were not accessed or used. No database writes, code changes, prediction-row changes, persistent analysis artifacts or production implementation occurred.

**Decision / interpretation:** the hero-identity-by-pick-slot signal beyond class is directionally robust across moderate L2 penalties and all three time folds. Very weak regularization (lambda=0.01) overfits and loses to M0. Removing map effects produces a small improvement in this sample, but map/calendar confounding prevents a strong conclusion. M3 remains provisional: improvement over M0 is not established by the earlier paired intervals, and no model is frozen or approved for deployment.

**M4–M6 ability-feature analysis (2026-11-26; read-only):**
- Re-read the current composition-analysis plan, hero progress log and the two approved ability JSON artifacts. The structured pilot/batch profiles cover 10 heroes: Lily May, Ravion, Odie, Himmel, Valka, Cecia, Granny Dahnie, Indris, Nerion and Solise. They contain 112 ability mechanics, 32 team functions and 20 directed interaction records (10 ally, 10 opponent). All 20 interaction records lack a populated `beneficiary_capability` field; source descriptions are paraphrased and patch labels remain unverified.
- Re-extracted the same 1,421 approved complete-order matches with six distinct heroes and complete per-side order. The three existing expanding-window folds produced 910 out-of-fold predictions (511/270, 781/366, 1,147/274 train/validation). No reserved unrecorded matches were accessed.
- Profile coverage is sparse: 691/1,421 matches have at least one profiled hero, 137 have at least two and 14 have three. Across 2,842 team instances, 771 have at least one profiled hero, 66 have at least two and five have three. Both sides have at least one profiled hero in only 80 matches; no match has at least two profiled heroes on both sides.
- **M4 — team-function composition:** added five per-team function-count differences (damage, support, control/disruption, durability, specialist) and known-profile coverage difference to M3, keeping lambda=0.1 and the same folds. Pooled OOF M4 log loss/Brier = 0.689887/0.248267 (accuracy 54.62%, AUC 0.5452), versus M3 0.687999/0.247389 (54.51%, 0.5539). M4 is worse on both primary metrics by +0.001887 log loss and +0.000877 Brier. In 10,000 paired bootstrap resamples, the M4-minus-M3 95% intervals were [-0.000231, 0.004126] for log loss and [-0.000147, 0.001959] for Brier; both include zero. M4 does not demonstrate incremental predictive value beyond M3.
- **M5 — directed ally interactions:** the 10 ally interaction records lack beneficiary-capability annotations. There are 36 observed directed same-team source/target co-occurrence combinations; the maximum is Ravion→Lily May with seven matches, four combinations reach five, and none reaches ten. Co-occurrence cannot establish that an interaction triggered or contributed to the result. No valid directed ally-effect estimate or M5 model was fitted.
- **M6 — directed opponent interactions:** 47 directed cross-side source/target co-occurrence combinations were observed; the maximum is Lily May→Solise with ten matches, five reach five, and one reaches ten. Current records lack opponent-vulnerability annotations and actual ability activation/target telemetry; dynamic target selectors and conditions cannot be verified from match-level picks. No M6 model was fitted.
- Two transient analysis issues were corrected before accepting results: a SQL pair-summary alias error, and an in-memory prototype that initially failed to reproduce M3 because of slot extraction/fold indexing. The corrected analysis reproduced M3 to the previously reported precision. No persistent analysis artifact was created.
- No Supabase writes, application/code changes, prediction-row changes, model freeze, production implementation, V4/hero JSON edits, existing indicator changes, Tier List/TOP Picks changes or `main` changes occurred.

**Decision / interpretation:** M4 is not supported as incremental predictive signal beyond M3 on the current sample. M5 and M6 are NO-GO for predictive interaction estimation with current coverage and evidence. Do not treat same-team or cross-team co-occurrence as proof of synergy, counter, trigger or causation. M3 remains provisional and is not frozen.

**M3 diagnostic analysis (2026-11-26; read-only):**
- Re-extracted and validated the same 1,421 approved complete-order matches, six distinct picks per match and 110 observed heroes; generated 910 out-of-fold predictions on the same expanding chronological folds (511/270, 781/366, 1,147/274 train/validation).
- Corrected an initial transient in-memory feature-indexing defect (the intercept shared an index with the first category); the corrected fit reproduced M0 and M3 to the previously reported precision. The faulty prototype output was discarded; no source data was changed.
- M3 fold log loss/Brier/accuracy: fold 1, 0.688672/0.247710/54.07%; fold 2, 0.690504/0.248615/54.37%; fold 3, 0.683992/0.245435/55.11%. Pooled metrics remain 0.687999/0.247389 and 54.51% accuracy.
- Mean predicted Blue win probability was 55.69% against an observed 53.63% Blue win rate (calibration-in-the-large +2.06 percentage points). M3 overpredicted Blue in the first two validation folds and underpredicted in the third. 84.5% of predictions fell between 0.40 and 0.60; 15.5% were at least 0.60, only two exceeded 0.70, and none exceeded 0.80.
- Slot-permutation diagnostics (300 permutations per global slot per fold) showed small, non-uniform model reliance; Blue pick 3 had no consistent positive contribution. This measures model reliance under permutation, not causal contribution or a universal hero ranking.
- Interpretation: M3 is reproducible but has weak out-of-fold discrimination and time-varying calibration. It may support experimental complete-draft evaluation, but is not yet suitable for next-pick recommendations or a reliable hero ranking. Earlier paired intervals still do not establish a conclusive improvement over M0.
- The approximately 50 reserved unrecorded matches were not accessed or used. No Supabase writes, code changes, prediction-row changes, persistent analysis artifacts, model freeze or production implementation occurred.

**M3 practical decision-value analysis (2026-11-27; read-only):**
- Re-extracted and validated the same 1,421 approved complete-order matches and six distinct picks; reconstructed global slots Blue 1, Red 1, Red 2, Blue 2, Blue 3, Red 3; reproduced the 910 OOF predictions across the established folds (511/270, 781/366, 1,147/274 train/validation). The fixed M3 specification and lambda=0.1 were unchanged; no tuning was performed. Optimizer runs reached the 1,000-iteration cap; maximum gradient residuals were approximately 2.40e-7, 1.03e-6 and 2.36e-6. This was a consistency check against established metrics, not a claim that every fit met the strict 1e-7 tolerance.
- Prediction probabilities ranged from 0.40256 to 0.71526; p10 0.50331, median 0.55372 and p90 0.61777. 84.51% of predictions were between 0.40 and 0.60.
- At a 0.50 threshold, M3 selected Blue in 830/910 cases (91.21%; 54.46% accuracy) and Red in 80/910 (8.79%; 55.0% accuracy). At stricter thresholds, Red selections became extremely rare: 19 at p<=0.475, four at p<=0.45, one at p<=0.425, and none at p<=0.40. Blue accuracy at thresholds from 0.525 to 0.65 ranged from 56.03% to 58.88%, but these calls are strongly Blue-skewed and are not evidence of useful two-sided selection.
- On the subset with |p-0.5|>=0.02 (n=753), M3 log loss/Brier were 0.686713/0.246738 versus M0 0.688023/0.247438, a small improvement. At |p-0.5|>=0.05 (n=488), M3 was worse: 0.683120/0.244920 versus M0 0.679029/0.242965. At |p-0.5|>=0.10 (n=141), M3 was also worse: 0.697326/0.251793 versus M0 0.686301/0.246581. More extreme subsets were small and also did not support a reliable confidence gate.
- Confidence bins were non-monotonic. For |p-0.5| bands 0.00–0.02, 0.02–0.05, 0.05–0.10, 0.10–0.15, 0.15–0.20 and 0.20–0.30, sample sizes were 157, 265, 347, 113, 26 and 2; observed Blue win rates were 45.22%, 48.68%, 60.23%, 57.52%, 46.15% and 100%, respectively. The final two bins are too small for inference. Probability deciles were likewise non-monotonic; the top decile averaged p=0.6426 against a 54.95% observed Blue win rate.
- Interpretation: M3's small pooled probabilistic advantage does not translate into robust confidence gating. Thresholded accuracy is often comparable to the always-Blue direction because M3 predicts Blue in 91.21% of cases. Higher-confidence subsets do not consistently improve proper scores over M0. M3 is not suitable as a next-pick recommender, reliable hero ranking or strong draft-selection filter. Keep it provisional; do not freeze, recalibrate or deploy it.
- The approximately 50 reserved unrecorded matches were not accessed, entered or used. No Supabase writes, schema changes, code changes, prediction-row changes, persistent analysis artifacts or production implementation occurred.

**Complete-order exclusion sensitivity check (2026-11-27; read-only):**
- Grouped approved match metadata and per-match hero rows. Of 1,425 approved matches, 1,421 have complete draft-order flags for both sides; four have `blue_draft_known=false` and `red_draft_known=false`. All four still contain six distinct hero picks.
- The four incomplete-order matches comprise two Blue wins and two Red wins. They were played Nov 14–17, 2026: three on Top Defender and one on Siegebreaker. They belong to an earlier calendar/map segment than the 910-match OOF validation period.
- Blue win rate is 782/1,421 = 55.03% in the complete-order sample and 784/1,425 = 55.02% when the four incomplete-order matches are included. The difference is approximately -0.01 percentage points (all-match rate minus complete-order rate), effectively negligible for the side baseline.
- Interpretation: excluding these four matches does not materially shift the overall Blue/Red outcome balance. Their unknown pick order still prevents valid reconstruction of their six global draft slots, so this check does not quantify their effect on hero-by-slot coefficients or M3 predictions. Their early dates and concentration on two maps remain a data-coverage limitation.
- Scope: read-only SELECT only. No Supabase writes, model refit, code changes, prediction-row changes, reserved independent test-set access or persistent analysis artifacts. The approximately 50 reserved unrecorded matches remain untouched.

**Next single action:** stop category-level Phantimal effect estimation on this dataset because map/time overlap is insufficient. Continue only with a read-only audit of other already-recorded data limitations or model validity questions that do not reuse the unsupported category-by-map/time comparison. Keep the approximately 50 unrecorded matches reserved. Do not tune, freeze, recalibrate, deploy or implement production changes without separate authorization.

**Current restart point — real-data relationship analyzer (2026-11-30; ACTION 0041):**
- ACTION 0040's standalone offline analyzer was run against the user's approved-match JSON export. Export integrity: 1,425 matches, 8,550 picks, 110 heroes and five themes; 1,421 approved complete-order six-distinct-hero matches included; four unknown-order matches excluded.
- The ridge-logistic association model converged with 1,201 features in 3,170 iterations (maximum gradient residual 1.965e-06). In-sample log loss was 0.450455; this is a fit diagnostic, not validation or evidence of predictive generalization.
- Map summaries by `theme_id`: Fierce Duel 55.8% Blue wins (n=414), Siegebreaker 60.53% (n=190), Tactical Grounds 51.81% (n=496), Top Defender 52.91% (n=206), Tranquil Grounds 60.87% (n=115). Treat as observational map associations; map rotation/time and draft composition can confound. Do not infer maps from `played_at`.
- 110 hero profiles were produced (89 heroes with at least 30 appearances). Raw win rates and adjusted coefficients are exploratory associations, not a hero strength ranking.
- Ally analysis: 3,563 unique pairs, maximum support 13 matches; 73 pairs have support at least 8, all below 20 and therefore weak. Pair effects are symmetric and do not identify which ally benefits more.
- Opponent analysis: 4,209 unique directed matchups, maximum support 16; 256 have support at least 8, all below 20 and therefore weak. These are not validated counters.
- The report also contains 359 hero-map and 398 hero-slot effects. Neither establishes causality.
- No ability-mechanic data was merged. Match records cannot reveal positioning, actual skill activation, target selection or battle sequence. No causal synergy/counter claim or predictive validation is supported.
- The reserved approximately 50-match independent test set was not accessed, entered or used. No Supabase write, production code, existing indicator, Tier List, TOP Picks or `main` change occurred. The JSON report remains a local artifact at `/mnt/data/showdown-match-analysis-report.json`, not a repository commit.
- **Next single action:** continue from the user's requested interpretation of these empirical associations, keeping kit-derived hypotheses separate from match-outcome evidence; do not tune, deploy or use the reserved test set without separate approval.


## 11. Initial audit log

### ACTION 0001 — Audit history and current repository state
- Started: 2026-11-25
- Task / phase: context recovery / repository audit
- Status: COMPLETED
- Purpose: distinguish historical hero-data work, the actual new composition-analysis target, and existing indicators before creating a durable handoff.
- Exact target: uploaded `afk.txt`; repository `ShifterAFK/smackdown-tracker`, branch `development`.
- Inputs / prior state: audited development HEAD `68eb9ea7e6b073dcb0eec8069ad3dc1af8cad210`.
- Operation: read the supplied history; fetched the hero knowledge progress log, composition-analysis plan, consolidated V4 audit/index/validation, existing indicator roadmap, README, repository tree and branch metadata.
- Result: confirmed the distinct workstreams and the V4 data limitations recorded above. The composition-analysis plan is planning only. No application code, Supabase data/schema, or existing indicator was changed during this audit.
- Evidence:
  - `docs/HERO_KNOWLEDGE_PROGRESS.md`
  - `docs/HERO_KNOWLEDGE_AND_COMPOSITION_ANALYSIS_PLAN.md`
  - `docs/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_AUDIT.md`
  - `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN.json`
  - `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_VALIDATION.json`
  - `docs/NEW_DRAFT_INDICATOR_ROADMAP.md`
  - development HEAD: `68eb9ea7e6b073dcb0eec8069ad3dc1af8cad210`
- Decision: this handoff is the first document to read after context loss; it does not mark the proposed composition analysis as implemented.
- Next single action: reconcile the remaining history and artifacts for the action-based composition analysis before starting any new implementation.


## 12. Reconciliation and clarified design intent — 2026-11-25

### ACTION 0002 — Reconcile historical work and clarify ability-interaction tags
- Started: 2026-11-25
- Task / phase: new ability-based composition analysis / context reconciliation
- Status: COMPLETED
- Purpose: prevent repetition of completed hero-knowledge work and record the user's intended meaning of ability tags before designing the representation.
- Exact target: uploaded `afk.txt`; repository `ShifterAFK/smackdown-tracker`, branch `development`; hero-knowledge and composition-analysis documents; match-prediction capture documentation; relevant commit history.
- Inputs / prior state: development handoff commit `c5171f5ac3499755f4706ae9f29cd35947279735`; handoff blob SHA `443ca727a4a860c0889261f577384db493469659`.
- Operation: reconciled the historical record and current repository artifacts; reviewed the documented match-capture fields and existing class-partner experiment; recorded the user's clarification of ability-tag intent.
- Result:
  - Hero knowledge extraction, normalization and V4 consolidation already exist; do not repeat them.
  - The historical hero × partner-class experiment belongs to the old Match Indicator, not the new ability-based model. Its recorded results were 620/1055 walk-forward matches with the interaction versus 619/1055 without it, and 192/317 holdout versus 191/317 without it. This marginal class-based result is not evidence that an ability-interaction model exists.
  - The documented match-prediction capture stores lineups/picks, pick order, side, map, event, timestamp and outcome; it does not document ability activations or ordered combat events. Do not describe the current capture pipeline as actual action telemetry.
  - No implemented ability-interaction composition model, validated formula or dedicated implementation was found in the audited repository materials.
  - V4 remains a paraphrased, unverified dry run, not a fully patch-verified source of ability facts.
- User-approved design clarification (intent, not yet validated game-data facts):
  - Ability tags are intended to help determine how a hero works with allies and how the hero can interfere with or counter opponents. They must therefore describe interaction value, not merely broad ability categories or the hero's official class.
  - Record the ability's own function/effect separately from ally-enabling or ally-amplifying interactions and from opponent-disruption/counter interactions. Preserve conditions and targets; do not infer a synergy or counter solely from a class label.
  - Lily May + Ravion is the motivating example: although both are Rogues, the user's interpretation is that Lily May brings utility through an ultimate that interferes with the opponent, while Ravion buffs allies and also contributes damage. The duo may therefore need a stronger damage source (the user named Odie or Himmel) to convert those effects into sufficient team damage.
  - Valka is the counterexample to class-based assumptions: despite being a Warrior, the user's assessment is that her kit is more oriented toward surviving than supplying the damage the composition needs.
  - These hero-specific statements are user-provided gameplay hypotheses to check against the existing ability evidence and match data. They are not verified source facts, established synergy/counter rules, or permission to hard-code bonuses.
- Decision: the next schema proposal must represent ability function, ally interaction/enabling, and opponent disruption/counter as distinguishable concepts. A hero may cover several functions; official class remains metadata only. The final taxonomy, formula and weights remain unapproved.
- Scope protection: no application code, Supabase data/schema, migrations, existing indicators or `main` branch were changed by this action.
- Next single action: prepare the ability-to-function representation proposal from the existing V4 evidence and assess whether it supports the three distinctions above. Do not repeat extraction or normalization.


## 13. Approved three-layer ability model — 2026-11-25

### ACTION 0003 — Record approved ability-analysis model
- Started: 2026-11-25 17:48 CET
- Task / phase: new ability-based composition analysis / approved conceptual model
- Status: COMPLETED
- Purpose: preserve the user's approved model and concrete gameplay motivation so future sessions do not have to reconstruct the decision from chat history.
- Exact target: `docs/AI_SESSION_HANDOFF.md`, repository `ShifterAFK/smackdown-tracker`, branch `development`.
- Inputs / prior state: development commit `30c05bf1d28b1b4c3e97d11922ca22754012a922`; file blob SHA `050be062815f5eb31a6269f20f8a58a7db13206c`.
- Operation: documented the approved three-layer representation, its interpretation rules, the motivating hero examples and the next restart point.
- Result: the user approved the conceptual separation below. This approval concerns the model's structure, not a finalized vocabulary, full schema, scoring formula or implementation.
- **APPROVED conceptual model — three distinct layers:**
  1. **Ability effect / mechanic:** what the individual ability actually does. Preserve source-supported mechanics such as damage, interruption, energy drain, buff, debuff, healing, shielding, control, summon, mark, execute; also preserve ability type, target, trigger, conditions, duration, range, cooldown and restrictions when the source provides them. Do not infer missing facts.
  2. **Team function:** what capability the ability/hero contributes to the composition, potentially in several dimensions at once (for example damage, utility/disruption, ally support, durability/protection, control). A hero is not forced into one exclusive role. Official class remains metadata and must not determine function by itself.
  3. **Interactions:** how an effect relates to other units:
     - **Ally interaction:** enables, amplifies, protects, sustains or otherwise creates an opportunity for an ally to benefit.
     - **Opponent interaction:** disrupts, weakens, interrupts, controls, denies or conditionally counters an opponent.
     - Each relation must retain its target and conditions. Do not claim a concrete synergy/counter merely because two heroes share a class or appear together.
- **User-provided motivating hypotheses — not yet verified source facts or established match rules:**
  - **Lily May + Ravion:** both are Rogues, but the user's interpretation is that Lily May's ultimate brings utility by interfering with the opponent, while Ravion strengthens allies and also contributes damage. The duo may lack sufficient damage without a stronger damage source.
  - **Odie or Himmel:** named by the user as possible damage sources that could complement the duo. Whether either actually improves the composition, and under which conditions, remains to be tested rather than hard-coded.
  - **Valka:** the user's counterexample to class-based role assumptions; despite being a Warrior, her kit is perceived as more survival-oriented than as the damage source this composition needs. Verify the exact ability mechanics separately from this composition-level assessment.
- Interpretation rules:
  - Keep source-described mechanics, derived team-function labels and composition-level hypotheses separately identifiable.
  - Preserve provenance, patch/version, confidence and unknown values. V4 is a paraphrased, unverified dry run and must not be treated as patch-verified facts or imported.
  - A documented ability capability is not proof that the ability activated in a particular match. The currently documented capture pipeline does not record ordered ability activations.
  - Descriptive coverage, predictive value and explanatory hypotheses remain separate evaluation questions.
- **Still OPEN / not approved:** final controlled vocabulary beyond the approved candidate labels; interaction matching/evaluation rules; any numerical synergy/counter bonus; indicator formula and weights; predictive thresholds; UI or implementation.
- Scope protection: this documentation decision does not authorize changes to application code, existing indicators, Tier List, TOP Picks, Supabase, migrations or `main`.
- Next single action: define the concrete field schema and tagging rules for the three approved layers using existing V4 evidence, and record which distinctions V4 can and cannot support without repeating extraction or normalization.


## 14. Approved ability schema and tagging rules — 2026-11-25

### ACTION 0004 — Record approved detailed schema and tagging rules
- Started: 2026-11-25
- Task / phase: new ability-based composition analysis / detailed schema definition
- Status: COMPLETED
- Purpose: record the user's approval of the concrete representation for the three-layer ability model.
- Exact target: `docs/AI_SESSION_HANDOFF.md`, repository `ShifterAFK/smackdown-tracker`, branch `development`.
- Inputs / prior state: current handoff blob SHA `32fd68031c8261914eb4dd72565ad9fb23ac0f77`.
- Operation: documented the approved ability-mechanics, team-function and interaction fields, plus evidence and tagging rules. No application or database implementation was performed.
- Result: the user approved the proposed detailed schema and tagging rules. The approval is for the descriptive data model and its tagging discipline; it does not approve scoring, prediction thresholds, hard-coded synergies, UI or implementation.
- **APPROVED — Layer 1: ability effect / mechanic**
  - Each record is anchored to a specific `hero_id` and `ability_key`; retain `ability_type`.
  - Represent mechanics as atomic codes (candidate examples include `damage`, `interrupt`, `energy_drain`, `buff`, `debuff`, `healing`, `shielding`, `control`, `summon`, `mark`, and `execute`). Do not collapse distinct effects into a single broad label.
  - Preserve the supported target side and target selector, trigger, conditions, duration, range, cooldown and restrictions. Leave unavailable attributes unknown rather than guessing.
  - Keep source evidence/provenance attached to the ability and to the claims derived from it.
- **APPROVED — Layer 2: team function**
  - Allow multiple function labels for the same ability or hero; never force a single exclusive role.
  - Candidate function groups: `damage` (including burst, sustained, area, single-target, execute and DoT); `support` (ally buffs, energy support, healing and shielding); `control_disruption` (interruption, silence, stun, knockdown, displacement and debuff); `durability` (protection, damage reduction, self-sustain and survival); and `specialist` (summon interaction, mark/focus, anti-heal, anti-shield and conditional counter).
  - A function label must identify the underlying mechanic(s) that justify it. Treat function labels as derived interpretation, not as a verbatim source fact; retain rationale and supporting evidence references.
  - Official class remains metadata and is not sufficient evidence for a team-function label.
- **APPROVED — Layer 3: interactions**
  - Each interaction records `direction` (`ally` or `opponent`), `interaction_type`, `target_selector`, `trigger`, `conditions`, and `effect_mechanics`; record `beneficiary_capability` when the evidence supports it.
  - Ally interactions describe enabling, amplifying, protecting, sustaining or creating an opportunity for an ally.
  - Opponent interactions describe disrupting, weakening, interrupting, controlling, denying or conditionally countering an opponent.
  - Keep target and conditions explicit. Store generic capability relationships, not hard-coded named hero pairs such as Lily May + Odie. Any composition-level pairing evaluation is a later analysis step.
- **APPROVED — evidence and tagging discipline**
  1. Every mechanic is tied to a specific ability, not merely to the hero.
  2. Every derived function label points to one or more supporting mechanics and evidence references.
  3. Every interaction retains direction, target and applicable conditions.
  4. Missing or unverified information is `unknown`, not a negative claim or an empty-effect assertion.
  5. Preserve original Stargazer tags and their qualifiers as a separate source layer; do not silently replace or reinterpret them as the new function labels.
  6. Keep source facts, derived interpretations and composition hypotheses distinguishable, with explicit status.
  7. Retain source/provenance, patch/version, observation date and verification/confidence status. V4 descriptions remain paraphrased and patch-unverified; do not promote them to verified facts or import them.
  8. Do not infer synergy or counter solely from class labels or co-occurrence in a lineup.
- **Candidate labels are not a claim that V4 already supports them.** Populate only what the available evidence supports; preserve unknowns and record coverage gaps. Where the source provides no value for an attribute, do not manufacture one.
- **Still OPEN / not approved:** final matching/evaluation rules between interactions; numerical synergy/counter bonuses; indicator formula and weights; predictive thresholds; UI and application/database implementation.
- Scope protection: no application code, existing indicators, Tier List, TOP Picks, Supabase, migrations or `main` branch were changed by this action.
- Next single action: see ACTION 0005 / section 15 for the completed V4 field-coverage and gap assessment.


## 15. V4 schema coverage and gap assessment — 2026-11-25

### ACTION 0005 — Map approved schema against V4 data
- Started: 2026-11-25
- Task / phase: new ability-based composition analysis / V4 schema coverage assessment
- Status: COMPLETED
- Purpose: establish which approved fields can be mapped from the existing V4 dry-run structure and identify gaps without repeating extraction or normalization.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; four V4 JSON shards and their shared source manifest.
- Inputs / prior state:
  - `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_V4_PART_01.json` — blob SHA `3ef446a8311bd5315d8a535c88e2c3037ef2d94d`
  - `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_V4_PART_02.json` — blob SHA `9fd97e95f6020d333a0d7f31336d9e48ee5ef640`
  - `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_V4_PART_03.json` — blob SHA `74f4c14cb8171a6a1f07bb782cb0d39936e9ca59`
  - `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_V4_PART_04.json` — blob SHA `122cfba6a4953e2dfa043e054d3bbe8f54c5a072`
  - Shared manifest: `docs/data/HERO_KNOWLEDGE_SOURCE_MANIFEST.json` — blob SHA `2de9cbb5cda90370c6cabf9f43af6761aa86ebe6`
- Operation: inspected all four existing V4 shards and the source manifest; counted field coverage and section types; compared the available fields with the approved three-layer schema; reviewed the five motivating hero profiles. No extraction, normalization, application-code change, database operation or import was performed.
- Result — dataset shape:
  - 131 heroes and 1,032 logical sections across the four shards (part counts: 33/255, 33/261, 33/262 and 32/254 heroes/sections respectively).
  - All shards declare `dataset_status: consolidated_dry_run_not_for_import`.
  - Every section has `ability_key`, `section_type`, `description_kind`, `description_summary`, `tag_status`, `tag_observations`, `source_evidence`, `order_observations` and `source_ability_keys` (1,032/1,032 each). `source_labels` is present in 969/1,032 sections.
  - `description_raw` is absent in all 1,032 sections. All descriptions are paraphrased summaries: 1,024 from extraction batches and 8 from indexed primary sources.
  - `tags` are present in 301/1,032 sections; all 301 have `tag_status: consistent_explicit_capture`. The remaining 731 sections are unknown. No non-empty `tag_variants` were found.
  - Section types: `base_skill` 250; `enhance_force` 128; `exclusive_equipment` 129; `hero_focus` 128; `rivalry_mode` 129; `season_charm` 130; `ultimate` 130; `targeting_rule` 7; `source_section_group` 1. The seven `targeting_rule` and one `source_section_group` records are auxiliary sections and must not be automatically treated as abilities or assigned an `ability_type`.
- Result — mapping to the approved schema:
  - `hero_id` and `ability_key`: available.
  - `ability_type`: only partially mappable through `section_type`; auxiliary sections must first be separated, and the distinct nonstandard section types must be retained rather than flattened.
  - Ability description: available only as paraphrased `description_summary`, not raw source text.
  - Atomic mechanics: no dedicated structured field.
  - `target_side`, `target_selector`, `trigger`, `conditions`, `duration`, `range`, `cooldown` and `restrictions`: no dedicated structured fields. Some details may be mentioned in summaries but are not normalized into fields.
  - Team-function labels and their mechanic/rationale links: absent.
  - Ally/opponent interaction records and their target/condition fields: absent.
  - Evidence/provenance: `source_evidence` exists for all 1,032 sections, with source/capture metadata such as `source_name`, `source_url`, `source_document`, `capture_batch` and `evidence_kind`.
  - Patch/version and claim confidence: not established. The manifest has `generated_at: 2026-11-25` and `retrieved_at` for all 131 heroes, but `source_patch_label` and `source_updated_at` are absent for all 131; it explicitly records no established source patch/version. No confidence value is recorded per claim.
- Result — five motivating profiles (sections / explicit consistent tags / unknown tags / paraphrased summaries / raw descriptions):
  - Lily May: 8 / 0 / 8 / 8 / 0.
  - Ravion: 9 / 3 / 6 / 9 / 0.
  - Odie: 8 / 2 / 6 / 8 / 0.
  - Himmel: 8 / 1 / 7 / 8 / 0.
  - Valka: 7 / 1 / 6 / 7 / 0.
  - All five have `source_patch_label: null`, `source_updated_at: null`, `retrieved_at: 2026-11-25` and `source_page_record_status: first_pass_captured`; review remains pending patch verification. Valka also has direct-page-fetch verification pending. Their descriptions are paraphrases, not raw source text.
- Decision / interpretation:
  - V4 is usable as a structural index and a starting point for targeted source verification, but it is not sufficient to populate the three approved layers automatically.
  - Preserve existing Stargazer tags as a separate layer. Do not infer new mechanics, team functions or interactions from paraphrased summaries without source verification.
  - Populate the new fields only from verified source evidence; otherwise retain `unknown`.
  - V4 remains `consolidated_dry_run_not_for_import`; do not import it into Supabase.
  - The coverage assessment does not approve interaction-evaluation rules, numerical synergy/counter values, an indicator formula, weights, predictive thresholds, UI or implementation.
- Scope protection: no application code, existing indicators, Tier List, TOP Picks, Supabase, migrations or `main` branch were changed.
- Next single action: prepare a bounded source-verification pilot proposal for selected heroes, using existing V4 records as an index; do not start the pilot, repeat extraction/normalization, or import data until separately authorized.


## 16. Bounded source-verification pilot — 2026-11-25

### ACTION 0006 — Cross-check five hero profiles against available current references
- Started: 2026-11-25
- Task / phase: new ability-based composition analysis / bounded source-verification pilot
- Status: COMPLETED WITH GAPS
- Purpose: test whether the approved three-layer model can be populated from externally corroborated ability descriptions for the five agreed profiles, using V4 only as an index.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; V4 shards for `lily-may`, `ravion`, `odie`, `himmel`, `valka`; external AFK Stargazer, AFK.global, Prydwen and Gacha.gg references.
- Inputs / prior state:
  - development HEAD: `1a8ec10c94b028b95f4e67d60572d8918ec84de3`
  - V4 part 02: `9fd97e95f6020d333a0d7f31336d9e48ee5ef640` (Lily May, Himmel)
  - V4 part 03: `74f4c14cb8171a6a1f07bb782cb0d39936e9ca59` (Ravion, Odie)
  - V4 part 04: `122cfba6a4953e2dfa043e054d3bbe8f54c5a072` (Valka)
  - source manifest: `2de9cbb5cda90370c6cabf9f43af6761aa86ebe6`
- Operation:
  - Re-read the five profiles in the existing V4 shards and their source manifest entries; did not repeat extraction or normalization.
  - Attempted direct retrieval of all five AFK Stargazer URLs. Each returned a cache miss, so no direct page text was obtained.
  - Cross-checked the accessible indexed AFK.global and Prydwen hero pages; used Gacha.gg as an additional secondary reference for Himmel.
  - Reviewed the public AFK Journey 1.8.2 patch notes and the 1.8.3 preview announcement for patch context.
  - Compared each of the 40 existing V4 sections with the accessible external references and assigned an explicit supported/unverified status.
- Result — coverage:
  - Lily May: 6/8 supported; `rivalry_mode` and `season_charm` remain unverified.
  - Ravion: 7/9 supported; `season_charm` and `targeting_rule-rearmost-ally-targeting-order` remain unverified.
  - Odie: 7/8 supported; `season_charm` remains unverified.
  - Himmel: 6/8 supported; `rivalry_mode` and `season_charm` remain unverified.
  - Valka: 6/7 supported; `season_charm` remains unverified.
  - Total: 32/40 section summaries corroborated by the reviewed secondary references; 8/40 remain unverified. The Ravion `targeting_rule` is auxiliary and must not be treated as an ability.
- Result — source and patch limitations:
  - Direct AFK Stargazer retrieval failed with cache misses for all five hero URLs.
  - AFK.global profile references were available for Lily May, Ravion, Odie and Valka; Prydwen references were available for all five. Himmel was additionally cross-checked against Gacha.gg.
  - Prydwen profile pages reviewed identify 2026-07-30 as their last-updated date. AFK.global pages were indexed during this review but did not expose a per-hero source patch label or reliable per-page update timestamp in the retrieved content.
  - The public patch-note reference reviewed identifies version 1.8.2 (2026-10-28); the 1.8.3 announcement dated 2026-11-19 is a preview and gives no release date. The reviewed 1.8.2 notes do not list ability changes for these five heroes, but this does not establish that every ability description is patch-verified.
  - V4 `season_charm` records were not silently mapped to current AFK.global `season skill` entries. Odie's `Arcane Barrage` and Valka's `Soul-lifting Touch` are kept distinct from V4 Season Charm records.
- Result — model feasibility examples:
  - Lily May: `interrupt`, `energy_drain`, `damage` support `control_disruption` and `damage`; opponent interaction is the conditional interruption/energy denial of a non-summoned enemy Ultimate, with the boss restriction retained.
  - Ravion: Objective completion by two rearmost allies enables Energy recovery and an ATK buff; the later Mortal Ace adds opponent debuff, damage and knockdown. Ally and opponent relations remain separate.
  - Odie: Dart Poison, stacking poison amplification and Heart Crusher support sustained damage and conditional execute; the target and poison conditions remain explicit.
  - Himmel: Hero Party has class/adjacency conditions and combines ally stat buffs, a shared shield and healing; Heroic Dash and Heroic Slash retain their own damage/control effects.
  - Valka: Spectral Bulwark provides self-protection and an ally ATK SPD buff; Panic gates the opponent control/damage sequence, while the Ultimate also supports self-healing.
  - These are ability-level capability mappings, not named-hero synergy claims or measured match outcomes.
- Decision / interpretation:
  - The approved three-layer model can represent the externally corroborated mechanics, derived team functions and ally/opponent interactions without forcing one role per hero.
  - The pilot is complete as a bounded cross-check with explicit gaps; it is not a full primary-source or patch-verification pass.
  - Keep all 8 unresolved sections unknown. Do not infer missing mechanics from V4 paraphrases or from class/co-occurrence.
  - Preserve the one auxiliary targeting rule separately from ability records.
  - V4 remains `consolidated_dry_run_not_for_import`; no import is authorized.
- External references reviewed:
  - AFK.global hero profiles: `https://www.afk.global/afk-journey/characters/lily-may`, `https://www.afk.global/afk-journey/characters/ravion`, `https://www.afk.global/afk-journey/characters/odie`, `https://www.afk.global/afk-journey/characters/valka`.
  - Prydwen hero profiles: `https://www.prydwen.gg/afk-journey/characters/lily-may`, `https://www.prydwen.gg/afk-journey/characters/ravion`, `https://www.prydwen.gg/afk-journey/characters/odie`, `https://www.prydwen.gg/afk-journey/characters/himmel`, `https://www.prydwen.gg/afk-journey/characters/valka`.
  - Himmel additional reference: `https://www.gacha.gg/afk-journey/characters/himmel`.
  - Patch context: `https://www.afk.global/afk-journey/patch-notes/1-8-2` and `https://www.afk.global/afk-journey/news`.
- Scope protection: no V4 shard, manifest, application code, existing indicator, Tier List, TOP Picks, Supabase schema/data, migration or `main` branch was changed. No automated test or in-game visual verification was performed.
- Next single action: request authorization before any second evidence pass beyond this completed five-hero pilot.
## 17. Second bounded source-verification pass and scope decision — 2026-11-25

### ACTION 0007 — Resolve the eight indexed-source gaps and close patch research
- Started: 2026-11-25
- Task / phase: ability-based composition analysis / second bounded source-verification pass
- Status: COMPLETED; patch research closed by user decision
- Exact target: the same five pilot heroes only — Lily May, Ravion, Odie, Himmel and Valka — and the eight sections left unresolved by ACTION 0006. No roster expansion.
- Operation:
  - Reviewed the Fandom hero skill pages and confirmed that they contain skill-description sections, while the wiki itself warns that skill descriptions are still being updated. Fandom was treated as supplementary, not as the sole completeness/currentness authority.
  - Reviewed indexed AFK Stargazer skill-page content for the five heroes. Indexed results supplied evidence for all eight previously unresolved sections.
  - Inspected Stargazer's public repository architecture. The public repository obtains skill text from an external, commit-pinned data pack; the pinned data-pack commit does not expose a verified game-patch mapping.
  - Reviewed AFK.global Magic Charm and hero-profile references to preserve the distinction between Season Charm and Season Skill.
- Result — eight previously unresolved sections:
  - Lily May: Rivalry Mode and Season Charm have indexed Stargazer evidence.
  - Ravion: Season Charm and the auxiliary rearmost-ally targeting rule have indexed Stargazer evidence.
  - Odie: Season Charm has indexed Stargazer evidence.
  - Himmel: Rivalry Mode and Season Charm have indexed Stargazer evidence.
  - Valka: Season Charm has indexed Stargazer evidence.
  - Total: indexed Stargazer evidence located for all 8/8 sections. Direct retrieval of the Stargazer pages still returned cache misses; indexed evidence is not represented as a successful direct-page fetch.
- User decision / project scope:
  - Do not conduct further patch/version research or seek a per-hero patch mapping.
  - For this task, accept the available current hero-skill descriptions as sufficiently up to date; do not block progress on patch metadata.
  - Season Charm has no relevance to the mode in scope and is excluded from the model. Keep it separate from Season Skill; do not treat either category as a substitute for the other.
  - Retain the two Rivalry Mode records as indexed supporting skill evidence. Retain Ravion's targeting rule as auxiliary evidence, not as a standalone ability.
- Limitations:
  - Indexed source evidence does not establish a source patch label. This is intentionally not an active investigation item following the user's decision.
  - Fandom's skill pages may be incomplete or still updating; they are supplementary.
  - No claim of in-game verification is made.
- Scope protection:
  - No V4 shard, source manifest, application code, existing indicator, Tier List, TOP Picks, Supabase schema/data, migration or `main` branch was changed.
  - No import was performed or authorized.
- Next single action: continue the approved ability-based composition-analysis work using the available hero-skill descriptions, with Season Charm excluded. Reopen patch research only if the user explicitly changes this decision.

## 18. Five-hero ability composition pilot and handoff process correction — 2026-11-25

### ACTION 0008 — Reconcile the five-hero pilot artifact and development state
- Started: 2026-11-25
- Task / phase: ability-based composition analysis / state reconciliation
- Status: COMPLETED
- Purpose: verify the pilot artifact and its commit history before correcting the stale restart point in this handoff.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; `docs/data/HERO_COMPOSITION_ABILITY_PILOT_5_HEROES.json`.
- Inputs / prior state:
  - development HEAD: `6578abae02538cf873849a2b24f479e7a7599141`
  - prior handoff blob SHA: `5bbd0d1c2fe63713c25bfb969e12ad47a9e09242`
  - pilot blob SHA: `66e4aed61d5904d904c76cd2471c56e75dc71071`
- Operation: checked the `development` branch ref; inspected the two pilot commits; fetched and parsed the pilot JSON; checked mechanic, function and interaction references and the approved scope constraints.
- Result:
  - `development` HEAD is `6578abae02538cf873849a2b24f479e7a7599141`.
  - Commit `41e6a87369a805690fb9c9ba3912a392d1cbfcf3` added the pilot JSON (1,489 insertions); commit `6578abae02538cf873849a2b24f479e7a7599141` corrected/extended that same file (215 additions, 10 deletions). The second commit is the current branch HEAD.
  - The pilot contains 43 mechanics, 15 team functions, 10 interactions and 6 unmodeled sections for Lily May, Ravion, Odie, Himmel and Valka.
  - Validation passed: every mechanic has a hero/ability anchor and source evidence; all team-function and interaction mechanic references resolve; Season Charm mechanics are absent; formation and ability-activation prediction are explicitly unsupported.
  - During the check, the first limitation assertion looked under `constraints`; inspection showed the actual JSON key is `analysis_constraints`. The assertion was corrected and all six validation checks passed. This was a check-path error, not a pilot-data defect.
- Evidence: pilot file at `docs/data/HERO_COMPOSITION_ABILITY_PILOT_5_HEROES.json`; commits `41e6a87369a805690fb9c9ba3912a392d1cbfcf3` and `6578abae02538cf873849a2b24f479e7a7599141`.
- Decision: the pilot is a completed descriptive data artifact, not an implemented application indicator. No app, Supabase, `main`, Tier List or TOP Picks change is included.
- Next single action: update this handoff with the verified pilot state, approved prediction limitations and the mandatory per-interaction update rule.

### ACTION 0009 — Update this handoff after the pilot and process decision
- Started: 2026-11-25
- Task / phase: ability-based composition analysis / handoff maintenance
- Status: COMPLETED
- Purpose: make the operational restart document reflect the latest confirmed project state and prevent future project interactions from leaving it stale.
- Exact target: `docs/AI_SESSION_HANDOFF.md`, repository `ShifterAFK/smackdown-tracker`, branch `development`.
- Inputs / prior state: development HEAD `6578abae02538cf873849a2b24f479e7a7599141`; handoff blob SHA `5bbd0d1c2fe63713c25bfb969e12ad47a9e09242`.
- Operation:
  - Updated the top-level current-state summary and the section 10 restart point to reflect the completed five-hero pilot.
  - Recorded the explicit limits on formation prediction, ability-activation prediction and actual match-effect observation.
  - Added a mandatory rule requiring a Handoff update after every project-relevant user interaction, including discussion-only turns and decisions that cause no repository change.
  - Preserved the existing action history and appended ACTION 0008 and ACTION 0009.
- Result: the Handoff now identifies the pilot artifact, its measured counts, validation status, approved limitations, unchanged areas and the correct next step (await the user's next instruction).
- Evidence: this file, `docs/AI_SESSION_HANDOFF.md`; resulting GitHub contents commit is the commit created by this update.
- Decision: future project responses must leave this file current before the response ends. A discussion-only interaction must also be logged; a tool operation must be logged with its actual result.
- Next single action: await the user's review or next explicit instruction. No additional project work is authorized by this documentation update.

## 19. Pilot review decision pending — 2026-11-25

### ACTION 0010 — Clarify the pending user decision after the five-hero pilot
- Started: 2026-11-25
- Task / phase: ability-based composition analysis / pilot review
- Status: AWAITING USER DECISION
- Purpose: clarify the exact point at which the work paused and the decision required to resume.
- User asked where the project stopped and what decision is needed.
- Confirmed state: the five-hero descriptive pilot is complete and validated as recorded in ACTION 0008; the Handoff was updated in ACTION 0009. No application indicator, scoring, weighting, predictive logic, UI or Supabase implementation has been performed or approved.
- Decision requested: whether to accept the five-hero pilot as a valid proof-of-method / reference pattern for the ability-mechanics model, or request specific corrections before proceeding.
- Recommendation communicated: accept it only as a validated descriptive method for recording hero-kit capabilities, not as a finished indicator, predictive model, guaranteed synergy/counter model, or proof of match outcomes.
- No user approval or rejection of the pilot has been given yet. Do not expand the roster or implement anything until the user decides.
- Repository changes from this discussion: none to application/data artifacts; this action-log entry only.
- Next single action: await the user's explicit pilot review decision and then proceed only within the scope that decision authorizes.


## 20. Pilot approval and roster-wide coverage audit — 2026-11-25

### ACTION 0011 — Accept the five-hero pilot as the reference method
- Started: 2026-11-25 19:18 CET
- Task / phase: ability-based composition analysis / pilot review
- Status: COMPLETED
- Purpose: record the user's explicit decision on the five-hero pilot and authorize only the next bounded planning/audit step.
- Exact target: pilot artifact `docs/data/HERO_COMPOSITION_ABILITY_PILOT_5_HEROES.json`; project decision record.
- Decision: the user accepted the five-hero pilot as the correct reference method for descriptive analysis of hero-kit capabilities. This accepts the method, not an implemented indicator, score, predictive model, guaranteed synergy/counter model or match-outcome explanation.
- Approved next stage: read-only roster-wide coverage audit using existing V4 data and the approved pilot as the reference. No hero roster expansion was authorized by this decision.
- Repository/data state at this decision: no application, data artifact, Supabase or production changes.
- Supersedes the pending decision recorded in ACTION 0010.
- Next single action: complete the bounded roster-wide coverage audit; do not populate more hero profiles.

### ACTION 0012 — Audit existing V4 coverage against the approved pilot
- Started: 2026-11-25 19:18 CET
- Task / phase: ability-based composition analysis / roster-wide coverage audit
- Status: COMPLETED
- Purpose: establish how much of the existing 131-hero knowledge dataset can structurally support the approved descriptive model, without repeating extraction or automatically deriving mechanics.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; four V4 shards, canonical index, validation report, source manifest and five-hero pilot JSON; composition-analysis plan and hero-knowledge progress log.
- Inputs / prior state:
  - development HEAD: `02910826b50c905fb3c1dbe06c1ae0dd0aaf84a4`
  - V4 shards: `3ef446a8311bd5315d8a535c88e2c3037ef2d94d`, `9fd97e95f6020d333a0d7f31336d9e48ee5ef640`, `74f4c14cb8171a6a1f07bb782cb0d39936e9ca59`, `122cfba6a4953e2dfa043e054d3bbe8f54c5a072`
  - canonical index blob SHA: `b4a31efbc028ffdca72e36fbeb0f0c64a5102cc6`
  - validation blob SHA: `053c08fa0444ad571502a3d80945729a4166b141`
  - source manifest blob SHA: `2de9cbb5cda90370c6cabf9f43af6761aa86ebe6`
  - pilot blob SHA: `66e4aed61d5904d904c76cd2471c56e75dc71071`
  - composition-analysis plan blob SHA: `282407853a08df5d090d305d8f68bf5e8bf0e874`
  - hero-knowledge progress blob SHA: `651874bb0dbcf3dbeb5a10c190bc7672b740313b`
- Operation: fetched and parsed the existing repository artifacts; aggregated hero, section, tag, description, evidence, section-type and secondary-source coverage. No source research, extraction, normalization, code edit, data edit, import or database operation was performed.
- Result:
  - 131 unique roster heroes; 1,032 logical sections; 1,329 section-evidence records; 131 normalized-complete profiles; zero open section gaps.
  - All 1,032 sections have source evidence. Descriptions comprise 1,024 paraphrased extraction-batch summaries and 8 paraphrased indexed-primary-source summaries; zero raw descriptions are present.
  - 301 sections have consistent explicit tags; 731 have unknown tags. Seventeen profiles have only unknown section tags.
  - The pilot's four core input section types (`base_skill`, `ultimate`, `enhance_force`, `exclusive_equipment`) account for 637 structural sections across the roster. This is a coverage count, not a count of verified mechanics.
  - Five profiles have recorded secondary-source observations: Cecia, Granny Dahnie, Indris, Nerion and Valka. The V4 index records 126 profiles pending broader secondary-source review.
  - Source patch/update labels are absent for all 131 profiles; patch research remains intentionally closed under the user's prior decision.
- Decision / interpretation: V4 has broad structural roster coverage and source provenance, but it is not a ready-made ability-mechanics model. Its descriptions are paraphrased and its structured mechanics/functions/interactions are absent. The pilot method must be applied conservatively in bounded hero batches; unknowns remain unknown and no automatic bulk conversion is justified.
- Scope protection: read-only inspection only. No repository data artifact, application code, Supabase schema/data, migration, existing indicator, Tier List, TOP Picks or `main` branch was changed.
- The user approved the second bounded batch: Cecia, Granny Dahnie, Indris, Nerion and Solise. Contess is excluded because she is banned in the mode under consideration.
- Source review and capability analysis have now been performed against the current V4 shards and the relevant extraction batches (02, 03, 06, 07, 18 and 25). The primary descriptions are paraphrased AFK Stargazer captures; the Batch 25 captures use indexed primary-source content where direct page opens returned cache misses. Patch research remains closed.
- AFK.global secondary observations exist for Cecia (Focus Hit), Granny Dahnie (Lock-on Projectiles), Indris (core-kit cross-check) and Nerion (partial core-kit cross-check). Solise has no recorded secondary-source observation in the reviewed V4 profile. Season Skill observations remain separate from Season Charm; Season Charm is excluded from active mechanics.
- Analysis findings: Cecia's kit centers on Mr. Carlyle summon/entangle/DoT and attack-speed/DEF-Penetration support; Granny Dahnie combines conditional taunt/self-healing, retaliation debuff and an area control/energy-denial/self-heal Ultimate; Indris combines multi-ally-debuff-conditioned exposed weakness with silence/buff denial/DEF reduction and control; Nerion converts sustained control into Drowning, then amplifies damage and chains it, with additional knockback/stun/airborne control; Solise provides distributed ally healing, Bulb/Bulbsprite growth, conditional shields and Bulbsprite-linked damage.
- Exact unknowns remain unknown: Cecia, Granny Dahnie and Nerion Rivalry Mode summaries are too thin to atomize; Indris Rivalry Mode is partially modelable (10-stack normal-attack ATK SPD/damage), while Refine 4 Execution details remain underspecified. Solise Rivalry Mode has a concrete first-low-HP ally heal/shield effect and can be modeled, with Refine bonuses recorded only at the stated level of detail. Hero Focus summaries are not being promoted into mechanics in this batch, consistent with the pilot's mechanic scope. Unknown source tags remain null.
- No new structured mechanics/functions/interactions JSON has yet been written. No V4 data, pilot JSON, application code, Supabase schema/data, migrations, existing indicators, Tier List, TOP Picks or `main` branch has been changed by the analysis.
- Next single action: prepare a separate second-batch JSON artifact using the accepted pilot schema, with source evidence, derived functions/interactions and explicit unmodeled sections; show its path and minimal diff before committing.


## 21. Second bounded batch selection — 2026-11-25

### ACTION 0013 — Replace Contess with Solise in the second batch
- Started: 2026-11-25
- Task / phase: ability-based composition analysis / second bounded hero batch selection
- Status: APPROVED; analysis not started
- Purpose: record the user's correction to the proposed five-hero batch before any analysis begins.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; decision and restart state in `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `4bef2c21ef9355012d192ff30b5fe3ab7627a3c6`; Handoff blob SHA `1876e52aac1090dcb67abec283bd1b2bc5d04856`.
- Operation: user rejected Contess for this batch because she is banned in the mode under consideration and selected Solise instead. Approved batch: Cecia, Granny Dahnie, Indris, Nerion and Solise.
- Result: the second bounded batch selection is explicit and approved. No hero source review, mechanic extraction, team-function mapping, interaction mapping or data artifact modification has been performed in this action.
- Decision: exclude Contess from this mode-specific batch; include Solise. Continue to apply the accepted five-hero pilot method, with Season Charm excluded and existing model limitations preserved.
- Scope protection: this update changes only the Handoff document. No pilot JSON, V4 shard, application code, Supabase schema/data, migration, existing indicator, Tier List, TOP Picks or `main` branch is changed.
- Next single action: start the approved analysis batch for Cecia, Granny Dahnie, Indris, Nerion and Solise.

## 22. Second bounded batch source analysis — 2026-11-25

### ACTION 0014 — Analyze Cecia, Granny Dahnie, Indris, Nerion and Solise
- Started: 2026-11-25
- Task / phase: ability-based composition analysis / second bounded hero batch
- Status: SOURCE REVIEW AND ANALYSIS COMPLETED; STRUCTURED ARTIFACT NOT YET CREATED
- Purpose: apply the accepted five-hero descriptive pilot method to the user-approved second batch, without expanding the roster or changing application/database behavior.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; V4 shards `docs/data/HERO_KNOWLEDGE_CONSOLIDATED_DRY_RUN_V4_PART_01.json` through `PART_04.json`; source captures `docs/HERO_KNOWLEDGE_EXTRACTION_BATCH_02.md`, `03.md`, `06.md`, `07.md`, `18.md`, `25.md`; pilot schema `docs/data/HERO_COMPOSITION_ABILITY_PILOT_5_HEROES.json`.
- Inputs / prior state: development HEAD `5a82c7ae852c1f4b7dd2e1c061606bc8ce440f95`; Handoff blob SHA `2947a4f5c8ce9b8ca5b8f0e683dba838adff82e3`; pilot blob SHA `66e4aed61d5904d904c76cd2471c56e75dc71071`; V4 shards read from development.
- Operation: re-read the accepted analysis plan and pilot schema; fetched and parsed all four V4 shards; extracted the five selected hero profiles and their section evidence; read the relevant extraction-batch Markdown sources and secondary-source observations. No external patch research was performed.
- Result:
  - Cecia: Mr. Carlyle summon, entangle/DoT/immobilization, attack-speed and DEF-Penetration effects, and conditional stat stealing are present in the captured summaries. Focus Hit is a separate AFK.global Season Skill observation. Rivalry Mode summary remains too vague to atomize.
  - Granny Dahnie: Angry Taunt prioritizes the enemy targeting the weakest ally and heals Granny; Seed Cannon is damage-triggered and applies Haste reduction; Threshold of Jade combines area control, Energy denial, HP loss and self-recovery; Enhance Force adds self-healing/Energy/Haste and stronger ATK reduction. Lock-on Projectiles is a separate Season Skill observation. Rivalry Mode remains too vague to atomize.
  - Indris: Spellbane Shot damages, disables target stat buffs for 8 seconds, permanently reduces Phys/Magic DEF by 20% (unstackable), and has a conditional max-HP true-damage effect against exposed weakness; True Sight exposes weakness after stat-reduction debuffs from more than three different allies; Arcane Binding displaces and immobilizes; Windpiercer and Enhance Force amplify the exposed-weakness sequence. Rivalry Mode states 10 normal-attack stacks of ATK SPD/normal-attack damage; Refine 4 Execution detail is underspecified.
  - Nerion: Drowning Doom converts sufficiently long control into Drowning, increases damage against Drowning targets and adds a 12-second empowered/Deluge chain sequence; Tidal Rebuke and Riptide Wrath add knockback, stun, delayed airborne and area damage; Abyssal Embrace applies Drowning to the rearmost enemy at battle start; Enhance Force has an all/threshold Drowning trigger for 1000 Energy and permanent empowerment. Rivalry Mode remains too vague to atomize.
  - Solise: Lifebloom Buds distributes Bulbs to non-summoned allies, healing and storing excess healing until Bulbsprite growth grants permanent ATK; Floral Favor heals the two weakest allies and conditionally grants capped permanent shields; Life's Embrace heals in three waves and causes Bulbsprite-linked area damage; Resonant Bloom adds permanent defenses/ATK/HP; Enhance Force adds Bulbsprite damage based on stored excess healing; Rivalry Mode describes a first ally below 40% HP receiving 160% ATK healing and a 160% ATK shield, with additional refine stats.
  - Secondary evidence: AFK.global independently cross-checks the visible core-kit sections for Cecia, Granny Dahnie and Indris; Nerion cross-check is partial and does not cover the two additional base skills. No secondary observation is recorded for Solise in the reviewed V4 profile.
  - Season Charm remains excluded. Season Skill observations are preserved as a distinct source category and are not mapped onto Season Charm or mixed into the active mechanic set. Unknown per-ability tags remain unknown/null.
- Decision / interpretation: all five profiles have sufficient captured material for a bounded capability-based mapping, but some Rivalry Mode details remain unmodeled. Position-dependent selectors and activation triggers are recorded as conditional capabilities only; no formation, timing or match-outcome prediction is inferred.
- Scope protection: read-only source review and analysis only. No structured data artifact, V4 shard, pilot artifact, application code, Supabase schema/data, migration, existing indicator, Tier List, TOP Picks or `main` branch was changed.
- Next single action: prepare the separate second-batch JSON artifact using the accepted pilot schema and show its path/minimal diff before committing.

## 23. Second-batch structured artifact and Handoff synchronization — 2026-11-25

### ACTION 0015 — Commit the Cecia / Granny Dahnie / Indris / Nerion / Solise batch
- Started: 2026-11-25
- Task / phase: ability-based composition analysis / second bounded batch artifact
- Status: COMPLETED IN THIS COMMIT; static validation PASS
- Purpose: persist the user-approved second-batch analysis in the same accepted schema pattern as the five-hero pilot and synchronize the operational restart document.
- Exact target paths:
  - New: `docs/data/HERO_COMPOSITION_ABILITY_BATCH_2_CECIA_GRANNY_INDRIS_NERION_SOLISE.json`
  - Updated: `docs/AI_SESSION_HANDOFF.md`
- Inputs / prior state:
  - branch: `development`
  - parent HEAD before this commit: `24a54c1519d3b44d5dbf269192ceacde5452e691`
  - existing pilot reference: `docs/data/HERO_COMPOSITION_ABILITY_PILOT_5_HEROES.json`
  - source basis: V4 shards PART_01 through PART_04 and extraction batches 02, 03, 06, 07, 18 and 25, as documented in ACTION 0014.
- User approval: explicit approval received to commit both paths as one coherent change.
- Artifact contents: 69 mechanics, 17 team functions, 10 interactions and 10 unmodeled sections for Cecia, Granny Dahnie, Indris, Nerion and Solise.
- Static validation performed immediately before commit:
  - JSON parsed successfully.
  - Five and only five approved hero IDs are present in mechanics.
  - Mechanic IDs and team-function IDs are unique.
  - Every mechanic has source evidence.
  - Every team-function supporting mechanic reference resolves.
  - Every interaction supporting mechanic reference resolves.
  - No Season Charm mechanics are included.
  - Prediction and scoring limitations remain explicit in `analysis_constraints`.
- Handoff synchronization: updated top-level current stage; replaced the stale section 10 restart point; strengthened session-start instructions to fetch the current Handoff from GitHub `development`, record the branch HEAD SHA, and stop if GitHub is unavailable; appended this ACTION record. Earlier ACTION history remains preserved.
- Project-instructions guidance: supplied the user with a ready-to-paste instruction block making the live GitHub Handoff authoritative. The block is guidance for project settings and is not represented as an applied settings change.
- Scope protection: no V4 shard, pilot JSON, application code, Supabase schema/data, migration, existing indicator, Tier List, TOP Picks or `main` branch was modified.
- Verification required after commit: read back both paths from `development`, verify the branch HEAD and compare the commit to its parent to confirm exactly these two paths changed.
- Next single action: await the user's next instruction; no further batch or implementation is implied.

## 24. Project instructions synchronized with GitHub Handoff — 2026-11-25

### ACTION 0016 — User confirms the Handoff rule is installed in project instructions
- Date: 2026-11-25
- Status: USER CONFIRMATION RECORDED
- Prior confirmed `development` HEAD: `c5d7bf28e2f8027e2294f29d40517386e5bcc015`
- User explicitly confirmed that the ready-to-paste instruction block requiring the assistant to fetch the current `docs/AI_SESSION_HANDOFF.md` from GitHub `development`, check the branch HEAD SHA, and stop if GitHub is unavailable has now been pasted into the project's instructions.
- This is a user-reported settings change. The assistant did not directly modify or independently inspect the project settings UI.
- From this point, treat the startup instruction as installed per user confirmation. At each new session/context recovery, still verify the actual current branch HEAD and fetch the live Handoff before acting.
- No source files, data artifacts, application code, Supabase, `main`, Tier List or TOP Picks changed as part of this confirmation.
- Next single action: await the user's next task instruction.


## 25. Third alphabetical hero batch approval — 2026-11-25

### ACTION 0017 — Approve the third alphabetical batch
- Started: 2026-11-25
- Task / phase: ability-based composition analysis / third bounded hero batch selection
- Status: APPROVED; Handoff synchronization committed; source analysis not started
- Purpose: record the user's decision to select the next five not-yet-analyzed heroes in alphabetical order.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `f9d3187567412ef9e301ac6c45e11afc2e4ad45c`; Handoff blob SHA `97c0d1851844172fda0fb1a6f51a2c6532cca7fa`.
- User decision: use alphabetical order for subsequent hero batches. The approved third batch is Aliceth, Alna, Alsa, Antandra and Arden.
- Operation: updated the top-level current stage, replaced the stale restart point with the current approved batch and appended this ACTION record. Earlier action history was preserved.
- Result: approval and restart point are recorded in Handoff. No hero source review, mechanic extraction, team-function mapping, interaction mapping or structured data artifact has been performed for this batch.
- Decision: continue using the accepted pilot method and existing constraints; do not expand beyond these five heroes. Season Charm remains excluded; patch research remains closed; unknown tags remain unknown.
- Scope protection: only `docs/AI_SESSION_HANDOFF.md` is changed. No V4 shard, pilot or second-batch JSON, application code, Supabase schema/data, migration, existing indicator, Tier List, TOP Picks or `main` branch is changed.
- Next single action: inspect the V4 records and relevant source captures for Aliceth, Alna, Alsa, Antandra and Arden, then conduct the bounded analysis.


## 26. Third alphabetical batch source review and multi-file source handling — 2026-11-25

### ACTION 0018 — Review Aliceth, Alna, Alsa, Antandra and Arden
- Started: 2026-11-25
- Task / phase: ability-based composition analysis / third bounded alphabetical hero batch
- Status: SOURCE REVIEW AND PRELIMINARY CAPABILITY ANALYSIS COMPLETED; STRUCTURED ARTIFACT NOT YET CREATED
- Purpose: apply the accepted five-hero descriptive pilot method to the approved third batch, and clarify how hero ability descriptions distributed across multiple JSON files are treated.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; V4 shard PART_01, extraction batches 02, 04, 05, 10, 12, 15 and 19; pilot and second-batch JSON schema references; `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `6d9eda60435bdc0fb28fea577f192cad00b77efd`; Handoff blob SHA `1f42ea1d07e19ec2663ee29102ca8de7ce74b709`.
- Operation: reviewed the five selected hero profiles and source evidence, compared the capture structure against the accepted JSON schema, and clarified that source descriptions may be distributed across multiple JSON files. No data artifact was written in this action.
- Result:
  - Aliceth: Radiant Rain multi-volley damage scaling with target lost HP and airborne invulnerability; Brightfeather ally support and conditional extra strikes; marked-target focus/Penetration and conditional execute; lethal-hit prevention for Aliceth/Brightfeather allies; Enhance Force adds Radiant Rain volleys after Brightfeather feather-strike thresholds. Season Charm excluded.
  - Alna: battle-opening Haste/range reduction; Winter Warrior ally selection/protection and max-HP increase; blizzard damage and healing conversion; repeated damage/Haste reduction; stacking damage reduction; periodic and conditional shared invulnerability; conditional freeze/Vitality reduction. Rivalry Mode low-HP mitigation/healing has enough detail for a separately identified capability if retained within batch scope.
  - Alsa: area damage and Combat Stance; Energy-consuming Vigorous Slam; conditional adjacent-hit evasion/damage/slow/reposition/shield; stun and knockback via Stone Barrier; bonus damage against recently controlled enemies; Enhance Force amplifies damage against multiply controlled targets and adds conditional boulder/DEF reduction.
  - Antandra: area taunt, damage reduction, stun/knockdown and self-healing; selected frontmost ally protection with shields; frontal damage/ATK reduction; conditional rescue and damage mitigation; guarded-ally Energy support; defensive stacking and conditional healing.
  - Arden: area lightning and persistent cloud; control-prioritized repeated strikes; multi-target entangle/immobilization and DoT; Energy recovery triggered by controlling non-summoned enemies; cloud-conditioned all-target Entangling Vines; Enhance Force shortens repeated strike interval.
  - Secondary/seasonal distinctions and unknown tags remain separate; Season Charm is excluded, and no patch research was reopened.
- Preliminary derived relations: Arden's control can conditionally satisfy Alsa's recently-controlled target requirement; ally control can conditionally trigger Arden's Energy recovery; Aliceth can conditionally amplify Brightfeather allies. These are kit-level capability relations only, not guaranteed or observed match synergies. Alna/Antandra beneficiary selection remains conditional where formation/targeting matters.
- User clarification: ability descriptions may be stored in different JSON files. The agreed handling is to use those files as source inputs, identify heroes with `hero_id` and abilities with `ability_key`, preserve provenance for each record, compare duplicate or conflicting descriptions before reconciliation, and never silently merge or duplicate them. A description being present does not mean its mechanics have already been atomized into the composition model.
- Decision / interpretation: the five profiles contain sufficient captured material for a bounded capability-based mapping, with vague Rivalry Mode sections left unmodeled where details do not support atomization. Formation and activation prediction remain unsupported.
- Scope protection: read-only source review and Handoff synchronization only. No new structured artifact, V4 shard, pilot artifact, application code, Supabase schema/data, migration, existing indicator, Tier List, TOP Picks or `main` branch was changed.
- Next single action: prepare the third-batch JSON artifact using the accepted pilot schema, then present its exact path and minimal diff for user approval before committing.

### ACTION 0019 — Record user's approval of Handoff update
- Status: APPROVED AND INCLUDED IN THIS Handoff synchronization
- User explicitly approved the proposed minimal Handoff update. The user also asked how to handle heroes and ability descriptions distributed across other JSON files; the answer and resulting source-handling rule are recorded in ACTION 0018.
- No additional repository/data scope was authorized by this clarification.


## 27. Data architecture clarification — 2026-11-25

### ACTION 0020 — Clarify reusable hero data and composition interactions
- Started: 2026-11-25
- Task / phase: ability-based composition analysis / data architecture clarification
- Status: COMPLETED — conceptual clarification recorded; no implementation authorized
- Purpose: correct a possible misunderstanding that distributed JSON source files imply one file per hero-combination or per synergy.
- User question: whether the model would require as many as 1,000 JSON files for one hero and its synergies across every possible hero pool.
- Clarification: no. The intended conceptual model is reusable hero/ability data plus reusable, generic mechanic-interaction records. A composition analysis should evaluate which of those records apply to a selected roster. Do not create a separate JSON artifact for every possible five-hero combination or hero pool.
- Important distinction:
  - Source descriptions may be distributed across multiple existing JSON files/shards; those are source inputs and do not define the target storage architecture.
  - Existing pilot and batch JSON files are bounded analysis artifacts used to validate the method. They are not a decision that the final system must store one independent file per hero or per possible composition.
  - A future canonical data layout may consolidate or shard reusable hero profiles and interaction records, but the final physical storage/schema has not yet been approved or implemented.
- Model constraints remain: interactions are generic capability relations grounded in ability mechanics; they are not guaranteed outcomes, named-pair synergy scores, or predictions of formation/activation/match results.
- Scope protection: this was a conceptual clarification only. No data artifact, application code, Supabase schema/data, migration, existing indicator, Tier List, TOP Picks or `main` branch was changed.
- Next single action: continue only with the already approved third-batch artifact preparation, keeping data reusable and avoiding composition-combination-specific duplication; present its path and minimal diff before any commit.


## 28. Draft model correction — 2026-11-25

### ACTION 0021 — Clarify pick-order availability and random-pool limitation
- Started: 2026-11-25
- Task / phase: 3v3 Showdown draft evaluation / input and pick-sequence clarification
- Status: COMPLETED — user clarification recorded; no model or application implementation authorized
- Purpose: correct the draft-model description so it distinguishes information that can be represented from information that is not available as a model input.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `0e1d19c582dff97718d8ef071a0d5bca5dc3d88d`; Handoff blob SHA `8d99468fb366714d16c995acc41625330721ffd4`.
- User clarification: recording the exact pick order is feasible; recording/using the random 20-hero pool is not.
- Confirmed pick order: Blue selects 1 hero; Red selects 2; Blue selects 2; Red selects 1. Each side finishes with 3 heroes.
- Input constraint: do not treat the random 20-hero pool drawn from approximately 130 heroes as a known, stored or required input. Do not assume the model can evaluate unavailable options from that pool.
- Model direction: evaluate the evolving draft state using the exact pick sequence and the hero information/relations that are actually available. Consider hero capability, ally synergy and opponent counters without assuming a fixed number of strong heroes in each random pool. AFK Stargazer labels are clues for interpreting ability-to-ally and ability-to-opponent relations, not universal synergy labels or a score.
- Existing limitation remains: formation/position and actual ability activation during a match cannot be predicted; conditional relations are not guaranteed outcomes.
- Scope protection: this was a documentation clarification only. No hero JSON artifact, application code, Supabase schema/data, migration, existing indicator, Tier List, TOP Picks or `main` branch was changed.
- Next single action: agree the conceptual draft-state model and establish which inputs are actually available at each pick stage; do not resume third-batch JSON preparation until that direction is agreed.


## 29. Draft-state evaluation model proposal — 2026-11-26

### ACTION 0022 — Propose the evolving 3v3 Showdown draft-state model
- Started: 2026-11-26
- Task / phase: 3v3 Showdown draft evaluation / conceptual model definition
- Status: PROPOSAL PREPARED; USER DECISION PENDING
- Purpose: translate the confirmed pick order and unavailable random-pool constraint into a practical conceptual model without assuming access to unseen options.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `080384fe5a5114cbf40a48b73327cba02d209a8e`; Handoff blob SHA `a9237a28d41eaddb32ddc9f322cf8e22f0bc0338`.
- User approval: user approved proceeding with the conceptual draft-state model discussion and approved this Handoff synchronization; this does not approve the model proposal as a final specification or authorize implementation.
- Confirmed sequence: six picks — Blue 1, Red 2, Blue 2, Red 1 — with three heroes per side at completion.
- Input constraint: the random 20-hero pool is not an available/savable model input. The model must not require or infer it. It can evaluate already-selected rosters; a hypothetical candidate can be evaluated only when explicitly supplied.
- Proposed operation/model: represent each pick as a state transition. After each pick, report current rosters, ability-derived capabilities, conditional ally synergies, conditional opponent counters, composition gaps and uncertainty. A draft-advantage interpretation may be stated only when supported; no numeric score or winner prediction is implied.
- Context handling: map context can affect the importance of interactions, but map-specific conclusions require actual map information. AFK Stargazer labels remain clues for interpreting ability-to-ally/opponent relations, not universal synergy labels or a score.
- Limitations retained: no formation/placement, target-selection, ability-activation timing or match-outcome prediction; conditional relations are not guaranteed outcomes.
- Scope protection: discussion and Handoff documentation only. No hero JSON, third-batch artifact, application code, Supabase schema/data, migration, existing indicator, Tier List, TOP Picks or `main` branch changed.
- Verification: the exact diff was prepared against the live Handoff on `development`; commit/readback verification will be recorded after the write.
- Next single action: obtain the user's decision on the conceptual model proposal before preparing a detailed schema or implementation.


## 30. Empirical Showdown objective and independent test set — 2026-11-26

### ACTION 0023 — Synchronize empirical model objective and reserve unrecorded matches
- Started: 2026-11-26
- Task / phase: 3v3 Showdown draft evaluation / read-only audit handoff synchronization
- Status: COMPLETED — user-approved documentation update; no model implementation authorized
- Purpose: replace the outdated draft-state discussion as the active restart point with the user's clarified objective: evaluate actual match outcomes and determine whether hero/ability features explain performance beyond hero, class and opponent context.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; `docs/AI_SESSION_HANDOFF.md` only.
- Inputs / prior state: confirmed development HEAD `1f90645a0088fcee891216b7850594f464ed5dc0`; live Handoff blob SHA `5f98ac2b1b67e26b2bee215dc849b8adab969c8f`. The branch comparison against `1f90645a0088fcee891216b7850594f464ed5dc0` returned `identical`, confirming this was the current development HEAD before the update.
- User decision: user approved this exact Handoff synchronization and clarified that approximately 50 matches are unrecorded. Reserve these matches as an independent test set; do not enter or use them for tuning before a model version is frozen. The number remains approximate and has not been independently verified.
- Recorded audit snapshot: 1,425 approved matches; 8,550 hero selections; 1,421 matches with exact pick order on both sides; 110 distinct observed heroes; five maps; 3,564 unique same-team pairs, only 16 with at least 10 appearances and none with at least 20; 1,425 historical prediction rows; zero rows in `ss_showdown_draft_predictions`; zero paired matches in model comparison.
- Existing implementation audit: modules 08, 09 and 10 are loaded in the app but do not evaluate ability tags or kit-derived asymmetric ally/opponent interactions as explanatory features.
- Operation: update the top-level current-state summary; replace section 10 with the empirical evaluation objective, verified audit snapshot, data limitations, test-set isolation rule and next restart action; append this ACTION record. Earlier ACTION records remain preserved.
- Result: documentation update only. No matches were entered; no model was tuned or frozen; no code, Supabase schema/data, migrations, V4 files, pilot/batch JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- Decision: the next phase is a model-design proposal grounded in the audited data and existing implementation. It must distinguish individual hero baseline, teammate contribution, asymmetric interactions, opponent/map/pick-order context and uncertainty; it must not claim causation from match-level associations.
- Next single action: prepare that model-design proposal; do not begin implementation until separately approved.

## 31. Empirical model-design direction approved — 2026-11-26

### ACTION 0024 — Record approval of M0–M6 model design and synchronize restart point
- Started: 2026-11-26
- Task / phase: 3v3 Showdown empirical evaluation / model-design approval and Handoff synchronization
- Status: COMPLETED — user-approved model-design and documentation update; no implementation authorized
- Purpose: record the user's approval of the empirical model-design proposal and establish a precise, evidence-based restart point for the next analysis phase.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`; `docs/AI_SESSION_HANDOFF.md` only.
- Inputs / prior state: confirmed development HEAD `d12fd655a1ecf39fb8522e9ef9640689a25b0bc1`; live Handoff blob SHA `95c380a69448c76ed58f014f3902adab4e866bd1`.
- User decision: approved the M0–M6 direction: side baseline; match context; official classes; regularized hero identity effects; ability-derived team functions; directed teammate interactions; directed opponent interactions. This is approval of the analytical design, not approval of implementation, scoring weights, production predictions, UI or database changes.
- Evidence constraints recorded: 1,425 approved matches; 8,550 selections; 1,421 matches with both sides' exact order known and four with neither; 110 observed heroes; five maps; 3,564 unique same-team pairs, only 16 with at least 10 appearances and none with at least 20. Ten heroes have structured pilot/batch analysis; 694 matches include at least one and zero matches have all six heroes covered by those ten profiles.
- Validation decision: use chronological walk-forward / expanding-window validation, prevent future leakage, compare feature blocks on identical splits, prioritize log loss and Brier score, and inspect calibration/uncertainty. Keep approximately 50 unrecorded matches isolated until model freeze.
- Operation: update the top-level current-state summary, replace section 10 with the approved model design, coverage constraints, validation rules and next action, then append this ACTION record. Earlier ACTION history remains unchanged.
- Scope protection: no match data, reserved test matches, application code, Supabase schema/data, migrations, V4 files, pilot/batch JSON, existing indicators, Tier List, TOP Picks or `main` branch are modified.
- Next single action: perform read-only M0–M3 baseline feasibility analysis on historical data; no implementation or use of the reserved independent test set.


## 32. M0–M3 baseline feasibility analysis — 2026-11-26

### ACTION 0025 — Complete read-only M0–M3 feasibility analysis
- Started: 2026-11-26
- Task / phase: 3v3 Showdown empirical evaluation / M0–M3 baseline feasibility
- Status: COMPLETED — read-only feasibility analysis; no model fitting, tuning or implementation
- Purpose: determine whether the recorded historical data supports a leakage-aware chronological evaluation of side baseline, match context, official class composition and regularized hero identity.
- Exact target: Supabase project rwnbxhrkjjlfuljhwdpt, approved historical matches and hero selections; repository ShifterAFK/smackdown-tracker, branch development, Handoff file docs/AI_SESSION_HANDOFF.md.
- Inputs / prior state: development HEAD ff71d5f21457b75a11a58652278ecee6ccd5fc4b; Handoff blob SHA 75335832b66a0a8d27908262b6c9b4bab36c9bd7. The live branch comparison against the recorded HEAD returned identical before this documentation update.
- Operation: ran read-only SQL queries to inspect match counts, match timestamps, winner/side balance, map/event distribution, draft-order completeness, hero frequency, official class composition and chronological feature availability. No SQL write, model fit, tuning, application execution or code change was performed.
- Result:
  - 1,425 approved matches and 8,550 hero selections; all matches had six distinct picks split 3v3, a winner, map context and unique non-null played_at timestamps.
  - 1,421 matches have complete exact draft order on both sides; four have neither side's order complete. Use the same 1,421-match sample for M0–M3 comparisons.
  - Blue wins: 784/1,425 (55.02%); complete-order subset: 782/1,421 (55.03%).
  - Five maps are strongly segmented by date (Tranquil Grounds Nov 11–13; Top Defender Nov 14–16; Siegebreaker Nov 17–19; Fierce Duel Nov 20–22; Tactical Grounds Nov 22–25). Map and calendar period are confounded; first and second validation folds each contain a map not present in their training data.
  - Only one event value is present (showdown-current), so event is not a useful varying feature in this sample.
  - Class composition support: 54/56 possible Blue and 55/56 possible Red three-hero class combinations; 44 Blue and 43 Red combinations occur at least ten times.
  - 110 observed heroes; 9–174 appearances overall, median 72. First training window: all 110 observed, median 25.5 appearances, four heroes below five appearances and 93 with at least ten.
  - Complete-order expanding folds (UTC): 511 train / 270 validate; 781 / 366; 1,147 / 274. The disjoint validation windows cover 910 matches. Fold 1 training Blue baseline is 294/511 (57.53%); validation Blue rates are 54.44%, 52.19% and 54.74%.
  - played_at is the correct chronology; timestamps are unique. 1,046 records have played_at < created_at, so created_at must not be used as match chronology. At each proposed fold cutoff, all earlier training matches were already created before the cutoff.
  - All 1,425 existing historical prediction rows have outcome-known-at-calculation status; they are not prospective validation evidence.
  - Approximately 50 reserved unrecorded matches were not accessed or used.
- Decision: M0–M3 are feasible for a first offline backtest on the common 1,421-match complete-order sample. M3 needs regularization/hierarchical pooling. M1 map coefficients must be treated cautiously because map is confounded with period and unseen in early training folds. The global pick sequence is fixed; only hero/class slot assignments vary. No model performance conclusion is available because no model was fitted.
- Scope protection: read-only Supabase queries and Handoff documentation only. No Supabase data/schema, application code, prediction rows, reserved test set, V4 files, pilot/batch JSON, existing indicators, Tier List, TOP Picks or main branch were changed.
- Next single action: await separate user authorization before conducting an offline M0–M3 backtest; keep the reserved unrecorded matches isolated until model freeze.

### ACTION 0026 — Run offline M0–M3 chronological backtest
- Started: 2026-11-26
- Task / phase: 3v3 Showdown empirical evaluation / offline M0–M3 backtest
- Status: COMPLETED — read-only data extraction and offline model evaluation; no repository or database writes
- Purpose: measure whether map context, official class composition and regularized hero identity improve prospective prediction over a fold-specific Blue-side baseline.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; `public.ss_matches`, `public.ss_match_heroes`, `public.ss_heroes`, `public.ss_themes`; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `86be88a86032087619001d237b3c30dae57343ee`; Handoff blob SHA `9fb196a811353d8c5026c62f8069d738c82be886`; user approved the offline M0–M3 backtest. The branch comparison against the recorded HEAD returned `identical`.
- Operation: executed a read-only SELECT to retrieve the approved complete-order sample with six distinct picks, map, outcome, official class and reconstructed global pick slots. Fit M0–M3 independently within each recorded expanding-window training fold; generated out-of-fold predictions and calculated log loss, Brier score, accuracy, AUC, calibration summaries and paired bootstrap intervals. The initial result parser treated the SQL aggregate wrapper as a row array; corrected the parser to unwrap the single aggregate row and verified the expected 1,421 match records before fitting.
- Result:
  - 1,421 unique approved matches passed the complete-order/six-distinct-pick validation; 910 disjoint validation predictions were generated across folds 511/270, 781/366 and 1,147/274 (train/validation).
  - Global slots were encoded as Blue 1, Red 1, Red 2, Blue 2, Blue 3, Red 3. M0 used the training-only Blue win rate; M1 added map effects; M2 added official class-by-slot indicators; M3 added hero-identity-by-slot indicators. The L2 penalty was fixed at 0.1 for non-intercept coefficients; no hyperparameter tuning was performed. All fits reached maximum gradient below 1e-7.
  - Pooled out-of-fold metrics (log loss / Brier; accuracy / AUC): M0 0.692305 / 0.249568; 53.63% / 0.4987. M1 0.692916 / 0.249869; 53.63% / 0.4908. M2 0.690742 / 0.248753; 53.52% / 0.5318. M3 0.687999 / 0.247389; 54.51% / 0.5539.
  - M1 did not improve over M0. M2's point improvements over M1/M0 were uncertain. M3 improved over M2 in all three folds; paired bootstrap intervals for M3 minus M2 excluded zero for both log loss (-0.002743; 95% interval -0.004643 to -0.000767) and Brier (-0.001364; -0.002286 to -0.000405). M3's improvements over M0 were directionally favorable but the paired intervals included zero.
  - Map/calendar confounding and unseen validation maps remain limitations. Player identity and action-execution telemetry are unavailable. Bootstrap intervals condition on the fixed out-of-fold predictions and do not refit each model in every resample.
  - The approximately 50 reserved unrecorded matches were not accessed or used.
- Evidence: read-only SQL result contained 1,421 rows; offline evaluation returned 910 validation predictions and converged fits for all 9 trained fold/model combinations. No persistent analysis artifact was created.
- Decision: hero identity by draft slot shows incremental predictive signal beyond class in this sample, but M3 has not demonstrated a conclusive improvement over M0. Treat all findings as provisional; do not freeze or deploy a model based on this run.
- Next single action: await the user's decision on a separate robustness/sensitivity analysis; do not start M4–M6, production implementation or reserved-test evaluation without separate authorization.


## 33. M0–M3 robustness and sensitivity analysis — 2026-11-26

### ACTION 0027 — Complete read-only M0–M3 robustness/sensitivity analysis
- Started: 2026-11-26
- Task / phase: 3v3 Showdown empirical evaluation / M0–M3 robustness and sensitivity
- Status: COMPLETED — read-only SQL extraction and offline model evaluation; Handoff synchronization authorized by user
- Purpose: assess whether the provisional M0–M3 results depend materially on the fixed L2 penalty or map feature block, and whether the direction of improvement is consistent across the existing chronological validation windows.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; `public.ss_matches`, `public.ss_match_heroes`, `public.ss_heroes`; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `0dc833a2b7dee0e3fcad14f713f9d0fe7e82370e`; Handoff blob SHA `4777265834d563bb77d62d9bef95d8699595e748`; user authorized the separate robustness/sensitivity analysis. The current development HEAD and Handoff blob were re-fetched before this documentation write.
- Operation: re-extracted the approved complete-order sample using read-only SQL; validated six distinct picks and three unique ordered picks per side; reconstructed global slots Blue 1, Red 1, Red 2, Blue 2, Blue 3, Red 3. Refit M1–M3 on the same three expanding chronological folds at L2 penalties 0.01, 0.03, 0.1, 0.3 and 1.0, with all encoders and coefficients fitted on each training fold only. Compared M3 with map effects against an otherwise equivalent class/hero-by-slot model without map effects. M0 remained the fold-specific training-only Blue baseline.
- Result:
  - Revalidated 1,421 approved complete-order matches and 910 disjoint out-of-fold validation predictions across folds 511/270, 781/366 and 1,147/274 (train/validation). The extracted rows cover 110 distinct heroes and the same chronology as ACTION 0026.
  - Reproduced the original lambda=0.1 results: M1 log loss/Brier 0.692916/0.249869; M2 0.690742/0.248753; M3 0.687999/0.247389. M0 remains 0.692305/0.249568.
  - M3 pooled log loss/Brier by lambda: 0.01 = 0.699725/0.251548; 0.03 = 0.689791/0.247983; 0.1 = 0.687999/0.247389; 0.3 = 0.689649/0.248250; 1.0 = 0.691274/0.249059. M3 improved over M2 on both metrics at all five tested values. Against M0, M3 improved at 0.03–1.0 but was worse at 0.01.
  - M3 without map effects slightly outperformed M3 with map effects on both pooled primary metrics at all five tested penalties. At lambda=0.1, no-map M3 was 0.687342/0.247070 versus 0.687999/0.247389 with map effects.
  - At lambda=0.1, M3 with map effects improved over M0 and M2 on both primary metrics in each of the three validation folds.
  - No new paired bootstrap intervals were computed for the alternative penalties or map ablation. The previously recorded paired bootstrap intervals from ACTION 0026 remain specific to lambda=0.1 and the original M3-versus-M2 comparison.
  - An initial SQL filter used lowercase values for side/winner and returned zero rows; the predicates were corrected to match the stored uppercase values. The corrected extraction returned and validated 1,421 rows before any fitting.
  - The approximately 50 reserved unrecorded matches were not accessed, entered or used. No Supabase writes, application/code changes, prediction-row changes or persistent analysis artifacts were made.
- Evidence: read-only SQL extraction returned 1,421 validated rows; offline fitting returned pooled metrics for five penalties and the map ablation across the three existing folds. Original lambda=0.1 M1–M3 pooled metrics were reproduced.
- Decision: the hero-identity-by-slot signal beyond class is directionally robust across moderate penalties and the three time folds, but lambda=0.01 demonstrates overfitting. The small no-map advantage is not evidence that map has no predictive value because map is confounded with calendar period and validation includes unseen maps. No new uncertainty intervals were computed for the sensitivity comparisons. M3 remains provisional; no model freeze, reserved-test evaluation or deployment is approved.
- Scope protection: read-only Supabase queries, offline computation and the user-approved Handoff documentation update only. No Supabase schema/data, code, V4 files, hero JSON, existing indicators, Tier List, TOP Picks, prediction rows, reserved test set or `main` branch were modified.
- Next single action: await the user's decision on the next analytical phase; do not start M4–M6, freeze a model, access the reserved test set or implement production changes without separate approval.


## 34. M4–M6 ability-feature feasibility analysis — 2026-11-26

### ACTION 0028 — Complete read-only M4–M6 ability-feature analysis
- Started: 2026-11-26
- Task / phase: 3v3 Showdown empirical evaluation / ability-derived team functions and directed interactions (M4–M6)
- Status: COMPLETED — read-only SQL extraction and offline evaluation/feasibility analysis; Handoff synchronization approved by the user
- Purpose: determine whether the currently approved structured hero ability profiles support incremental team-function prediction (M4) or directed ally/opponent interaction estimation (M5/M6), beyond the provisional M0–M3 model.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; approved historical match and hero-selection records; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `d5fddaf4087c0a7c477d7de3cddaef74f1750321`; Handoff blob SHA `a048f95f60deeea3ee255fd9bc736294aec2623b`. Both were re-fetched immediately before this documentation update and matched the expected base.
- User decision: user approved the read-only M4–M6 feasibility/evaluation phase and then approved this Handoff update/commit. This does not approve model freeze, production implementation, reserved-test evaluation, database changes or application changes.
- Operation: read the current composition-analysis plan, hero progress log and two approved ability JSON artifacts; executed read-only SELECTs against the approved match data; reconstructed the same global pick slots and chronological folds; evaluated M4 offline at fixed L2 lambda=0.1 and assessed M5/M6 interaction coverage. A pair-summary SQL alias issue and an initial in-memory M3 reproduction issue were corrected within the analysis before accepting results.
- Result:
  - The two structured ability artifacts cover 10 heroes: Lily May, Ravion, Odie, Himmel, Valka, Cecia, Granny Dahnie, Indris, Nerion and Solise. Together they contain 112 mechanics, 32 team functions and 20 directed interaction records (10 ally, 10 opponent). All 20 interaction records have no populated `beneficiary_capability`; source descriptions are paraphrased and patch labels are unverified.
  - Revalidated 1,421 approved complete-order matches with six distinct heroes and complete per-side order; generated 910 OOF predictions over the same expanding chronological folds: 511/270, 781/366 and 1,147/274 (train/validation).
  - Profile coverage: 691/1,421 matches have at least one profiled hero, 137 have at least two, 14 have three. Across 2,842 team instances, 771 have at least one profiled hero, 66 at least two, five have three. Both sides have at least one profiled hero in 80 matches; no match has at least two profiled heroes on both sides.
  - M4 added five per-team function-count differences (damage, support, control/disruption, durability, specialist) and known-profile coverage difference to M3. At fixed lambda=0.1, pooled OOF M4 log loss/Brier were 0.689887/0.248267, accuracy 54.62%, AUC 0.5452; M3 was 0.687999/0.247389, accuracy 54.51%, AUC 0.5539. M4-minus-M3 differences were +0.001887 log loss and +0.000877 Brier. In 10,000 paired bootstrap resamples, 95% intervals were [-0.000231, 0.004126] for log loss and [-0.000147, 0.001959] for Brier; both include zero.
  - M5 ally coverage: 36 directed same-team source/target co-occurrence combinations; maximum Ravion→Lily May = 7 matches; four combinations reach five; none reaches ten. All 10 ally interaction records lack beneficiary-capability annotations. Co-occurrence is not evidence that an interaction triggered; no M5 effect estimate/model was fitted.
  - M6 opponent coverage: 47 directed cross-side source/target co-occurrence combinations; maximum Lily May→Solise = 10 matches; five reach five; one reaches ten. No opponent-vulnerability annotations or activation/target telemetry are available to establish target eligibility or triggering; no M6 model was fitted.
  - The approximately 50 reserved unrecorded matches were not accessed, entered or used. No persistent analysis artifact was created.
- Evidence / corrections: the corrected in-memory analysis reproduced the established M3 metrics to the previously reported precision. The pair-summary SQL alias issue and first M3 prototype slot/fold-indexing issue were resolved before finalizing results; neither changed source data. The final repository check before this write confirmed the prior development HEAD and Handoff blob were unchanged.
- Decision: M4 does not demonstrate incremental predictive value beyond M3 on this sample; its pooled primary metrics are worse. M5 and M6 are NO-GO for predictive interaction estimation with current profile coverage, missing beneficiary/opponent annotations and absence of combat activation/target telemetry. Do not infer synergy/counter from co-occurrence. M3 remains provisional and is not frozen.
- Scope protection: read-only Supabase queries and offline computation plus this user-approved Handoff documentation update only. No Supabase writes/schema changes, application code, prediction rows, reserved test set, V4 data, hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- Next single action: await the user's decision on the next analytical phase. Do not freeze a model, access the reserved independent test set or begin production implementation without separate authorization.

## 35. M3 diagnostic analysis — 2026-11-26

### ACTION 0029 — Complete read-only M3 diagnostic analysis
- Started: 2026-11-26
- Task / phase: 3v3 Showdown empirical evaluation / M3 diagnostics
- Status: COMPLETED — read-only SQL extraction and offline diagnostics; Handoff synchronization approved by the user
- Purpose: assess the stability, calibration, prediction concentration and draft-slot reliance of the provisional M3 model before deciding whether it is useful for experimental draft evaluation.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; approved historical matches and hero selections; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `8c4234c7d5d933c192fc52744213ceff2b9aa226`; Handoff blob SHA `9d48e946daf970bef2ea0c3d99fb7b3c4029f7e9`; user approved read-only M3 diagnostic analysis and then approved this Handoff update/commit.
- Operation: re-extracted the approved complete-order historical sample using read-only queries; reconstructed the established global slots and three expanding chronological folds; refit M3 with training-only map, class-by-slot and hero-by-slot features at fixed L2 lambda=0.1; generated the 910 out-of-fold predictions; calculated fold metrics, calibration and probability concentration; ran 300 slot permutations per global slot per fold.
- Result:
  - Revalidated 1,421 matches, six distinct picks per match and 110 observed heroes; folds remained 511/270, 781/366 and 1,147/274 (train/validation), totaling 910 OOF predictions.
  - The first transient in-memory prototype incorrectly assigned the intercept the same feature index as the first category. That output was discarded. After assigning the intercept its own index, the corrected fit reproduced M0 and M3 to the previously reported precision. No persistent analysis artifact or source-data change resulted from the prototype defect.
  - M3 fold log loss/Brier/accuracy: 0.688672/0.247710/54.07%; 0.690504/0.248615/54.37%; 0.683992/0.245435/55.11%. Pooled M3 remained log loss 0.687999, Brier 0.247389 and accuracy 54.51%.
  - Mean predicted Blue win probability was 55.69%, compared with observed Blue win rate 53.63%, a +2.06 percentage-point calibration-in-the-large difference. M3 overpredicted Blue in folds 1 and 2 and underpredicted in fold 3.
  - Prediction distribution: 84.5% between 0.40 and 0.60; 15.5% at least 0.60; only two predictions above 0.70; none above 0.80.
  - Slot permutation diagnostics used 300 permutations for each global pick slot in each fold. Most slot effects were small and not uniform; Blue pick 3 showed no consistent positive contribution. These are model-reliance diagnostics, not causal effects.
  - The approximately 50 reserved unrecorded matches were not accessed or used. No Supabase writes, code changes, prediction-row changes, persistent artifacts, model freeze or production implementation occurred.
- Evidence: corrected in-memory fit reproduced the established M0/M3 pooled metrics; 910 OOF predictions and fold-level diagnostic outputs were calculated on the same validated sample and chronological folds.
- Decision: M3 is reproducible but remains a weak provisional discriminator. Prediction probabilities cluster near 0.5 and calibration changes across time folds; slot reliance is small/non-uniform. M3 may be considered for experimental complete-draft evaluation only, not next-pick recommendations or reliable hero ranking. Previously recorded paired intervals still do not establish conclusive improvement over M0. Do not freeze or deploy M3 based on these diagnostics.
- Scope protection: read-only Supabase extraction and offline computation plus this user-approved Handoff update only. No Supabase schema/data writes, application code, prediction rows, reserved test set, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- Next single action: await the user's decision on the next analytical phase; keep the reserved independent test set untouched and do not freeze, deploy or implement a model without separate authorization.



## 36. M3 hero-effect stability analysis — 2026-11-26

### ACTION 0030 — Complete read-only M3 hero-effect stability analysis
- Started: 2026-11-26
- Task / phase: 3v3 Showdown empirical evaluation / M3 hero-effect stability across chronological windows and within-window sampling perturbations
- Status: COMPLETED — read-only SQL extraction and offline refitting/subsampling; Handoff synchronization approved by the user
- Purpose: determine whether the provisional M3 hero-by-draft-slot effects are stable enough to support interpretation or ranking, separating within-period sampling stability from changes across chronological training windows.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; approved historical match and hero-selection records; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `38fc51e7bc021147385b4e78277de1ee7770635e`; Handoff blob SHA `84e795f47f0eb3a82ee69d2e61e9ba03dbceb4ce`. The current development HEAD and full Handoff were re-fetched before this documentation update and matched the expected base. User approved the read-only stability analysis and this Handoff update/commit.
- Operation: re-extracted the approved complete-order sample with read-only SELECTs; reconstructed global slots Blue 1, Red 1, Red 2, Blue 2, Blue 3, Red 3; refit M3 independently on the same three expanding chronological training windows using training-only map, class-by-slot and hero-by-slot encoders, fixed L2 lambda=0.1 and an unpenalized intercept. Compared side-adjusted hero-effect ranks and signs across folds. Ran 35 deterministic-seed 80%-without-replacement training subsamples per fold (105 total), refitting the same M3 specification and fixed penalty.
- Result:
  - Revalidated 1,421 approved complete-order matches, six distinct picks per match and 110 observed heroes; the same folds remained 511/270, 781/366 and 1,147/274 (train/validation), totaling 910 OOF predictions.
  - The corrected M3 fit reproduced the established fold metrics: fold 1 log loss/Brier/accuracy 0.688672/0.247710/54.07%; fold 2 0.690504/0.248615/54.37%; fold 3 0.683992/0.245435/55.11%. Pooled metrics remained 0.687999/0.247389/54.51%. Maximum gradient was below 4.7e-8.
  - For comparability of own-team effects, Red-slot coefficients were sign-reversed because the model predicts Blue wins; thus positive side-adjusted values indicate association with the picking side's win. Across the six global slots, cross-fold Spearman rank correlations ranged from 0.602 to 0.902. Pairwise top-10 overlap ranged from 3/10 to 8/10. Among heroes represented in all three training windows for a given slot, 55/73 to 81/101 retained the same side-adjusted effect sign across all three windows.
  - Within-window subsampling used 35 independent deterministic-seed samples per fold, each retaining 80% of that fold's training matches without replacement. Across slot/fold summaries, median rank correlation to the full-window fit ranged from 0.867 to 0.932; 10th–90th percentile ranges were 0.837–0.951. Mean per-hero sign agreement ranged from 0.862 to 0.933.
  - These subsampling and cross-fold comparisons are stability diagnostics, not bootstrap confidence intervals, p-values, significance tests or proof of generalization to future periods. The coefficients are conditional associations in the fitted model, not causal hero effects.
  - The approximately 50 reserved unrecorded matches were not accessed, entered or used. No persistent analysis artifact was created.
- Evidence / corrections: an initial SQL parser expected a top-level array but the aggregate returned a one-row wrapper containing the JSON array; the parser was corrected. The first in-memory prototype scaled the L2 penalty by training-row count and failed to reproduce established M3 metrics; that output was discarded. The corrected objective reproduced the recorded fold metrics. No source data was changed. A few script syntax errors were rejected before execution and had no effect.
- Decision: M3 hero effects are reasonably stable to sampling perturbations within a given period but shift moderately across chronological training windows. Effects are draft-slot- and time-dependent and do not support a universal hero-strength ranking. M3 remains weak and provisional; the previously recorded uncertainty about improvement over M0 is unchanged. Do not freeze or deploy M3 based on this analysis.
- Scope protection: read-only Supabase extraction and offline computation plus this user-approved Handoff documentation update only. No Supabase writes/schema changes, application code, prediction rows, reserved test set, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- Next single action: await the user's decision on the next analytical phase; keep the reserved independent test set untouched and do not freeze, deploy or implement a model without separate authorization.



## 37. M3 calibration analysis — 2026-11-27

### ACTION 0031 — Complete read-only M3 calibration analysis
- Started: 2026-11-27
- Task / phase: 3v3 Showdown empirical evaluation / M3 temporal calibration and prior-fold intercept-only recalibration diagnostic
- Status: COMPLETED — read-only SQL extraction and offline calibration analysis; Handoff synchronization approved by the user
- Purpose: determine whether the provisional M3 probability estimates are calibrated across chronological validation windows and whether a simple correction estimated only from earlier out-of-fold outcomes transfers to a later window.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; `public.ss_matches`, `public.ss_match_heroes`, `public.ss_heroes`; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `298bb9e79de87c92e0558deb0a7d3a7cdfb0a9fa`; Handoff blob SHA `94fa4b2070fca83ac54224f92880df4f2595800a`. The current development branch was compared with the recorded HEAD immediately before the documentation update and was identical (ahead 0 / behind 0). User approved the read-only calibration analysis and then approved this single-file Handoff commit.
- Operation: re-extracted the approved complete-order historical sample with read-only SELECTs; reconstructed global slots Blue 1, Red 1, Red 2, Blue 2, Blue 3, Red 3; refit the fixed M3 specification at L2 lambda=0.1; calculated fold and pooled calibration, equal-count reliability deciles, and a sequential intercept-only logistic recalibration using only earlier OOF outcomes to adjust the next fold. Used paired 2,000-resample bootstrap intervals for adjusted-minus-raw log loss and Brier.
- Result:
  - Revalidated 1,421 approved complete-order matches and generated 910 OOF predictions across the same expanding chronological folds: 511/270, 781/366 and 1,147/274 (train/validation).
  - The fixed M3 specification used training-only map, official class-by-global-slot and hero-identity-by-global-slot features; L2 lambda=0.1; unpenalized intercept. The corrected objective reproduced previously recorded OOF metrics to reported precision. The final optimizer run reached its 1,000-iteration cap; maximum gradient residuals by fold were approximately 5.2e-8, 1.03e-6 and 2.36e-6. This is a consistency check against recorded predictions/metrics, not a claim that every fit met the earlier strict gradient tolerance.
  - Calibration-in-the-large (mean predicted Blue probability minus observed Blue win rate): fold 1 +3.00 percentage points (57.45% vs 54.44%); fold 2 +4.14 pp (56.33% vs 52.19%); fold 3 -1.65 pp (53.09% vs 54.74%); pooled +2.06 pp (55.69% vs 53.63%).
  - Pooled M3 metrics: log loss 0.6879996, Brier 0.2473894, accuracy 54.51%, AUC 0.5539. Equal-count reliability deciles showed non-monotonic observed rates and local deviations between predicted and observed outcomes.
  - Sequential intercept-only logistic recalibration: fold 2 used fold 1 OOF outcomes, yielding offset -0.12294 logit; fold 2 log loss/Brier changed from 0.690504/0.248615 to 0.687265/0.247040. Fold 3 used folds 1+2 OOF outcomes, yielding offset -0.14903; fold 3 metrics changed from 0.683992/0.245435 to 0.689212/0.248031.
  - Paired 2,000-resample bootstrap 95% percentile intervals for adjusted-minus-raw metrics included zero in both folds: fold 2 log loss [-0.00990, 0.00320], Brier [-0.00489, 0.00163]; fold 3 log loss [-0.00334, 0.01406], Brier [-0.00166, 0.00695]. Intercept-only adjustment does not change AUC/ranking but can change threshold-based accuracy.
  - An initial prototype used incorrect L2 scaling and was discarded. A subsequent tool execution timed out without persistent effects; the corrected objective was rerun. No tuning or alternate model was performed.
  - The approximately 50 reserved unrecorded matches were not accessed, entered or used. No persistent analysis artifact was created.
- Evidence: read-only extraction returned and validated 1,421 rows; the corrected fixed-specification fit reproduced established OOF metrics to reported precision; calibration and sequential adjustment diagnostics were calculated on the same 910 OOF predictions.
- Decision: M3's calibration direction changes across chronological windows. A prior-fold intercept-only correction improved fold 2 point metrics but worsened fold 3; paired bootstrap intervals include zero in both folds. No recalibration method or parameter is approved. M3 remains weak and provisional; do not freeze or deploy it based on this analysis.
- Scope protection: read-only Supabase SELECTs and offline computation plus this user-approved Handoff documentation update only. No Supabase writes/schema changes, application code, prediction rows, reserved test set, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- Next single action: await the user's decision on the next analytical phase; keep the reserved independent test set untouched and do not freeze, deploy or implement a model without separate authorization.



## 38. M3 day-level robustness analysis — 2026-11-27

### ACTION 0032 — Complete read-only M3 day-level robustness analysis
- Started: 2026-11-27
- Task / phase: 3v3 Showdown empirical evaluation / day-level robustness of the provisional M3 advantage over the M0 side baseline
- Status: COMPLETED — read-only SQL extraction and offline OOF diagnostics; this Handoff synchronization was approved by the user
- Purpose: check whether the pooled M3 improvement over M0 is concentrated in one validation day or persists across daily validation slices and leave-one-day-out comparisons.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; `public.ss_matches`, `public.ss_match_heroes`, `public.ss_heroes`; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `b3d0242a858369f4601a9087a18dd4d69aae322a`; Handoff blob SHA `bd1d379a54b0a474cd3b44a3730d8724824837d1`. The branch HEAD and Handoff blob were re-fetched immediately before this update and matched the expected base. User approved this single-file Handoff update.
- Operation: re-extracted the approved complete-order sample with read-only SELECTs; reconstructed the established six global pick slots; refit the fixed M3 specification on the same three expanding chronological folds; compared M3 and M0 log loss/Brier by validation day; ran leave-one-day-out pooled comparisons and a paired day-cluster bootstrap. No model tuning or specification changes were performed.
- Result:
  - Revalidated 1,421 approved matches with six distinct picks and complete draft order on both sides. Generated 910 OOF predictions over the same folds: 511/270, 781/366 and 1,147/274 (train/validation).
  - The fixed M3 model used training-only map, official class-by-global-slot and hero-identity-by-global-slot features; L2 lambda=0.1 under the established average-loss regularization scale; unpenalized intercept. The corrected fit reproduced pooled M0/M3 and fold M3 metrics to reported precision. The optimizer reached its 1,000-iteration cap in each fold; maximum gradient residuals were approximately 2.40e-7, 1.03e-6 and 2.36e-6. This is a metric/prediction consistency check, not a claim that every fit met the strict 1e-7 tolerance.
  - Pooled OOF M0: log loss 0.692305, Brier 0.249568. M3: log loss 0.6879996, Brier 0.2473894, accuracy 54.51%, AUC 0.5539. M3-minus-M0 differences: -0.004305 log loss and -0.002178 Brier.
  - Daily M3-minus-M0 log loss/Brier differences: Nov 20 (n=152) +0.000677/+0.000308; Nov 21 (n=118) -0.006506/-0.003301; Nov 22 (n=181) -0.005648/-0.002749; Nov 23 (n=185) -0.005140/-0.002729; Nov 24 (n=188) -0.003513/-0.001774; Nov 25 (n=86) -0.007205/-0.003533. Negative differences favor M3. Both primary metrics improved on five of six days; Nov 20 was a small deterioration.
  - Leave-one-day-out pooled M3-minus-M0 log-loss differences, omitting Nov 20 through Nov 25 respectively: -0.005305, -0.003978, -0.003972, -0.004092, -0.004512 and -0.004003. Corresponding Brier differences: -0.002677, -0.002011, -0.002037, -0.002038, -0.002284 and -0.002037. All six omissions retained the M3 advantage on both metrics.
  - Paired day-cluster bootstrap: six observed validation days resampled with replacement, 20,000 replicates, retaining match-count weighting within sampled days. Conditional 95% percentile intervals for M3-minus-M0 were [-0.006074, -0.002188] for log loss and [-0.003070, -0.001145] for Brier. The exact one-sided sign test for improvement on at least five of six days gives p=0.109.
  - The bootstrap conditions on the existing OOF predictions and does not refit models inside resamples. Six day clusters are too few to establish robust uncertainty about future periods; the result is evidence against one-day concentration, not proof of future generalization.
  - Early offline fitting attempts did not reproduce established M3 metrics because of regularization scaling / L-BFGS two-loop implementation issues; those outputs were discarded. After correcting the optimizer and using the established regularization scale, pooled M0/M3 and fold M3 metrics reproduced recorded values. No faulty prototype output was accepted.
  - The approximately 50 reserved unrecorded matches were not accessed, entered or used. No persistent analysis artifact was created.
- Evidence: read-only extraction validated 1,421 rows; corrected fixed-specification refit reproduced established pooled M0/M3 and fold M3 metrics; day-level, leave-one-day-out and six-cluster bootstrap diagnostics were calculated on the same 910 OOF predictions.
- Decision: the pooled M3 advantage is not concentrated in one validation day and remains when any single validation day is omitted. This strengthens within-sample robustness evidence, but six day clusters and conditional bootstrap uncertainty do not establish future-period reliability. M3 remains provisional; no model freeze, recalibration or deployment is approved.
- Scope protection: read-only Supabase SELECTs and offline computation plus this user-approved Handoff update only. No Supabase writes/schema changes, application code, prediction rows, reserved test set, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- Next single action: continue read-only evaluation of the practical decision value of M3 on already-recorded complete drafts, without changing the model specification or using the reserved independent test set. Do not freeze, recalibrate, deploy or begin production implementation without separate authorization.

## 39. M3 practical decision-value analysis — 2026-11-27

### ACTION 0033 — Complete read-only M3 practical decision-value analysis
- Started: 2026-11-27
- Task / phase: 3v3 Showdown empirical evaluation / practical usefulness of M3 confidence and directional predictions on already-recorded complete drafts
- Status: COMPLETED — read-only SQL extraction and offline OOF diagnostics; Handoff synchronization approved by the user
- Purpose: determine whether M3's probability spread provides useful confidence separation or actionable two-sided draft direction, beyond its pooled proper-score comparison with M0.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; `public.ss_matches`, `public.ss_match_heroes`, `public.ss_heroes`; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `3cdd54ccf12ab2cf28ad2637278c196b92ec3b48`; Handoff blob SHA `69442fc8aabcc794fa9b47728aaa054539bb726e`. The current branch HEAD and full Handoff were re-fetched before this approved documentation update and matched the expected base. User approved this single-file Handoff update.
- Operation: re-extracted the approved complete-order historical sample using read-only SELECTs; reconstructed the established global slots and the same three expanding chronological folds; refit the unchanged M3 specification at fixed L2 lambda=0.1; inspected prediction distribution, directional thresholds, proper scores on confidence-selected subsets and empirical outcome rates across confidence bands/deciles. No tuning or specification changes were performed.
- Result:
  - Revalidated 1,421 approved complete-order matches, six distinct picks per match, and generated 910 OOF predictions over the same folds: 511/270, 781/366 and 1,147/274 (train/validation).
  - The unchanged M3 specification used training-only map, official class-by-global-slot and hero-identity-by-global-slot features; L2 lambda=0.1; unpenalized intercept. Optimizer runs reached the 1,000-iteration cap; maximum gradient residuals were approximately 2.40e-7, 1.03e-6 and 2.36e-6. The corrected fit reproduced established metrics; this is a consistency check, not a claim that every fit met the strict 1e-7 tolerance.
  - Predicted Blue probabilities: min 0.40256, p10 0.50331, median 0.55372, p90 0.61777, max 0.71526. 84.51% fell in [0.40, 0.60].
  - At p>=0.50, Blue was selected in 830/910 cases (91.21%; 54.46% accuracy), while Red was selected in 80/910 (8.79%; 55.0% accuracy). At p>=0.525, 694 Blue calls had 56.63% accuracy and 19 Red calls at p<=0.475 had 57.89%. At p>=0.55, 484 Blue calls had 58.88% accuracy but only four Red calls remained (25%). At p>=0.575, 295 Blue calls had 56.95% accuracy and one Red call remained. At p>=0.60, there were 141 Blue calls (56.03% accuracy) and no Red calls. More extreme threshold counts were too small for inference.
  - Proper scores on confidence-selected subsets: for |p-0.5|>=0.02 (n=753), M3 log loss/Brier 0.686713/0.246738 versus M0 0.688023/0.247438; for >=0.05 (n=488), M3 0.683120/0.244920 versus M0 0.679029/0.242965; for >=0.10 (n=141), M3 0.697326/0.251793 versus M0 0.686301/0.246581; for >=0.15 (n=28), M3 0.745215/0.274793 versus M0 0.702203/0.254486. Thus the small advantage at the broadest band does not persist in more selective, higher-confidence subsets.
  - Confidence-band outcomes were non-monotonic. For |p-0.5| bands 0.00–0.02, 0.02–0.05, 0.05–0.10, 0.10–0.15, 0.15–0.20 and 0.20–0.30, sample sizes were 157, 265, 347, 113, 26 and 2; observed Blue win rates were 45.22%, 48.68%, 60.23%, 57.52%, 46.15% and 100%. The last two bands are too small for inference. Probability deciles were also non-monotonic; the top decile had mean predicted Blue probability 0.6426 and observed Blue win rate 54.95%.
  - An earlier broad threshold summary showed 91.21% Blue direction calls; accuracy in higher Blue-threshold subsets does not establish a useful draft-selection policy because the model rarely selects Red and the baseline itself is Blue-skewed.
  - The approximately 50 reserved unrecorded matches were not accessed, entered or used. No persistent analysis artifact was created.
- Evidence: read-only extraction validated 1,421 matches; corrected unchanged-specification fit reproduced established OOF metrics; threshold, subset proper-score and confidence-bin diagnostics were computed on the same 910 OOF predictions.
- Decision: M3's small pooled probabilistic advantage does not translate into robust confidence gating or balanced directional selection. Higher-confidence subsets do not consistently outperform M0 on log loss/Brier, and observed outcomes across confidence bands are non-monotonic. M3 is not suitable as a next-pick recommender, reliable hero ranking or strong draft-selection filter. Keep M3 provisional; no recalibration, model freeze or deployment is approved.
- Scope protection: read-only Supabase SELECTs and offline computation plus this user-approved Handoff update only. No Supabase writes/schema changes, application code, prediction rows, reserved test set, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- Next single action: continue read-only evaluation of the same approved empirical model goal on already-recorded data only, focusing on remaining validity limitations before any model-freeze discussion. Keep the reserved independent test set untouched; do not change M3, recalibrate, freeze, deploy or implement production changes without separate authorization.

## 40. Complete-order exclusion sensitivity check — 2026-11-27

### ACTION 0034 — Complete read-only check of four approved matches with unknown draft order
- Started: 2026-11-27
- Task / phase: 3v3 Showdown empirical evaluation / assess whether excluding approved matches with unknown per-side draft order materially shifts the observed side outcome balance.
- Status: COMPLETED — read-only Supabase metadata and hero-row aggregation; Handoff synchronization approved by the user.
- Purpose: quantify the observed outcome composition of the four approved matches excluded from the 1,421-match complete-order M0–M3 sample, while preserving the restriction against inferring unknown pick order.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; `public.ss_matches`, `public.ss_match_heroes`, `public.ss_themes`; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `534fe8c2ceba9b663ff45ba6d4fb71254e45c625`; Handoff blob SHA `1f8b1a579436f79a3da637023a3dcd933bb96a1b`. Branch `main` was separately fetched and left unchanged. The full Handoff, Section 10 and latest ACTION 0033 were read before this approved update.
- Operation: used read-only SQL to group approved match rows by status, draft-known flags, winner and map, while aggregating per-match hero-row counts and distinct picks. No draft order was inferred for matches whose order-known flags were false.
- Result:
  - The database contained 1,425 approved matches. 1,421 had both `blue_draft_known=true` and `red_draft_known=true`; four had both flags false. No partial-known-order group appeared in this grouped result.
  - All four incomplete-order matches nevertheless had six distinct hero picks. Two were won by Blue and two by Red.
  - Their played_at dates ranged from Nov 14 to Nov 17, 2026. Three were on Top Defender and one on Siegebreaker.
  - Complete-order sample Blue win rate: 782/1,421 = 55.03%. Including all four incomplete-order matches: 784/1,425 = 55.02%. The overall side balance is essentially unchanged.
  - Because exact global pick slots are unavailable for these four matches, this comparison cannot measure their effect on hero-by-slot estimates or M3 prediction quality. Their early chronology and map concentration remain potential coverage limitations.
- Evidence: SQL grouped results reported counts by approval status, known-order flags, winner and map, plus per-match six-distinct-pick validation; the complete-order and all-approved Blue win rates were calculated from those counts.
- Decision: the four excluded matches do not materially change the overall Blue-side baseline. Keep them out of the slot-based M0–M3 evaluation unless their true pick order can be recovered from a trustworthy source; do not fabricate or infer the missing order.
- Scope protection: read-only Supabase SELECTs and offline arithmetic plus this user-approved Handoff update only. No Supabase writes/schema changes, application code, prediction rows, reserved independent test set, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified. The approximately 50 unrecorded matches were not accessed.
- Next single action: continue read-only assessment of remaining validity limits of the same empirical Showdown model using already-recorded data only. Keep the approximately 50 unrecorded matches reserved; do not change M3, recalibrate, freeze, deploy or implement production changes without separate authorization.


## 41. Player-identifiability and Phantimal context audit — 2026-11-27

### ACTION 0035 — Complete read-only player-identifiability and Phantimal context audit
- Started: 2026-11-27
- Task / phase: 3v3 Showdown empirical evaluation / remaining validity limitations and candidate match-context feature coverage
- Status: COMPLETED — read-only schema inspection and aggregate SQL analysis; this single-file Handoff synchronization is approved by the user
- Purpose: determine whether recorded matches contain usable player identifiers and assess whether side-specific Phantimal fields have sufficient coverage and variation to justify a separate out-of-sample incremental-value test.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; public match, hero, and map metadata; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `d18eef27ebacaa2f03c7d2342eda01644d07dbd7`; `main` HEAD `35fc677aa099265aaa89083d97a40254a1f4587d`; Handoff blob SHA `bbde96e1472452623883d56def7ca2a990e05092`. Full Handoff, Section 10 and ACTION 0034 were re-fetched/read before the documentation update.
- Operation: inspected relevant public table columns and ran read-only aggregate queries on approved matches with complete order for both sides and six distinct hero picks. Checked player/submitter metadata coverage, side-specific Phantimal coverage and category/map/time support, and exact ordered matchup repetition. No model was fitted.
- Result:
  - The match schema contains no player/account identifier columns. `submitter_name` is populated in only 13/1,421 complete-order matches and has seven distinct non-empty values; it cannot serve as a reliable player identifier or adjustment variable.
  - Both side-specific Phantimal fields are populated for all 1,421 records. Five common categories appear across all five maps. Celestial and Hypogean observations are confined to Tranquil Grounds on Nov 11–12 and have very small support, making their effects inseparable from that narrow map/time slice in this sample.
  - There are 1,420 distinct exact ordered matchups across 1,421 records; only one exact matchup is repeated. Repeated identical matchups do not dominate the sample.
  - The audit did not fit M3+Phantimal or estimate causal effects. No category win-rate interpretation is asserted.
  - The approximately 50 reserved unrecorded matches were not accessed, entered or used. No persistent analysis artifact was created.
- Evidence: schema inspection and read-only SQL aggregate outputs confirmed the field coverage, category/map/time support and exact-matchup counts.
- Decision: current data do not support player-level adjustment. Phantimal is a candidate contextual feature block for a separate, fixed-split incremental-value test against M3, but the sparse categories and map/time confounding must be made explicit. The audit alone does not establish predictive value.
- Scope protection: read-only schema inspection/SELECTs and this user-approved Handoff documentation update only. No Supabase writes/schema changes, application code, prediction rows, reserved independent test set, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- Next single action: perform a read-only fixed-split comparison of unchanged M3 against M3 plus side-specific Phantimal context, retaining the established chronological folds and reporting unseen/sparse category behavior. Do not tune on validation outcomes, use the reserved independent test set, freeze, recalibrate or deploy without separate authorization.



## 42. M3 vs M3 + side-specific Phantimal comparison — 2026-11-27

### ACTION 0036 — Complete read-only M3 vs M3 + Phantimal fixed-split comparison
- Started: 2026-11-27
- Task / phase: 3v3 Showdown empirical evaluation / test incremental predictive value of side-specific Phantimal context beyond the unchanged M3 model
- Status: COMPLETED — read-only Supabase extraction and offline OOF comparison; this single-file Handoff synchronization was approved by the user
- Purpose: determine whether the fully populated Blue/Red Phantimal fields add out-of-sample predictive signal beyond the established M3 map, class-by-slot and hero-by-slot feature blocks.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; `public.ss_matches`, `public.ss_match_heroes`, `public.ss_heroes`; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `11316233f54e78e51ee428376f3fa38998f8d7b8`; main HEAD `35fc677aa099265aaa89083d97a40254a1f4587d`; Handoff blob SHA `7fa885b1b2e609bbd818fea298a61d4d53d151cb`. The current branch/file state and full Handoff were re-fetched before this documentation update. User approved this single-file update.
- Operation: performed read-only SELECT extraction of the approved complete-order sample; reconstructed the established six global pick slots; fit unchanged M3 and M3+Phantimal with the same chronological folds and fixed regularization; compared pooled/fold OOF metrics and ran paired-match and day-cluster bootstrap sensitivity checks. No tuning was performed.
- Result:
  - Revalidated 1,421 approved complete-order matches with six distinct hero picks; generated 910 OOF predictions over the same folds: 511/270, 781/366 and 1,147/274 train/validation.
  - M3 remained unchanged: training-only map, official class-by-global-slot and hero-identity-by-global-slot full one-hot indicators; L2 lambda=0.1 under the established average-loss regularization scale; unpenalized intercept. M3+Phantimal added separate training-only full one-hot indicators for `blue_phantimal` and `red_phantimal`. No hyperparameter/feature tuning was performed.
  - The corrected implementation reproduced the established first-fold M3 log loss/Brier (0.688672/0.247710), confirming the full one-hot parameterization. Earlier attempts timed out or used incompatible reference-category encoding and were discarded. The final fixed-specification comparison had maximum gradient residual below approximately 1.1e-7.
  - Pooled OOF M3: log loss 0.687999, Brier 0.247389, accuracy 54.51%, AUC 0.5539. M3+Phantimal: log loss 0.685838, Brier 0.246332, accuracy 55.38%, AUC 0.5608. Both primary proper-score point estimates improved in all three chronological folds.
  - Paired-match bootstrap (10,000 resamples) and day-cluster bootstrap (six validation days, 20,000 resamples) gave 95% intervals including zero for both log-loss and Brier differences. Both primary metrics improved on five of six validation days; one day showed deterioration. Leave-one-day-out pooled point differences remained in the augmented model's favor. Bootstrap diagnostics condition on fixed OOF predictions and do not refit models inside resamples.
  - Five common Phantimal categories appear across all five maps. Celestial and Hypogean are rare, confined to Tranquil Grounds on Nov 11–12, and absent from validation. No unseen Phantimal category occurred in validation. Their effects cannot be independently validated or separated from the narrow map/time slice.
  - The approximately 50 reserved unrecorded matches were not accessed, entered or used. No persistent analysis artifact was created.
- Evidence: read-only extraction validated 1,421 rows; fixed-fold fits generated 910 OOF predictions; first-fold M3 metrics reproduced; pooled/fold metrics and 10,000 paired-match / 20,000 day-cluster bootstrap diagnostics were calculated.
- Decision: side-specific Phantimal features show consistent but small point-estimate improvements beyond M3; both bootstrap approaches include zero. This is promising but inconclusive and does not establish causality or sufficient evidence to freeze/deploy the feature. Keep M3 and M3+Phantimal experimental; no recalibration, model freeze or production implementation is approved.
- Scope protection: read-only Supabase SELECTs and offline computation plus this user-approved Handoff documentation update only. No Supabase writes/schema changes, application code, prediction rows, reserved independent test set, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- Next single action: perform a read-only sensitivity analysis of the sparse Celestial/Hypogean categories and their Tranquil Grounds / Nov 11–12 concentration, preserving the fixed chronological folds and reserved independent test set. Do not tune, recalibrate, freeze or deploy without separate authorization.


## 43. Sparse Phantimal category and map-time concentration sensitivity — 2026-11-27

### ACTION 0037 — Complete read-only sparse-category / map-time sensitivity analysis
- Started: 2026-11-27
- Task / phase: 3v3 Showdown empirical evaluation / determine whether the M3+Phantimal point-estimate improvement is dependent on sparse Celestial/Hypogean observations or their narrow Tranquil Grounds / Nov 11–12 concentration.
- Status: COMPLETED — read-only Supabase extraction and offline fixed-fold sensitivity analysis; this single-file Handoff synchronization was approved by the user.
- Purpose: assess whether rare Phantimal feature levels or the early map/time slice account for the small incremental point-estimate improvement reported in ACTION 0036.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; `public.ss_matches`, `public.ss_match_heroes`, `public.ss_heroes`; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `cabe22b7b77a6876e9ad0544f0a69aace1a203a9`; main HEAD `35fc677aa099265aaa89083d97a40254a1f4587d`; Handoff blob `dc10633b92459587d8f3df1e2fcd2a1177af9cf8`. Re-fetched the current branch refs and full Handoff and read Section 10 / ACTION 0036 before this update.
- Operation: re-extracted the approved complete-order sample with read-only SELECTs; reconstructed the established global slots and the same three expanding chronological folds; retained the fixed M3 specification, full one-hot side-specific common Phantimal features and L2 lambda=0.1. Compared common-category-only Phantimal, training-only removal of rare-category matches, and training-only removal of the full early Tranquil Grounds slice. No tuning; validation rows remained unchanged in exclusion variants.
- Result:
  - Revalidated 1,421 approved complete-order matches, six distinct picks and 910 OOF predictions across folds 511/270, 781/366 and 1,147/274 (train/validation).
  - Blue Phantimal support: Celestial 12, Hypogean 9; Red: Celestial 8, Hypogean 5. There were 27 matches with at least one rare-category observation. All rare observations occurred in Tranquil Grounds on Nov 11–12; the 53-match map/time slice contained 27 rare-category matches. Five common categories occur across all five maps; no rare category appeared in validation.
  - Common-category-only model (omit Celestial/Hypogean feature levels, retain all rows): log loss/Brier 0.68584073/0.24633359, accuracy 55.38%, AUC 0.560834. Unchanged M3: 0.68799957/0.24738945. Full Phantimal and common-only scores were nearly identical, so rare levels contribute negligibly to pooled scores.
  - Remove the 27 rare-category matches from training only (fold training sizes 484/754/1,120; all validation rows retained): M3 log loss/Brier 0.68777502/0.24728079; common-Phantimal 0.68563812/0.24624228. Both primary metrics improved in all three folds.
  - Remove all 53 Tranquil Grounds Nov 11–12 matches from training only (fold training sizes 458/728/1,094; all validation rows retained): M3 log loss/Brier 0.68751127/0.24715402; common-Phantimal 0.68535596/0.24610666. Both primary metrics improved in all three folds.
  - Paired-match bootstrap (10,000 resamples; conditional on fixed OOF predictions, without refitting) 95% intervals for augmented-minus-M3 differences included zero in every variant: common-only log loss [-0.0053980, 0.0011774], Brier [-0.0026392, 0.0005718]; remove-27 log loss [-0.0054482, 0.0010858], Brier [-0.0026542, 0.0005429]; remove-53 log loss [-0.0053571, 0.0010633], Brier [-0.0026134, 0.0005331].
  - The approximately 50 reserved unrecorded matches were not accessed, entered or used. No persistent analysis artifact was created.
- Evidence: read-only extraction and validation; fixed-fold model comparisons; category support counts; paired bootstrap diagnostics on fixed OOF predictions.
- Decision: the point-estimate improvement from common Phantimal indicators is not driven by rare Celestial/Hypogean levels or solely by the early Tranquil Grounds slice. The direction persists when rare-category matches and the full 53-match map/time slice are excluded from training. However, all paired-bootstrap intervals include zero; incremental value remains inconclusive. No causal claim, feature freeze, recalibration or deployment is approved.
- Transient corrections: a preliminary log-loss calculation with probabilities rounded to 0/1 was corrected using stable clipping; a bootstrap extraction that ordered Red picks incorrectly was discarded and re-extracted by `pick_order`; a preliminary AUC denominator error was discarded and recomputed correctly. Only final corrected outputs are recorded.
- Scope protection: read-only Supabase SELECTs and offline computation plus this user-approved Handoff update only. No Supabase writes/schema changes, application code, prediction rows, reserved independent test set, persistent analysis artifacts, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` branch were modified.
- Next single action: continue read-only evaluation of side-specific Phantimal associations across chronological folds and map support, using the same fixed specification and already-recorded matches only. Keep the approximately 50 unrecorded matches reserved; do not tune, freeze, recalibrate, deploy or implement production changes without separate authorization.


## 44. Side-specific Phantimal association stability audit — 2026-11-27

### ACTION 0038 — Descriptive fold- and map-stratified Phantimal association audit
- Started: 2026-11-27
- Task / phase: 3v3 Showdown empirical evaluation / assess whether side-specific Phantimal category associations are directionally stable across the established chronological validation folds and map strata.
- Status: COMPLETED — descriptive read-only aggregation of already-recorded validation matches; this single-file Handoff synchronization was approved by the user.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; approved records in `public.ss_matches` and associated existing match metadata; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `6d8fbb8012e8d0e0e54c5f3eaf46899a30097fc5`; main HEAD `35fc677aa099265aaa89083d97a40254a1f4587d`; Handoff blob `4144ef8aa6cd03a19a231a578f0513b999d58039`. Re-fetched branch refs and full Handoff and read Section 10 / ACTION 0037 before this update.
- Operation: read-only SELECTs to aggregate side-specific Phantimal category match counts, wins and win rates by existing validation fold, map and side, and compare rates with the corresponding side/fold or side/fold/map baseline. No model was fitted or refitted; no feature specification, folds or hyperparameters changed.
- Result:
  - Revalidated the established 1,421 approved complete-order sample and 910 validation matches over the three expanding folds (511/270, 781/366, 1,147/274 train/validation).
  - Blue category deviations from the side/fold baseline, folds 1–3: Graveborn +4.81/+12.68/+6.37 pp; Lightbearer -14.44/-2.19/-15.35 pp; Mauler -6.44/-1.12/-4.74 pp.
  - Red deviations, folds 1–3: Graveborn +5.87/-7.81/+0.90 pp; Mauler -0.91/+2.19/+4.74 pp; Wedge of Matter +7.33/+3.64/+1.06 pp; Wilder -12.22/-2.23/+1.80 pp. These are unadjusted descriptive deviations, not independent feature effects.
  - Within fold 2, Blue Lightbearer was -16.23 pp relative to the local fold/map/side baseline on Fierce Duel and +6.97 pp on Tactical Grounds. Red Graveborn was -25.00 pp on Fierce Duel and +3.75 pp on Tactical Grounds. Stratum support is limited in some cells.
  - Validation map coverage is poorly overlapped across time: fold 1 contains Fierce Duel only, fold 2 both Fierce Duel and Tactical Grounds, and fold 3 Tactical Grounds only. Thus map effects and calendar drift cannot be reliably separated with this fold structure.
- Evidence: direct read-only SQL aggregations of category counts, wins, rates and fold/map/side baselines. No inferential test or causal estimate was produced.
- Decision / interpretation: associations are side-dependent and vary by fold/map; the data do not support a universal category effect or a clean map-independent interpretation. This audit does not establish additional predictive value beyond ACTION 0036/0037. M3+Phantimal remains experimental and inconclusive; no feature freeze, recalibration or deployment is approved.
- Scope protection: no Supabase writes, model fit/refit, schema/application code/prediction-row changes or persistent analysis artifacts. The approximately 50 reserved unrecorded matches were not accessed, entered or used. V4/hero JSON, existing indicators, Tier List, TOP Picks and `main` were not modified.
- Next single action: assess whether existing chronological folds provide enough overlapping map/time support for a defensible map-adjusted Phantimal comparison; if not, document the identification limit and stop category-level inference. Use already-recorded matches only and preserve the reserved independent test set.


## 45. Map/time overlap and Phantimal identifiability audit — 2026-11-27

### ACTION 0039 — Read-only map/time overlap and category-support audit
- Started: 2026-11-27
- Task / phase: 3v3 Showdown empirical evaluation / determine whether the fixed chronological validation folds contain enough map/time overlap to support a defensible map-adjusted Phantimal comparison.
- Status: COMPLETED — read-only SQL aggregation of already-recorded approved matches; this single-file Handoff synchronization was approved by the user.
- Exact target: Supabase project `rwnbxhrkjjlfuljhwdpt`; `public.ss_matches` and associated existing match metadata; repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`.
- Inputs / prior state: development HEAD `1ccd96f03f18a06324feccd67c762f5222990e50`; main HEAD `35fc677aa099265aaa89083d97a40254a1f4587d`; Handoff blob `613ee7edf20007066b1be25aecad53c861b2894d`. Re-fetched branch refs and full Handoff and read Section 10 / ACTION 0038 before this update.
- Operation: read-only SELECTs grouped the 1,421 approved complete-order matches by chronological row position, date and map; a second read-only query counted side-specific Phantimal categories in the only validation date with both maps. No model fitting/refitting, tuning, feature changes or validation-fold changes.
- Result:
  - Revalidated 1,421 complete-order matches. Fold 1 validation (Nov 20–21; 270 matches) is Fierce Duel only. Fold 2 (Nov 22–23; 366 matches) includes Fierce Duel and Tactical Grounds: 144 Fierce Duel and 37 Tactical Grounds matches on Nov 22, followed by 185 Tactical Grounds matches on Nov 23. Fold 3 validation (Nov 24–25; 274 matches) is Tactical Grounds only.
  - The only same-day overlap between maps in validation is Nov 22: Fierce Duel positions 782–925 (144 matches) and Tactical Grounds positions 926–962 (37 matches).
  - Nov 22 Tactical Grounds category support is sparse: Blue Graveborn 5, Lightbearer 4, Mauler 2, Wilder 5, Wedge of Matter 21; Red Graveborn 4, Lightbearer 6, Mauler 3, Wilder 7, Wedge of Matter 17. Same-day Fierce Duel cells are larger, but remain observational.
- Evidence: date/map/fold count aggregation and Nov 22 side/category count aggregation. No predictive model, bootstrap, inferential test or causal estimate was produced.
- Decision / interpretation: map and calendar period are nearly separated in the chronological validation design. The single same-day overlap has only 37 Tactical Grounds matches and multiple side/category cells with 2–7 observations. This is insufficient support for stable map-adjusted category effects; additional category-level modeling would risk conflating map and temporal drift or fitting sparse cells. Stop category-level Phantimal effect estimation on this dataset. Prior M3+Phantimal fixed-split comparisons remain inconclusive and must not be reinterpreted as causal or independently map-adjusted effects.
- Scope protection: read-only SELECTs only. No Supabase writes/schema changes, model fitting/refitting, application code, prediction rows, persistent analysis artifacts, V4/hero JSON, existing indicators, Tier List, TOP Picks or `main` changes. The approximately 50 reserved unrecorded matches were not accessed, entered or used.
- Next single action: stop category-level Phantimal effect estimation on this dataset; continue only with read-only audit of other recorded-data limitations or model-validity questions that do not rely on unsupported category-by-map/time comparisons. Preserve the reserved independent test set.


## 46. Read-only Showdown match relationship analyzer — 2026-11-30

### ACTION 0040 — Add standalone offline match relationship analyzer
- Started: 2026-11-30
- Task / phase: 3v3 Showdown empirical analysis / add a repeatable, read-only offline analyzer for hero-level, ally-pair, opponent-matchup, map and global draft-slot associations in already-recorded matches.
- Status: CODE ADDED — standalone script committed to `development`; syntax and synthetic-fixture tests passed. Real database export has not yet been processed by this script.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`, file `scripts/analyze-showdown-matches.py`; Supabase project `rwnbxhrkjjlfuljhwdpt` is an optional read-only data source through its SQL export query.
- Inputs / prior state: before the code commit, development HEAD was `58d8fe51fe60b89ab3f3d5f1ed1f141168fbe2b6`, main HEAD was `35fc677aa099265aaa89083d97a40254a1f4587d`, and Handoff blob was `9e9b9c627223160622ab20123e1c2cbc6e5e2be4`. User approved the one-file script addition. Code commit: `02602308ba1d86abc01316b6073f0fec3ecd7322`.
- Operation: added a separate Python standard-library script. It accepts a JSON export containing matches, picks, heroes and themes; filters for approved, known-order, complete six-hero matches; produces descriptive hero and side win rates, ally-pair associations, opponent matchup associations, map summaries, hero-by-map associations and hero-by-global-slot effects; and fits a ridge-logistic association model. It prints a read-only SQL query with `--print-export-sql`. It does not connect to Supabase, write to the database, modify application indicators or create a production predictor.
- Result / verification:
  - Python syntax compilation passed.
  - Synthetic fixture with 60 matches completed and produced hero, ally, opponent, map and slot outputs; the optimizer converged.
  - Synthetic invalid/incomplete-order cases were excluded by validation.
  - Larger synthetic fixture with 1,421 matches, 40 heroes and five maps produced 1,926 model features; optimizer converged in 3,090 iterations with gradient residual approximately `1.973e-06` (runtime approximately 22.56 seconds).
  - `--print-export-sql` returned the expected read-only export query.
  - A read-only database check confirmed 1,425 approved matches; winner values `BLUE` (784) and `RED` (641); pick sides `BLUE`/ `RED` (4,275 each); and pick_order values 1, 2 and 3 (2,850 each). Earlier read-only validation established 1,421 approved complete-order six-hero matches and five map themes.
  - The script has not yet been run against the real JSON export. Synthetic results are not empirical findings about the recorded matches.
- Interpretation limits encoded in the report: associations are descriptive, not causal; ally-pair effects are symmetric and cannot identify which ally benefits more; opponent associations do not prove a mechanical counter; no positioning, target selection, skill activation or battle sequence can be inferred; map associations may be confounded with event period; in-sample fit is not predictive validation.
- Scope protection: only `scripts/analyze-showdown-matches.py` was added in the code commit. No existing JS indicator, HTML load order, CSS, Supabase schema/data, prediction rows, Tier List, TOP Picks, V4/hero JSON, reserved approximately 50-match independent test set or `main` branch was modified. The reserved matches were not accessed, entered or used.
- Next single action: obtain the approved-match JSON export using the script's read-only SQL and run the analyzer against that real export; report empirical outputs separately from synthetic tests. Do not tune, deploy or alter production indicators without separate approval.


## 47. Real-data Showdown match relationship analysis — 2026-11-30

### ACTION 0041 — Run offline match relationship analyzer on approved recorded matches
- Started: 2026-11-30
- Task / phase: 3v3 Showdown empirical analysis / execute the approved standalone analyzer against the already-recorded approved-match export and preserve its empirical findings and limits.
- Status: COMPLETED — real-data export validated, analyzer executed successfully, report generated locally; this Handoff update is separately approved and pending commit.
- Exact target: repository `ShifterAFK/smackdown-tracker`, branch `development`, Handoff `docs/AI_SESSION_HANDOFF.md`; local input `/mnt/data/showdown-matches-export.json`; local output `/mnt/data/showdown-match-analysis-report.json`; analyzer `scripts/analyze-showdown-matches.py`.
- Inputs / prior state: development HEAD `1e0b4eb8ca3bedccf0f91d95db951cc98dce5855`; Handoff blob `29b0a296b6ebcd6412a6fb583a5dd7691fad89e9`. Export was extracted from the user's pasted psql result and parsed as JSON. It contained 1,425 matches, 8,550 picks, 110 heroes and five themes; all 1,425 match IDs were unique and all matches had six pick rows.
- Operation: ran the standalone read-only analyzer against the JSON export. The filter included approved, complete-order matches with six distinct heroes and valid winner/theme; four approved matches with unknown draft order were excluded. No Supabase query or write was performed during this run.
- Result:
  - 1,421 matches analyzed; 4 unknown-order matches excluded. Map counts: Tranquil Grounds 115, Top Defender 206, Siegebreaker 190, Fierce Duel 414, Tactical Grounds 496.
  - Adjusted ridge-logistic model converged: 1,201 features, 3,170 iterations, maximum gradient residual `1.965e-06`; in-sample log loss `0.450455`. This is an in-sample fit diagnostic, not an out-of-sample metric or validation result.
  - Blue win rates by `theme_id`: Fierce Duel 55.8% (231/414; Wilson 95% CI 50.98–60.51%); Siegebreaker 60.53% (115/190; 53.43–67.20%); Tactical Grounds 51.81% (257/496; 47.42–56.18%); Top Defender 52.91% (109/206; 46.11–59.61%); Tranquil Grounds 60.87% (70/115; 51.74–69.30%). Map associations are observational and may be confounded by map rotation/time and draft composition. Use `theme_id`; do not infer map from `played_at`.
  - 110 hero profiles; appearances ranged from 9 to 174 (median 73); 89 heroes had at least 30 appearances. Raw win rates and adjusted hero coefficients are not a definitive strength ranking and remain confounded observational estimates.
  - 3,563 unique ally pairs; maximum support 13; 73 pairs had support at least 8, and all pair supports were below 20. All are weak signals. Ally coefficients are symmetric and cannot identify asymmetric benefit.
  - 4,209 unique directed opponent matchups; maximum support 16; 256 had support at least 8, and all supports were below 20. All are weak exploratory associations, not validated counters.
  - 359 hero-by-map effects and 398 hero-by-global-slot effects were produced; these are exploratory associations, not causal estimates.
  - The local report JSON is `/mnt/data/showdown-match-analysis-report.json` (3,430,141 bytes). It was not added to the repository.
- Evidence: export parsed successfully; analyzer process returned code 0; report JSON reloaded successfully; optimizer reported convergence and the above diagnostics. The executed local script copy differed from the committed copy only in a docstring description of the optimizer; executable logic lines matched, so do not claim byte-for-byte source identity.
- Decision / interpretation: the recorded matches yield descriptive individual, ally, opponent, map and slot associations, but repeated-pair support is too low for reliable pair conclusions. Co-occurrence and outcome associations do not establish causal synergy/counter or explain ability mechanics. No ability data was merged; no positioning, target selection, actual skill activation or battle sequence can be inferred. No out-of-sample predictive validation was performed; in-sample loss is not evidence of generalization. This is not a next-pick recommender, hero ranking or production draft filter.
- Scope protection: the approximately 50 reserved independent test matches were not accessed, entered or used. No Supabase write, application code, existing indicator, Tier List, TOP Picks, schema, V4/hero JSON or `main` change occurred. The analysis report remains a local artifact only.
- Next single action: interpret the match-level associations only as exploratory evidence and, if a later approved task requires it, compare them separately with the documented ability-mechanic layer without claiming that the abilities activated during these matches. Keep the reserved independent test set untouched.
