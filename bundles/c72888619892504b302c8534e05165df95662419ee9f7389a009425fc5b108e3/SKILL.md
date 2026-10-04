---
name: burn
description: Run every installed project-improvement reviewer and feature ideator against a codebase, then return verified findings and concrete change proposals.
---

# Burn

Run one exhaustive, read-only codebase review. Mirror `grill-with-docs`: invoke the required skills, let each skill perform its own method, then synthesize the results.

## 0. Isolate the invocation

The main-thread worker is only an invocation shell. Launch exactly one fresh Burn coordinator subagent with the repository path, user constraints, this skill path, and the marker `BURN_COORDINATOR=1`. The main thread must not map the repository, inspect the skill catalog, open child skills, dispatch reviewers, or read raw reports. It waits for the coordinator's complete final deliverable and presents it to the user.

When `BURN_COORDINATOR=1` is present, do not launch another Burn coordinator. That subagent performs sections 1–4 below. This single non-recursive boundary keeps orchestration and all child-skill work out of the main conversation context.

## 1. Map once

Run exactly one whole-codebase mapper in a fresh subagent. Prefer `wayfinder`; otherwise use the strongest available mapping skill such as `improve` or `codebase-design`.

Give the mapper only the repository path and exact mapper skill name/path. The mapper subagent must read that skill and its linked references, inspect the repository, and return a compact shared brief covering repository constraints, product surface, architecture, critical paths, trust boundaries, current failures, and verification commands.

**Complete when:** the brief gives every reviewer enough project context to work independently.

## 2. Build the burn ledger

Inspect only the live catalog metadata: canonical name, description, skill path, and invocation availability. The Burn coordinator must not open any child `SKILL.md` body or linked child-skill reference. Build an exhaustive ledger of every unique installed, invocable skill whose metadata indicates any of:

- correctness, bugs, debugging, investigation, test triage, QA, verification, CI failure analysis, or code review;
- code quality, maintainability, refactoring, architecture, domain modeling, dependency health, or developer experience;
- security, privacy, threat modeling, performance, reliability, accessibility, UX/design audit, product/feature critique, or documentation quality;
- product strategy, feature discovery, feature ideation, workflow design, opportunity exploration, positioning, specifications, or implementation-ready change shaping;
- stack-specific review, audit, testing, debugging, performance, or best-practice analysis for technologies present in the repository.

Use every matching invocable skill. Do not deduplicate skills merely because their coverage overlaps; independent methods are the point. Deduplicate only duplicate installations sharing the same canonical skill name. Exclude a skill marked user-invoked-only unless the user explicitly invoked it alongside Burn; record that invocation restriction as the reason.

Queue analysis, ideation, design exploration, specification, and change-shaping skills even when their normal output is an artifact; redirect that output to the durable Burn directory. Exclude from metadata only when a skill is solely for source implementation, migration execution, deployment, publishing, cleanup, setup, or external data mutation. Queue ambiguous candidates so a reviewer—not the coordinator—can read and classify them. Record every exclusion with its category-based reason.

Give every catalog entry a stable ledger ID and keep two separate fields: `selection` is `selected` or `excluded`; selected entries also have `run_status` of `queued`, `running`, `completed`, `completed-with-limitations`, `not-applicable`, or `blocked`. Freeze `catalog_total`, `selected_total`, and `excluded_total` before dispatch. Never reduce `selected_total` or retroactively exclude a selected skill after a reviewer reads it.

Read [references/skill-map.md](references/skill-map.md) for the minimum reviewer families. The live catalog is authoritative and may add more.

**Complete when:** every unique installed skill has `selection=selected` or `selection=excluded`, every exclusion has a metadata-based reason, and every available matching skill in every minimum family is selected.

## 3. Burn every queued skill

Choose a durable, gitignored report directory before dispatch: prefer the repository's existing local convention such as `.scratch/burn/<run-id>/`; otherwise use a designated durable workspace output directory. Verify and record its absolute path, that it exists and is writable, that it is outside `/tmp`, and that it is either ignored by the repository or is the designated workspace output location. Store the mapper brief, per-skill reports, ledger, candidate-disposition ledger, and consolidated report there. `/tmp` may be used only for disposable command output.

Use fresh-context subagents; when supported, spawn with no inherited turns. One reviewer task/run and one compact return equal exactly one stable ledger ID. Never batch several skills into one reviewer prompt or reuse a reviewer's conversation for another skill: both patterns can silently omit skills and contaminate their methods. Provide only the ledger ID, shared brief, repository path, exact skill name/path, unique durable report path, and Burn authority.

Assign every attempt a unique `reviewer_run_id` and exactly one `assigned_skill`. A reviewer may return a terminal result only for that skill and may never discharge another ledger entry. Retries get new run IDs attached to the same ledger ID. Nested helpers required by the skill remain part of that one run and do not count as independent Burn reviewers.

Burn authority keeps tracked source files and external systems unchanged while allowing reversible local assessment work: dev servers, builds, test caches, browsers/simulators, screenshots, scan artifacts, temporary mockups, and temporary specs inside the durable, gitignored run directory. Preserve any explicit user exclusions such as forbidden tools or commands.

Each reviewer subagent must:

1. Read its assigned `SKILL.md` completely and follow every required linked reference itself.
2. Decide whether the skill is an applicable reviewer for this repository.
3. Run the skill's assessment, ideation, or change-shaping method when applicable.
4. Write its full report to its unique durable path.
5. Return only `ledger_id`, `reviewer_run_id`, `skill`, `status`, `report_path`, finding counts by severity, `candidate_count`, `no_candidate_reason_present`, `blocker`, and a two-sentence summary. `blocker` contains the exact blocker only when `status=blocked` and is null otherwise.

