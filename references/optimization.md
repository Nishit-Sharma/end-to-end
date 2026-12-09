# Optimize the right feedback loop

## Validate the metric before climbing it

For performance work, choose an actual user journey and measure from user action to useful rendered result. Separate client, server, and waiting time. For a click that waits on code or data, start loading on intent (hover, focus, pointer-down) and check the framework does not add its own reveal delay to work that has already arrived. If a faster deterministic proxy is useful, demonstrate that improving it also improves the user-visible measure on representative workloads. Reject proxies that reward skipped work or fail that relationship.

Reproduce the reported moment before fixing anything. A user's "scrolling lags" names a specific moment: first scroll after launch or after data arrives, cold or warm, which gesture, which device. Ask or infer that moment, measure it, and keep measuring the same moment after the fix; a smooth steady-state scroll does not prove the first scroll is fixed.

### Make the number interpretable

Write the claim before choosing the harness: “Opening a 10,000-item local collection reaches usable results sooner on the target device,” not “the benchmark score improves.” Record the input scale, state/history, concurrency, mode, cache condition, machine/runtime versions, and start/end events. Inspect what the timing code includes and excludes. An HTTP response ending is not necessarily the moment the user can use its result.

For a comparison or optimization decision:

1. **Prove the work and correctness.** Count attempted/completed operations, bytes or rows as appropriate, errors, retries and timeouts. Read the resulting output. Await asynchronous work and consume lazy results inside the timed region. A fast rejection or empty result is not a win.
2. **Find the limiter — check startup and critical-path blocking first.** Most slow apps are not globally slow; they execute one blocking step on startup or request entry (such as synchronous uncached session validation before streaming data) that stalls everything downstream. Use a separate profiling/trace run to expose the actual waterfall (CPU, I/O, auth/session wait, network, allocation, layout) and map the hot span back to source. Measure real end-to-end latency rather than topology proxies or cargo-cult tweak flags (default unmeasured flags often hurt or no-op across engine versions). Check the harness/load generator itself is not saturated, and avoid reporting instrumented timing as clean timing without stating overhead.
3. **Compare equally viable configurations.** Use the release/production mode relevant to the claim, equivalent data and dependencies, and appropriate caches/pools/batching on both sides. Debug versus release or tuned versus untuned is a configuration comparison, not an implementation winner. If a viable side cannot be tested, call the choice inconclusive.
4. **Repeat and alternate.** Warm up where the workload calls for it; keep cold-start measurements separate. Alternate baseline/treatment so drift does not favor one. Use enough samples to distinguish the claimed change from noise, commonly at least five per side for a local comparison; report counts, median and spread. A gap within the variation is no measurable difference, not a small guaranteed win. Do not infer p99 from a handful of samples.
5. **Check ceilings, plausibility, and whole-path impact.** Compute the theoretical hardware or algorithmic ceiling first (for example memory-bandwidth-bound decode bytes/sec or compute FLOPs, measured directly on the target machine rather than trusted from spec sheets). If a helper consumed 10% of elapsed time, removing all its cost can save at most 10% under the same workload; a larger claim needs another mechanism. Measure the end-to-end journey beside the microbenchmark.

A requested rough one-run ballpark may stay lightweight, but still verify errors and completed work and label the sample. Do not use that exception to choose a library, architecture, or expensive configuration from an unreliable number.

### Try cheaper mechanisms first

Read the trace, then ask in order: can unused work disappear; can repeated work be reused; can the amount shrink; can nonessential work leave the critical path; can work happen during an existing idle period; can independent work run concurrently; can the remaining operation become cheaper? Stop when the agreed goal is met. This ordering prevents a complicated cache or parallel scheduler from hiding a request that should never have run.

Each mechanism has a correctness cost. Caching needs an identity/invalidation story; deferral must preserve required ordering and feedback; concurrency must respect actual shared state and resource limits. For example, overlapping two independent reads may reduce waiting, while overlapping two writes to one canonical record may introduce a race. Measure the proposed mechanism, not a vague “memoization should help.” Visible design has a cost too: a speedup that removes or replaces UI the user chose (a header treatment, an animation, an image) is a product tradeoff, so keep it as a separate trial and list it under visible changes in the handoff.

Run bounded experiments with a hypothesis, comparable baseline/treatment, correctness gate, result, and keep/revert decision. Treat noticeable default-path slowness as a real defect: speed up the default path rather than hiding behind opt-in `--fast` flags. Timebox speculative performance or CI tweaks (for example, revert and exit after a short ~3-minute or agreed budget if the hypothesis stalls rather than stacking speculative complexity). Retain null and negative results so later attempts do not repeat them. Preserve user edits; use isolated variants where reverting a trial would be ambiguous. Stop at the agreed target/budget, a blocker, or diminishing returns, not an endless improvement loop.

