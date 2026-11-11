# Engineering workflow

## Inspect and design

Read project instructions, relevant domain terms/decisions, current source, working-tree changes, tests, and configured check/CI commands. State the observable behavior and affected data shape before choosing code. Trace entrypoints, callers, external boundaries, and shared state. For shared code, inspect persisted formats, downstream/external consumers, version compatibility, scheduling, and trust boundaries as well as direct symbol callers. A small diff can have a wide blast radius.

Choose an interface that contains complexity where it belongs rather than adding forwarding layers. Keep genuinely varying implementations behind a narrow interface; avoid a speculative abstraction for one hypothetical future caller. Parse external input at real trust boundaries and represent invalid states structurally where the language permits. Preserve project conventions.

For a new shared interface or consequential unresolved design, use [caller-first sketches](design-experiments.md#design-the-caller-before-the-implementation). For tangled lifecycle flags, recurring cross-file fixes, or a requested architecture audit, use [state and boundary diagnosis](state-and-boundaries.md). Routine local edits need no design tournament or architecture sweep.

## Feature: prove one useful slice

Map the requested behavior and its acceptance criteria. For integrations read [product readiness](product-readiness.md). Identify blocking setup, independent work, shared mutable resources, and the smallest safe decomposition. Read [delegation](delegation.md) for parallel lanes.

Implement one behavior through a caller-visible interface, verify it, then extend. Use deterministic tests where they cover risk. Expected values come from the spec, worked examples, or independent known-good observations, not the implementation's own algorithm. Exercise meaningful negative and recovery states. A test suite of internal function shapes does not prove the user's task.

When product behavior is unfamiliar, verification is repeatedly rebuilt, or tests look green without meaningful protection, select the relevant [verification method](verification-methods.md).

Keep scope tied to acceptance. New findings outside it become deferred items, not silent expansion. Do not stop with only a plan when a working change was requested.

## Bug: establish a discriminating signal

1. Reproduce the user's actual symptom on the matching surface. Capture input, state, environment, and failure evidence. Build the cheapest repeatable check that distinguishes broken from correct behavior: behavioral test, CLI/HTTP invocation, browser interaction, replay, or bounded harness. For intermittency measure a reproducible failure rate rather than claiming one pass resolves it.
2. Minimize while preserving the failure. Check that setup/harness errors are not being mistaken for the product bug. If the actual environment is inaccessible, label any fixture's narrower coverage and ask only for the missing access or redacted artifact needed. Static suspicion is not a verified cause.
3. Keep multiple plausible causes until evidence separates them. Each probe changes one meaningful variable and states a prediction. Prefer the probe that eliminates the most possibilities. After two attempts sharing a failed premise, test that premise directly.
4. Confirm the causal mechanism, then make the smallest sufficient repair. Remove changes supported only by refuted hypotheses while preserving user edits. Use tagged temporary instrumentation and redact secrets.
5. Where a faithful test seam exists, observe a regression check fail on the original state and pass after the fix. Record why a seam is unavailable rather than inventing coverage. Rerun the original unminimized scenario and affected neighboring behavior.
6. Remove only owned temporary instrumentation/resources, retain useful evidence, and report cause, change, before/after results, and open limits. Commit/PR steps occur only when separately authorized.

## Refactor: hold behavior constant

Pin existing behavior before moving structure with characterization tests, recordings, or an equivalence harness. Typecheck alone is not a behavior pin. State the structural goal and scope. Move in small verified steps, trace every caller including string/config references, and remove obsolete paths when migration scope allows. Preserve public compatibility contracts where required; no automatic deletion of externally used APIs. Separate newly discovered behavior changes from a behavior-preserving request.

For a wide rename/schema/interface migration whose consumers cannot change in one independently valid slice, use expand–migrate–contract: add the compatible new form, verify old callers, migrate bounded consumer batches, then remove the old form only after all required consumers and compatibility obligations are satisfied. Include dynamic/config/external consumers. If no safe intermediate state exists, keep the migration under one integration owner and mark intermediate work unaccepted until the combined checks pass. Avoid permanent dual paths without a real compatibility obligation.

Compare old and new results on the relevant surface and evaluate whether the resulting structure is easier to understand. An unsupported cleanup or abstraction should not survive just because it was written.

## Verify claims and review

Check the exact artifact: source/build identity, configured tests, affected runtime paths, and shared consumers. Review spec conformance and repository standards separately so one cannot mask the other. Include uncommitted and untracked changes in the review target, not just HEAD. An independent reviewer gets the contract and final artifact before the implementer's rationale. Reproduce material findings where possible, resolve them, then rerun affected gates on the integrated final state.

Use [PR readiness](pr-readiness.md) for a PR/inherited-work task; local fix authority does not imply commit, push, comment, or merge authority.

For a disputed behavior claim, state the falsifiable claim, procedure, expected observations, baseline/treatment identity, and verdict: verified, not verified, or inconclusive. A missing valid baseline remains inconclusive. Reviewer consensus cannot replace empirical evidence.

For performance or a slow CI feedback loop, read [optimization](optimization.md), including proxy validity and changed-test selection. Measure comparable workloads with controlled inputs/configuration, warmup and repetitions where relevant. Explain units, aggregation, variance, environment, and what limits the measurement. Count actual work done; a faster skipped path is not an optimization. Read [usage accounting](usage-accounting.md) only for usage/cost instrumentation questions.

For a consequential bounded race/state-machine/parser property poorly served by ordinary tests, name the invariant, harm, bounds, assumptions, and connection to real code. Use an available appropriate property/model checker only when proportionate and authorized. Demonstrate the check rejects a broken variant and replay counterexamples. A bounded model result is not whole-product proof; no formal-tool installation is implied.