Use this full-report contract in the durable report file:

```text
Skill used
Surfaces inspected
Commands/checks run
Verified findings with severity, evidence, impact, and remediation
Feature/change candidates: stable source ID `<canonical-skill>::C<n>`, name,
target user, problem, proposed workflow,
evidence, user/business value, affected surfaces, effort, dependencies/risks,
acceptance criteria, existing behavior to preserve, non-goals, regression checks
No-findings areas
Limitations
```

When there are zero candidates, the report must include an explicit evidence-based reason.

Run as many fresh reviewers concurrently as the host's remaining slots permit after accounting for the main invocation shell and Burn coordinator. `queued-missing`, `catch-up in progress`, `launched`, and similar labels are unfinished, never terminal.

The reviewer subagent—not the coordinator—reads mandatory workflow details. It runs every useful assessment or ideation phase and marks `completed-with-limitations` when only a later implementation, commit, deployment, publishing, or user-interview phase cannot run. It uses `blocked` only when no meaningful assessment or ideation can be performed and therefore reports zero findings. It marks `not-applicable` when the full skill is unrelated to the detected stack/artifacts. It records the exact reason in its report and continues every remaining skill.

The Burn coordinator reads compact returns only. It must not open child skill files or raw reviewer reports, and it must never author, repair, or replace a reviewer's report. Only the reviewer assigned to a ledger ID may write that report. A failed reviewer remains unfinished until retried; it can become `blocked` only through its assigned reviewer's exact blocker return. The coordinator owns the ledger and dispatch loop and must not delegate the whole workflow to another coordinator.

Before synthesis, mechanically verify all of these invariants:

- `catalog_total = selected_total + excluded_total`;
- `selected_total = completed + completed-with-limitations + not-applicable + blocked`;
- all totals are recomputed from immutable ledger records, never copied from summary counters;
- zero selected entries are queued, running, missing, launched, in catch-up, or unknown;
- every selected skill received its own reviewer run;
- every terminal entry has exactly one matching compact return and a non-empty report at its declared durable path;
- terminal, compact-return, and report-manifest counts reconcile by stable ledger ID, not display name;
- every `blocked` entry has zero findings and a non-empty `blocker`; every other entry has `blocker=null`;
- every feature/ideation skill produced concrete candidates or an evidence-based explanation for none.

If any invariant fails, continue dispatching/retrying. Do not synthesize, call the task successful, or tell the user Burn completed.

**Complete when:** every matched skill has a verified terminal result and the invariants pass.

## 4. Synthesize outside the root context

Only after the completion gate passes, dispatch a fresh synthesis subagent with the mapper brief, ledger, and durable report directory. The synthesizer reads all reviewer reports, reproduces every P0/P1 claim, spot-checks P2 evidence, merges duplicate root causes while preserving independent skill attribution, and builds a concrete change portfolio. It keeps defects, new product features, UX/workflow changes, engineering improvements, and stylistic preferences distinct.

The synthesizer must reconcile every source candidate ID to exactly one disposition: `included` in a named portfolio item, `merged-into:<portfolio-id>` as an overlapping duplicate, or `rejected` with an evidence-based reason. Verify `source_candidate_total = included_source_ids + merged_source_ids + rejected_source_ids` with zero unaccounted IDs. Preserve every originating skill attribution when candidates merge.

Before delivery, also verify `sum(candidate_count across all terminal compact returns) = source_candidate_total = number of unique source candidate IDs in the disposition appendix`. Reconcile these counts per stable ledger ID and originating skill. Any mismatch, duplicate ID, or missing ID blocks delivery.

The synthesizer writes the consolidated report, candidate-disposition ledger, and final burn ledger into the durable report directory, verifies their paths exist, and returns their paths, the final severity counts, any unverifiable claims removed, the executive verdict, the complete feature/change portfolio, and the complete source-candidate disposition appendix. The Burn coordinator re-runs all invariants from the returned structured data without opening raw reports, reads only the consolidated report, and returns the complete user-facing deliverable to the main-thread invocation shell.

Return:

1. Executive verdict
2. Verified findings ordered P0–P3
3. **New product features:** each with target user, problem, workflow, value, scope, effort, risks, and acceptance criteria
4. **Concrete changes:** UX/workflow, architecture, performance, security, reliability, testing, accessibility, documentation, and developer experience; include preservation constraints and regression checks
5. **Change portfolio:** quick wins, core bets, and strategic bets with skill attribution
6. Cross-review themes and disagreements
7. Full burn ledger: every skill, status, and contribution or block reason
8. Commands/checks run and limitations
9. Highest-value next action

In the synthesizer return, coordinator return, and first final chat response, enumerate every consolidated feature and change candidate with the required fields and include a complete source-candidate disposition appendix. The appendix lists every source candidate ID exactly once, its originating skill, and `included:<portfolio-id>`, `merged-into:<portfolio-id>`, or `rejected:<reason>`. Recompute candidate arithmetic from this returned appendix before delivery. Links do not substitute for the appendix. No parent prompt or host envelope may narrow this contract to paths, counts, a shortlist, or summary alone.

**Complete when:** every final claim traces to evidence, every source candidate has a reconciled disposition, the verified ledger proves every matching installed skill ran or was classified by its own subagent, and the mapper brief, every reviewer report, consolidated report, candidate-disposition ledger, and final burn ledger are non-empty files beneath the recorded durable run directory. Neither the main thread nor Burn coordinator loaded a child skill body or raw reviewer report.