For more than one experiment, freeze a sensitive harness and retain one compact row per trial: identity, mechanism, changed surface, baseline/result and spread, work/error counts, regression result, decision. Confirm the harness separates an easier and harder representative workload before trusting a flat score. Keep a trial only when its improvement exceeds noise and its correctness gate passes; a complexity-reducing change with unchanged performance can be worthwhile, but label that outcome accurately. If the harness changes, remeasure the baseline rather than combining incompatible runs. Recheck the combined accepted changes, since individually favorable experiments can interact.

Protect a demonstrated win with a proportionate check when authorized. A laboratory result is not a production result; production observation, flags, deployment, and recurring checks require the corresponding access and authority. Weigh maintenance complexity against measured user benefit. Keep an append-only experiment log/ledger (hypothesis, config, numbers, verdict, reason) so rejected trials are never rerun without a new mechanism.

## Diagnose slow CI by phase

When the check loop is the bottleneck, inspect real runs and separate queue wait, checkout/install/setup, and test execution. Optimize the dominant phase, not the most visible one. Compare cold/warm cache behavior, resource contention, and the longest dependency chain before adding parallelism or removing tests.

Distinguish three goals: time until useful feedback, runner consumption, and actual billed cost. Parallel shards can reduce elapsed time while multiplying setup and billed minutes; combining tiny jobs can save consumption while delaying feedback. Use current plan/rate evidence for money claims rather than copied vendor multipliers.

Read the workflow triggers, path filters, concurrency/cancellation policy, dependency graph, required status names and branch protections, plus what deploy/release jobs consume. Then tie proposals to run evidence:

| Observed waste | Candidate intervention and constraint |
| --- | --- |
| Installation dominates | Reuse supported dependency caches with keys tied to lockfile/toolchain/platform; compare hits and misses. Do not cache mutable secrets or silently reuse incompatible artifacts. |
| Many small jobs repeat setup | Combine compatible work when isolation is unnecessary; keep each required result visible. Shard only work whose parallel gain exceeds setup/contention, and fill shards by recorded test duration rather than file count so one slow shard does not set the wall time. |
| Repeated pushes abandon old runs | Consider per-branch/PR cancellation for superseded verification. Do not cancel a deployment or stateful operation that requires completion. |
| Filters select almost everything | Replay rules on representative changed-file lists. Treat shared libraries, manifests, generators and dependency changes deliberately rather than blindly narrowing globs. |
| Long tail from hung jobs | Diagnose the hang; choose bounded timeouts from observed normal duration with margin, keeping logs and failures visible. A timeout is not a fix for routinely slow valid work. |
| PR and main duplicate suites | Determine what proves the actual merged artifact. A PR-only pass may not cover the combined base/head, release environment or deploy artifact. Do not remove that coverage without an equivalent gate. |

Estimate from the observed run window before editing: jobs affected, saved setup/execution, critical-path change, and any checks or environments no longer exercised. Flag assumptions about future draft usage or cache hits. Read tests that assert workflow behavior so configuration edits do not silently invalidate them. Use available workflow linting and selected local checks; installation or pushing a workflow still requires corresponding authority.

If using affected-only selection, prove the selector schedules a known changed dependency and fails closed when its baseline is unavailable. A successful job with no relevant tests is not proof. Preserve isolation unless cleanup is demonstrated; more workers can make a constrained runner slower. Runner purchases, tool replacements, hooks and CI changes require task authority.

Exercise at least the selection boundaries relevant to the change: one local leaf, one shared dependency, one global configuration/lockfile change, and an unavailable merge base. Missing history should run a safe broader check or stop visibly, never silently select zero. Verify required-check names and skipped states still satisfy the host's actual policy. A static YAML review supports a proposal; observed authorized CI runs support a claim that feedback time improved.

### Preserve reliable CI setup and enforcement

When cache misses dominate, inspect the CI provider's branch/ref visibility and cache keys, including whether a compatible default-branch cache exists and can be restored by the PR. Audit **layer and cache invalidation order** across Dockerfiles, monorepo build graphs, CI dependency steps, and prompt prefixes: place least-frequently-changing inputs (base runtime, lockfiles, toolchains, static instructions) ahead of frequently-changing source or volatile state so small edits do not trigger full rebuilds. Verify an observed hit and miss rather than assuming a cache declaration works. Seed or change caches only within authorized workflow scope; never broaden secret or artifact access.

When test selection, versioning or change analysis reads Git history, preserve the required commits and merge base. A blobless partial clone can reduce downloaded file content while retaining history, where the host supports it; shallow history can remove the baseline. Verify availability of on-demand blobs and the actual selection result before adopting either optimization.

For genuinely required repeatable checks, prefer existing CI enforcement or an authorized local hook over another reminder in agent prose. Local hooks can be absent or bypassed and do not replace required CI. Installing hooks or editing workflows still requires task authority. These are contextual adaptations of Owen's case study, not universal cache, clone or tooling defaults.
