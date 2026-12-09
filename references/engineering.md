# Engineering workflow

## Inspect and design

Read project instructions (`AGENTS.md`, `CLAUDE.md`, coding standards), relevant domain terms/decisions, current source, working-tree/git baseline, tests, and configured lint/typecheck/format/test/CI commands upfront. On write-authorized Standard and Deep repository work where neither `AGENTS.md` nor `CLAUDE.md` exists at the repo root, bootstrap a lean `AGENTS.md` (verified build/lint/typecheck/test/CI commands, non-obvious repo tooling, durable verification paths, and hard invariants) following progressive-disclosure hygiene (`prompts.md`) — skip on Light tasks and only propose it on read-only/plan-only work. On unfamiliar or tangled subsystems, explicitly map **how the subsystem actually works** (entry points, data flow, ownership, invariants) before proposing fixes or refactors so you repair root causes rather than patching symptoms. On Standard and Deep repo work, check whether configured guardrails are actually wired and runnable; treat missing, broken, or bypassed repo guardrails as an explicit finding rather than silently shipping around them, and run the configured gates deterministically before calling a slice ready. State the observable behavior and affected data shape before choosing code. Trace entrypoints, callers, external boundaries, and shared state. For shared code, inspect persisted formats, downstream/external consumers, version compatibility, scheduling, and trust boundaries as well as direct symbol callers. A small diff can have a wide blast radius.

Choose an interface that contains complexity where it belongs rather than adding forwarding layers. **Push recurring enforcement down from prose into deterministic feedback** (types, exhaustive unions, linters, compilers, expect/fixture tests, and property tests) so global invariants hold automatically rather than relying on memory or comments. Take the **smallest complete change** that solves the whole problem (skip unrequested options/config → reuse an existing codebase helper → use stdlib/platform features → use an installed dependency → write minimal clear code; finish every caller, test, and fixture the change touches). When evaluating a new dependency or library on a real problem, prototype it on a gnarly case and grade six axes: **API nuance** (fewer subtle footguns and choices improve reliability), **type safety**, **testability**, **cyclomatic complexity added**, **documentation quality**, and **deployment impact**. Keep genuinely varying implementations behind a narrow interface; avoid speculative abstractions for one hypothetical caller. When a deliberate shortcut is warranted, mark it with `shortcut: <ceiling>, <upgrade trigger>` so deferrals can be audited rather than rotting silently. Parse external input at real trust boundaries and represent invalid states structurally where the language permits. Do not silently coerce or fall back invalid configuration, authorization, or boundary inputs to defaults unless fallback semantics are an explicit contract requirement; test malformed and edge inputs (for example `yes`/`1` booleans, leading whitespace, forged keys, and out-of-range values). Preserve project conventions.

### Choose the structure before growing the branches

Start with a concrete caller and the facts it must know: inputs, ordering, errors, invariants, configuration, and cost. An interface is all of that knowledge, not just a type signature. A caller that must load, validate, transform, save, and invalidate in the correct order may be doing the module's job. Put the invariant under one owner, then expose the useful operation.

- **Lifecycle with mutually exclusive phases:** use a tagged state plus state-specific data, not another boolean that must be synchronized. A pending export needs a job identity; a completed export needs a result. Do not permit both to be absent while claiming success.
- **The same classification drives several switches:** consider one typed registry or a closed union with exhaustive handling. Keep independent business rules separate; a giant registry is not automatically simpler.
- **Fields always travel together and obey one rule:** give that domain concept a name and validate it at entry. Avoid distributing the same string-shape assumption across callers.
- **Repeated lookup or ordering work dominates:** choose a collection/index/queue that matches actual reads and writes. Measure before claiming it is faster.
- **The existing logic is clear and local:** leave it ordinary. A new layer should remove duplicated knowledge, invalid states, branches, or lifecycle risk, not merely rename calls.

Use the deletion test for an abstraction: if removing it makes its callers duplicate substantial knowledge, it is earning its place; if removing it mostly removes forwarding, prefer the simpler shape. Avoid treating file count or interface-to-implementation line ratios as quality metrics.

Dependency shape determines the useful test seam:

| Dependency | Default design and evidence |
| --- | --- |
| In-process computation/state | Exercise the real implementation through its caller interface. No adapter needed merely to mock a helper. |
| Local storage with an existing faithful test mode | Use the real local implementation or project test store. Verify persistence/constraint semantics separately if the stand-in differs. |
| Another service the project owns | Keep domain decisions local; use an explicit operation-shaped transport seam where it genuinely varies. Local adapter tests do not establish the network contract. |
| Third-party service | Inject the boundary dependency; test relevant success/error payloads and effects with controlled responses. Prove the real provider route separately when product acceptance requires it. |

