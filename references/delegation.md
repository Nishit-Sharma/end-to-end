# Bounded delegation and integration

Use agents when the host supports and authorizes them. Delegate independent research, disjoint implementation slices, or fresh review where it improves the result. For idea generation, give each worker the same brief without the others' output and merge only after all have returned. Keep tightly coupled edits and sequential hypothesis testing under one owner; parallel activity is not throughput when workers race on the same state or duplicate hypotheses. For measurable-metric hillclimbing, validate the eval first in the orchestrator's lane, then pair the main optimization worker with at most one disjoint **moonshot** worker tasked with unorthodox hypotheses that feed back into the main lane, with periodic user check-ins.

Before fan-out identify blocking setup, independent lanes, shared resources, and the smallest safe decomposition. Give each concurrent writer its own worktree, checkout, files, or state directory, so no two editing workers share a mutable working tree. Where one shared object is necessary (including single-writer local stores such as SQLite tools), use one writer or actual serialization supported by the project, not a promise that writers will be careful. One controller drives a shared browser/device/app instance at a time.

## Execute the ready frontier

For multi-item work, give each item an ID, observable result, real prerequisites, and exclusive resource needs. Distinguish a worker's returned artifact from accepted integration. An item is ready only when its prerequisites are integrated and checked, its inputs exist, and its resources are available. Remove dependencies that are merely habitual ordering.

Dispatch ready work within available capacity. After each accepted integration, recompute readiness rather than waiting for a whole batch. Confirm the worker's source includes its prerequisite changes. Have each worker merge the current integration state into its branch before reporting done, so its gates ran against what it will land on. A failed prerequisite blocks its descendants, not unrelated items. Diagnose cycles and missing IDs before spawning. Finish when required items are accepted and final integrated checks pass, or blocked chains have exact owners/next actions. For an open-ended run ("keep going until you hit a limit"), an empty queue is not the stop condition: refill it (more candidates, second picks, fix passes on weak items) and stop only on the user's limit, a real quota/capacity stop, or a blocker.

### Machine capacity

Workers that run on this machine share its CPU, memory and any local agent server; one orchestrator's fan-out can abort every project's workers at once. Before each local dispatch check the 1-minute load (`sysctl -n vm.loadavg` or `uptime`) against the core count and the number of workers already running. Hold new dispatches while load exceeds ~1.5× cores, keep at most ~6 concurrent local workers by default, and space launches ~20 s apart. "Burn the quota" means keep the queue full, never unlimited concurrency. With no saved plan, work alone with one helper at a time (the independent look check first), and ask before running several helpers or more than two review rounds. When the profile shows room, start a run with 3 to 5 local workers and add more only while load stays under that bound and free memory stays healthy; check memory as well as CPU, since a small machine swaps before its load average shows it. Run at most ~2 native or release builds or full test suites at once, since timeouts under load look like flaky tests. On a laptop, keep the machine awake while workers run (on macOS, `caffeinate -i` for the run's duration); a sleeping host freezes every worker. When a provider reports a usage/quota limit, park that provider's lanes until its reset time and reroute or report; re-dispatching to it only fails again. Scale workers by trust as well as by machine. Track each slice type's first-try gate pass rate, add a worker only while it holds near 0.8 over the last 20 or so runs, and below about 0.6 halve the workers and fix the codebase, lints or CI before the prompt.

The optional [frontier checker](../scripts/ready_frontier.py) validates a small JSON task graph and reports ready/waiting work. It is a read-only snapshot, not a scheduler or lock; use it when a graph saves real coordination work, with `--help` for the schema.

## Competing bake-offs for unresolved high-stakes designs

When a consequential design has genuinely close competing approaches that paper cannot settle, run a bounded bake-off. Routine reversible choices are settled directly.

- **Setup:** give independent workers the exact same task and every hard requirement, keeping solution-specific assumptions separate. Keep the 3–6 comparison criteria with whoever picks, so candidates solve the problem rather than the scoring, and fix them for the whole run. Ask each candidate to name the alternatives it rejected.
- **Judging:** read every candidate in full and score it criterion by criterion; if a cross-family judge picks differently, read both rationales before deciding.
- **Synthesis:** take as base the candidate easiest to extend without breaking invariants (on a tie, the cleaner boundary or smaller interface) and port the one or two best ideas from the others by hand so one design holds. Convergence means ship the shared shape; wide divergence means the brief was under-specified, so reframe and rerun rather than average.
- **Record** the base and why, each graft with its source, and what was rejected.

- **Adversarial multi-angle research:** when choosing a library, architecture, or diagnosing an unknown failure, fan out 2–3 read-only subagents from distinct angles, cross-check their findings against each other, and return one recommendation backed by verifiable primary sources. Skip for small edits or 1-minute lookups.
- **Progressive-radicality cleanup proposals:** for messy restructuring (e.g., bloated agent instructions or tangled modules), parallel subagents proposing 3 escalating options (conservative, balanced, aggressive) expose the real simplification tradeoff cleanly.

## Brief workers with role cards

Standing rules live in files the worker reads, not in text you retype. Retyped rules get reworded, dropped between rounds, and lost after your own compaction; files do not.

- [`roles/worker.md`](roles/worker.md): every worker reads it first. It covers authority, the bar, reading, context hygiene, hand-back and the report shape.
- Role cards for repeatable kinds of work:

| Card | Use for |
|---|---|
| [implementer](roles/implementer.md) | a bounded feature slice, fix or refactor |
| [reviewer](roles/reviewer.md) | a PR, diff, render or copy against its contract |
| [verifier](roles/verifier.md) | driving the running product on a device or in a browser and recording pass/fail rows |
| [researcher](roles/researcher.md) | source-backed answers, including the resource sweep of what the user already has |
| [board-builder](roles/board-builder.md) | numbered reference boards and small specimens |

- Work that fits no card gets a fuller custom brief that still starts with `worker.md`. Examples: a novel feature contract, open design exploration, an architecture review where the questions *are* the brief, or account operations.

**Brief shape.** The first line is `Read <absolute skill path>/references/roles/worker.md, then roles/<card>.md[, then <project card path>], one read each, before anything else.` Then give:

1. **Goal**, and **Done** as a pass/fail check.
2. **Proof** to return: the artifact, row table, or test output.
3. **Inputs**:
   - source identity: branch, SHA or artifact path
   - owned and excluded files or resources
   - the user's decisions and picks, quoted verbatim and dated
   - for a follow-up, the prior report and branch
   - what was already tried or ruled out, with its evidence
4. **Authority**: what the user granted, quoted, and the exact external target if there is one.
5. **Commands** to run: the project's verify, seed and gate commands. When the work uses a local tool that has its own skill, name that skill, or its built-in guide command where the worker cannot load skills.
6. **Shared invariants versus slice freedom**: tokens, voice and tests are kept; layout and concept are designed fresh for this slice. Pass the user's picks and references as the visual direction; a host's design guide goes in as technical rules only.
7. **Extra references to read**, only if the card's list does not cover the task. Name whole files for the task's own domain; use section anchors (`file.md#heading`) only for rules borrowed from another domain. Never pass line ranges or a short list of § numbers for the main reference, since workers read exactly what you name and skip the rest. A worker making anything visible reads [frontend](frontend.md) in full, and one making images reads [visual assets](visual-assets.md) in full.

Leave report layout and verdict scale to the cards: their `STATUS` line ([status glossary](checkpoints.md#status-glossary)) and role verdicts are the only ones, so reports stay comparable across workers and rounds. Ask for tables and long findings in a report file named under Proof, not in the reply.

Resolve references such as "the same style" or "the previous bug" into concrete context, and give precise pointers rather than a source dump; the worker has only the files and permissions the brief gives it. Give facts, not your hypotheses: an unverified hunch stated as fact steers the worker wrong, so label it as a hunch or leave it out. For ambiguous or costly slices, tell the worker to restate the goal first. A redo brief quotes the user's feedback word for word; "remove X" must cite the user line it rests on.

**Host settings.** The host's own `role`, agent-type and model parameters come only from the values its delegate tool lists in this session; load the tool's schema before the first call. A card name is not a host role. When the worker cannot read this package, paste the two card files inline. For performance, simplification or hardening slices, make the brief deeper on the contract, not wider in scope, and pair it with a strict gate. Reserve your strongest reviewer for three moments: before locking a multi-file plan, after the same failure twice, and for a final contract audit.

### Project card

Facts that hold for every worker on one project belong in one project card, not in each brief. Use the project's existing verify skill or agent-instructions file. Otherwise use a `WORKER-CARD.md` in the repo, or in the task folder when the task is read-only in the repo. It holds:

- standing grants from the user, quoted and dated
- test accounts and test servers
- the verify, seed and gate commands
- device IDs
- paths workers must not touch
- traps, each stated as a fact with its consequence

When a worker reports a trap, a new command or a test-data side effect, add it to the card in the same turn, so the next worker reads the fact instead of rediscovering it.

Write the card no later than the first reported trap or the second time any recipe is rebuilt (a deploy, a seed, a screenshot capture, a "new tests fail on the base" check). The rebuilt recipe becomes a [project command](verification-methods.md#turn-repeated-verification-into-a-reusable-tool) written into the card, with `--dry-run` or a diff step for anything that writes, and briefs name the command instead of describing the steps. A matching installed skill (for example one for cheat sheets or study guides) is named as the project card, and its own done criteria become the brief's Done.

When handing work to an installed ship or release workflow, list what it does by default and pass only the actions the user granted (merge, draft PR, issue filing, PR comments).

### Size work; hand back without losing state

One unit of work per worker. Give a fix round, a retry or the next queue item to a fresh worker, with:

- the original brief
- every later directive
- the prior report and branch

Keep a unit to roughly six findings or three behaviours; split a larger review round across workers. Resume an existing worker only when its state is expensive to move, such as a running device session or a long local build. A worker that returns `PARTIAL` leaves a checkpoint file. Its continuation gets the same brief plus that path, and re-verifies the last recorded step first.

### Keep the orchestrator thin

The orchestrator plans, briefs, integrates and accepts. Device driving, screenshot loops, build debugging and log digging go to a worker, usually a verifier or implementer, even when the loop looks short. The orchestrator opens contact sheets and the specific frames in dispute, not dozens of images. It may run a deterministic gate itself when one command decides pass or fail, as in the integration rerun below.

A worker may hand mechanical capture, such as recording rows or taking frame sets, to a cheaper-model sub-worker. Do this only when the brief allows it and the capture is bulk and mechanical (many screens or frames). Keep the judgment in the worker. The sub-worker's brief maps every Proof row to a named capture or measurement, and the worker still takes its own captures for every Proof row before giving a verdict, because a sub-worker skips whatever its brief does not name (a clipped label, dark-mode contrast, keyboard order past the first link). For a single page, the worker captures it itself.

### Returns

Reports are leads, not acceptance.

- **Shape:** a report missing the shape in `worker.md` (status line, evidence paths, source identity) is re-run once with the same brief plus a note naming what was missing; after a second miss, record a gap. A gap never counts as a pass, and coverage work needs a result for every slice.
- **Friction:** when a worker hit a workaround, a retry or a blocked step, after relaying its result name the environment change that would have removed it (a narrower interface or lint rule; a missing data source such as logs, a test database or a browser; fixing the broken convention rather than working around it) and offer it to the user. Make the change after the user accepts it.
- **Races:** for a race between workers on one brief, declare before dispatch how the winner is chosen (first to pass, rank all, or best-of).
- **Measurement:** a worker that measures or verifies commits gets the exact SHAs and the method (sample count, what one sample is, run order) and records both; a result missing them is a miss.
- **Completeness:** a worker that can prove defects lists every one it can prove. "Not reproducible", "not a bug" and "too risky, stopped" are results, not failures.
- **Reviewers** judge evidence only, with no traded approvals, and keep each real finding at its real severity. Review votes and worker count are not proof; evidence is.
- **Shared append-only files** that many workers extend, such as fixtures and changelogs, get a merge rule or serialized merges.

## Coordinate rather than duplicate

Keep an owner/status/dependency map. Continue independent work while another lane is blocked. Before retrying a slow external action, inspect the existing worker's status and any uncertain outcome. When a worker runs past its expected wall time, check its status directly (task status, its own log or rollout) rather than waiting on a completion notification that may never arrive. Judge a worker by its side effects (commits, files, log lines), not its status text. Record each worker's id and an expected runtime from past runs of its kind; it is stuck when it errors, cannot start, or shows nothing new past that time, but waiting on you or the user is not stuck. Replace a stuck worker from its checkpoint. On a pause or stop, follow [Pausing](checkpoints.md#pausing). Long gates inside a worker run detached with their exit code written to a file, so a killed worker does not take the result with it. Interrupt only when needed for a new instruction, risk, or abandoned work; preserve process/checkpoint state before replacing an owner. One worker owns each pending mutation.

Keep routine messages compact and link raw logs. New directives reach affected workers explicitly. A worker's or reviewer's recommendation cannot settle a user-owned decision: a finding about scope, platform support or product behaviour, or a design, copy or UX suggestion beyond the contract, goes to the user as one question. Fix dispatches carry contract, security and data defects.

Before asking the user for access, an account or permission, look up a standing grant as [Permissions](compatibility.md#permissions) says.

## Integrate and review

Reopen the actual diff/artifact and verify reported tests. Compare the worker's changed and untracked files with the brief's owned paths and send anything outside them back. Check for truncated/incomplete worker exits (confirming requested verification actually ran) and inspect newly introduced escape hatches (`as any`, lint disables, `force: true`, silent validation fallbacks). Resolve conflicts before integrating. Give an independent reviewer, from another model family when one is available, the final source and contract before any implementation rationale, and have it review on [two axes](pr-readiness.md#review-on-two-axes) with the [reviewer card](roles/reviewer.md). Changes touching money, auth or permissions, data migrations, deploys or destructive deletes always get that independent risk-focused pass, plus explicit human approval before irreversible execution. Verify a background task is still running before issuing a wait call. Rerun relevant gates on the integrated artifact yourself, including real boundaries a fixture missed.

### Review round limits

A **round** is one review verdict on the same work package. Splitting a package starts fresh counts for the new pieces only. A follow-up PR that chases the same invariant (for example "the list must never move") continues that package's count rather than starting at 1. Keep a per-package `rounds` column in the checkpoint (count, reviewer family, last verdict) so the count is read, not remembered.

An adversarial pass ("find inputs where behaviour departs from the contract") is off by default. On Deep work it may run once, and only proven findings count: each needs the command, its output, and the output the contract requires, and the verifier reruns it. Unproven items are counted as dropped and never enter fix rounds. For a find-and-fix QA loop, fix critical, high and medium findings by default and defer low ones; reassess after every five fixes and after any revert; stop after two reverts, at 50 fixes, or when a fix needs an edit outside the defect's files; and ask the user once when only low findings remain.

Spend tokens on evidence before opinion: rerun the gate, add a failing case, or repeat a noisy measurement before adding another reviewer. Abstract review of a plan tends to produce invented risks, so answer open questions with a prototype instead.

**Review loops.** Before any loop of the form "review until the reviewers agree", record in the checkpoint:

- the scope: design, function or both
- what counts as blocking versus polish
- the pass rule: a sustained bar such as 5 of 6 items GOOD in two consecutive rounds, never "every item passes in the same round"
- a round and usage budget
- that items that already passed are frozen, not rebuilt

Calibrate each reviewer on 3–5 items the user rates, and run the loop only if it agrees with the user on at least 4 of them. After two rounds where the reviewers disagree, ask the user.

- Rounds 1–2: normal review-and-fix.
- Round 3: change the approach before reviewing again (freeze the written contract, add a deterministic check for the recurring defect, or re-split the package), and use a reviewer from a different model family than rounds 1–2. When the same defect family is back at round 3 (one more cut-off label, one more overflow), the deterministic check is required: a test, lint rule or script that catches the whole family, written before another manual sweep.
- Round 4+, or merging over a `BLOCK`: only with the user's sign-off, recorded in the checkpoint before the round-4 dispatch or the merge.
- Any round: stop once no finding this change introduced stays above low priority after your own [triage](pr-readiness.md#triage-feedback-without-accumulating-defensive-patches). Each fix is new code a reviewer can flag again, so waiting for a reviewer to go fully green grows the change instead of finishing it.

A run blocked by a provider's content filter goes to a different model; resending the same prompt to the same model gets the same block. Word security and robustness reviews neutrally ("find inputs where behaviour departs from the contract") rather than "break it" or "attack it", which some providers' filters refuse.

Record durable findings where [durable facts live](checkpoints.md#where-durable-facts-live). When a task plainly recurs, offer a recurring job to the user; delegation never needs one.

## Decompose around contracts, not job titles

Good boundaries produce independently inspectable artifacts: one investigator maps actual API behavior, another owns an isolated component, and one integrator connects their accepted contracts. “Frontend team” and “backend team” are not sufficient boundaries if both will edit shared types or change the meaning of an endpoint. Settle the shared contract first, or have one owner evolve it while other workers return findings.

When a worker reports an unexpected shared-file change, pause that lane and inspect the actual diff before integrating. Preserve the other writer's work and merge the overlap deliberately rather than taking the latest file. If tasks repeatedly need each other's unfinished changes, merge ownership rather than coordinating a fragile dance.