Prefer `fetchInvoice(id)` over a generic test double that reimplements routing inside `fetch(anything)`. Do not expose private seams in the public interface just to let tests reach them. A test adapter can justify a seam, but not an entire speculative plugin architecture.

For a new shared interface or consequential unresolved design, use [caller-first sketches](design-experiments.md#design-the-caller-before-the-implementation). For tangled lifecycle flags, recurring cross-file fixes, or a requested architecture audit, use [state and boundary diagnosis](state-and-boundaries.md). Routine local edits need no design tournament or architecture sweep.

## Feature: prove one useful slice

Map the requested behavior and its acceptance criteria. For integrations read [product readiness](product-readiness.md). Identify blocking setup, independent work, shared mutable resources, and the smallest safe decomposition. Read [delegation](delegation.md) for parallel lanes.

Implement one behavior through a caller-visible interface, verify it, then extend. Use deterministic tests where they cover risk. Expected values come from the spec, worked examples, or independent known-good observations, not the implementation's own algorithm. Exercise meaningful negative and recovery states. A test suite of internal function shapes does not prove the user's task.

For example, for “save a draft and reopen it,” first drive save through the real application interface and read it through the supported retrieval path. Use a known title/body as the expected result. Next cover the consequential failure: a rejected save must retain the user's edit and must not display a successful-save state. Add restart persistence only if the requested contract includes it. Building every model, repository, screen, and test mock before running this first slice hides integration mistakes until the end.

When test-first work is requested or a regression seam is cheap and faithful, use one failing behavior check, the minimum implementation, then the next behavior. Confirm red is the intended assertion failure, not an import/setup error. Do not write a large suite against an imagined architecture, or require a new test framework for a trivial edit. The boundary and expected behavior should be explicit; seek input only when a consequential interface choice is unresolved.

When product behavior is unfamiliar, verification is repeatedly rebuilt, or tests look green without meaningful protection, select the relevant [verification method](verification-methods.md).

Keep scope tied to acceptance. New findings outside it become deferred items, not silent expansion. Do not stop with only a plan when a working change was requested.

## Bug: establish a discriminating signal

1. Reproduce the user's actual symptom on the matching surface. Capture input, state, environment, and failure evidence. Build the cheapest repeatable check that distinguishes broken from correct behavior: behavioral test, CLI/HTTP invocation, browser interaction, replay, or bounded harness. For intermittency measure a reproducible failure rate rather than claiming one pass resolves it.
2. Minimize while preserving the failure. Check that setup/harness errors are not being mistaken for the product bug. If the actual environment is inaccessible, label any fixture's narrower coverage and ask only for the missing access or redacted artifact needed. Static suspicion is not a verified cause.
3. Keep multiple plausible causes until evidence separates them. Each probe changes one meaningful variable and states a prediction. Prefer the probe that eliminates the most possibilities. After two attempts sharing a failed premise, test that premise directly.
4. Confirm the causal mechanism, then make the smallest sufficient repair. If evidence rules out the proposed change, show the discriminating evidence and stop that change rather than inventing another patch to satisfy the original premise; report any remaining uncertainty or independently supported next step. Remove changes supported only by refuted hypotheses while preserving user edits. Use tagged temporary instrumentation and redact secrets.
5. Where a faithful test seam exists, observe a regression check fail on the original state and pass after the fix. When a bug stems from input diversity, ordering, or boundary combinations, prefer a seeded property or invariant test over a single narrow example. Record why a seam is unavailable rather than inventing coverage. Rerun the original unminimized scenario and affected neighboring behavior.
6. Remove only owned temporary instrumentation/resources, retain useful evidence, and report cause, change, before/after results, and open limits. Commit/PR steps occur only when separately authorized.

### Build the diagnostic loop that fits the failure

Prefer the narrowest loop that still reaches the actual bug. Try an existing behavioral test first; then a CLI/HTTP invocation with a known input, browser interaction, captured event/request replay, or a minimal subsystem harness. If input diversity is the trigger, use a seeded property/fuzz loop; if the regression has known good/bad revisions, use a repeatable differential or bisection check on isolated copies. Do not bisect a dirty working tree or make a substitute harness claim the unavailable real environment.

Make the loop sharper before adding fixes: pin time/randomness where relevant, isolate owned state, cache unrelated setup, and assert the exact incorrect result. “Exited successfully” will not catch a wrong total. For a race, record attempts and failures under the same stress conditions before/after; zero failures in a small sample is evidence with a limit, not proof of absence. Minimize one input, dependency, or step at a time and retain the original case for the final replay.

A useful hypothesis record is `candidate cause → predicted observation → discriminating probe → result → keep/eliminate`. For stale results after switching accounts, competing causes might be an old request completing late, a cache key missing account identity, or a server returning the wrong owner. Compare the response identity, cache identity, and active request generation before choosing a repair. Logging everything obscures that distinction; use narrowly placed, uniquely tagged observations. Access or temporary production instrumentation still needs its own authority.

## Refactor: hold behavior constant

Pin existing behavior before moving structure with characterization tests, recordings, or an equivalence harness. Typecheck alone is not a behavior pin. State the structural goal and scope. Move in small verified steps, trace every caller including string/config references, and remove obsolete paths when migration scope allows. Preserve public compatibility contracts where required; no automatic deletion of externally used APIs. Separate newly discovered behavior changes from a behavior-preserving request.

For a wide rename/schema/interface migration whose consumers cannot change in one independently valid slice, use expand–migrate–contract: add the compatible new form, verify old callers, migrate bounded consumer batches, then remove the old form only after all required consumers and compatibility obligations are satisfied. Include dynamic/config/external consumers. If no safe intermediate state exists, keep the migration under one integration owner and mark intermediate work unaccepted until the combined checks pass. Avoid permanent dual paths without a real compatibility obligation.

Compare old and new results on the relevant surface and evaluate whether the resulting structure is easier to understand. Actively look for structural **"code judo"** moves that eliminate entire branches, flags, or layers while preserving behavior, and question files sprawling past ~1,000 lines unless clearly organized. An unsupported cleanup or abstraction should not survive just because it was written.

Before removing old tests, map each to the contract it protects. A new interface-level test can replace a test of an obsolete private helper; it does not automatically replace a storage constraint, compatibility case, wire-format check, or concurrency invariant. Retain distinct contracts and remove genuinely duplicated coverage only within scope. A refactor succeeds when behavior stays pinned and a concrete future change needs less scattered knowledge, not when there are fewer tests or files.

## Verify claims, real load, and interactive surfaces

Check the exact artifact: source/build identity, configured tests, affected runtime paths, and shared consumers. Check **real-load scale** against expected concurrency (`N+1` queries, `O(n²)` loops on growing input, unbounded caches/lists, check-then-write races, per-process state that breaks across workers). For interactive CLI/TUI tools, drive them repeatably via an existing harness, `tmux`, or a short PTY script rather than ad-hoc manual guesses; for mobile apps, explore flows systematically with reproducible evidence. When a task requires tedious recurring manual human-only steps (credentials, external dashboards, `.env`/CI secret entry), offer a small step-by-step interactive setup script rather than walls of prose.

Before finishing, name who consumes the output next (a reviewer, a worker, you after compaction) and what context they will have, then reread the result as that reader. Code, comments, tests, and names describe how things work now; change history and rationale go in the commit or PR text. Drop residue that only makes sense to someone who watched the edit (notes that old code was removed, compatibility shims nobody asked for).

Review spec conformance and repository standards separately so one cannot mask the other. Include uncommitted and untracked changes in the review target, not just HEAD. An independent reviewer gets the contract and final artifact before the implementer's rationale. Reproduce material findings where possible, resolve them, then rerun affected gates on the integrated final state.

Use [PR readiness](pr-readiness.md) for a PR/inherited-work task, [security](security.md) for trust-boundary or vulnerability audits, and [strategy and ops](strategy-and-ops.md) for database migrations, backups, deploys, or incidents.

For a disputed behavior claim, state the falsifiable claim, procedure, expected observations, baseline/treatment identity, and verdict: verified, not verified, or inconclusive. A missing valid baseline remains inconclusive. Reviewer consensus cannot replace empirical evidence.

For performance or a slow CI feedback loop, read [optimization](optimization.md), including proxy validity and changed-test selection. Measure comparable workloads with controlled inputs/configuration, warmup and repetitions where relevant. Explain units, aggregation, variance, environment, and what limits the measurement. Count actual work done; a faster skipped path is not an optimization. Read [usage accounting](usage-accounting.md) only for usage/cost instrumentation questions.

For a consequential bounded race/state-machine/parser property poorly served by ordinary tests, read [state and boundaries](state-and-boundaries.md). Name the invariant, harm, bounds, assumptions, and connection to real code. Demonstrate the check rejects a broken variant and replay counterexamples; a bounded model result is not whole-product proof.
