# Bounded delegation and integration

Use agents only when the host supports and authorizes them. Delegate independent research, disjoint implementation slices, or fresh review where it improves the result. Keep tightly coupled edits and sequential hypothesis testing under one owner; parallel activity is not throughput when workers race on the same state or duplicate hypotheses. For measurable-metric hillclimbing, validate the eval first in a coherent orchestrator lane and pair the main optimization worker with at most a disjoint **moonshot** worker explicitly tasked with unorthodox hypotheses whose learnings feed back into the main lane, using periodic user check-ins rather than uncoordinated parallel writers. Without agents, run the roles sequentially and label self-review.

Before fan-out identify blocking setup, independent lanes, shared resources, and the smallest safe decomposition. Give separate worktrees, checkouts, files, or state directories to concurrent writers — never share one mutable working tree across parallel editing workers. Where one shared object is necessary (including single-writer local stores such as SQLite tools), use one writer or actual serialization supported by the project, not a promise that writers will be careful. Only one controller should drive a shared browser/device/app instance at a time.

## Execute the ready frontier

For multi-item work, give each item an ID, observable result, real prerequisites, and exclusive resource needs. Distinguish a worker's returned artifact from accepted integration. An item is ready only when its prerequisites are integrated and checked, its inputs exist, and its resources are available. Remove dependencies that are merely habitual ordering.

Dispatch ready work within available capacity. After each accepted integration, recompute readiness rather than waiting for a whole batch. Confirm the worker's source includes its prerequisite changes. A failed prerequisite blocks its descendants, not unrelated items. Diagnose cycles and missing IDs before spawning. Finish when required items are accepted and final integrated checks pass, or blocked chains have exact owners/next actions. For an open-ended run ("keep going until you hit a limit"), an empty queue is not the stop condition: refill it (more candidates, second picks, fix passes on weak items) and stop only on the user's limit, a real quota/capacity stop, or a blocker.

### Machine capacity

Workers that run on this machine share its CPU, memory and the provider's local app-server; one orchestrator's fan-out can abort every project's workers at once. Before each local dispatch check the 1-minute load (`sysctl -n vm.loadavg` or `uptime`) against the core count and the number of workers already running. Hold new dispatches while load exceeds ~1.5× cores, keep at most ~6 concurrent local workers by default, and space launches ~20 s apart. "Burn the quota" means keep the queue full, never unlimited concurrency. Run at most ~2 native or release builds or full test suites at once, since timeouts under load look like flaky tests. On a laptop, keep the machine awake while workers run (on macOS, `caffeinate -i` for the run's duration); a sleeping host freezes every worker. When a provider reports a usage/quota limit, park that provider's lanes until its reset time and reroute or report; re-dispatching to it only fails again.

The optional [frontier checker](../scripts/ready_frontier.py) validates a small JSON task graph and reports ready/waiting work. It is a read-only snapshot, not a scheduler, resource lock, or authority to execute. Use it only when a graph saves real coordination work; its `--help` describes the schema.

## Competing bake-offs for unresolved high-stakes designs

When a consequential design has genuinely close competing approaches and cannot be settled on paper, run a bounded bake-off: give independent workers the exact same requirements and comparison rubric (keeping solution-specific assumptions separate), evaluate both against the shared brief without shifting criteria mid-run, and synthesize the strongest coherent winner. Do not turn routine reversible choices into a competition.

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
4. **Authority**: what the user granted, quoted, and the exact external target if there is one.
5. **Commands** to run: the project's verify, seed and gate commands.
6. **Shared invariants versus slice freedom**: tokens, voice and tests are kept; layout and concept are designed fresh for this slice.
7. **Extra sections to read**, only if the card's list does not cover the task.

Never restate what the cards say. Give facts, not your hypotheses: an unverified hunch stated as fact steers the worker wrong, so label it as a hunch or leave it out. For ambiguous or costly slices, tell the worker to restate the goal first. A redo brief quotes the user's feedback word for word; "remove X" must cite the user line it rests on.

**Host settings.** The host's own `role`, agent-type and model parameters come only from the values its delegate tool lists in this session; load the tool's schema before the first call, and again after a compaction. A card name is not a host role. When the worker cannot read this package, paste the two card files inline. For performance, simplification or hardening slices, make the brief deeper on the contract, not wider in scope, and pair it with a strict gate. Reserve your strongest reviewer for three moments: before locking a multi-file plan, after the same failure twice, and for a final contract audit.

### Project card

Facts that hold for every worker on one project belong in one project card, not in each brief. Use the project's existing verify skill or agent-instructions file. Otherwise use a `WORKER-CARD.md` in the repo, or in the task folder when repo writes are not authorized. It holds:

- standing grants from the user, quoted and dated
- test accounts and test servers
- the verify, seed and gate commands
- device IDs
- paths workers must not touch
- traps, each stated as a fact with its consequence

When a worker reports a trap, a new command or a test-data side effect, add it to the card in the same turn, so the next worker reads the fact instead of rediscovering it.

### Size work; hand back without losing state

One unit of work per worker. Give a fix round, a retry or the next queue item to a fresh worker, with:

- the original brief
- every later directive
- the prior report and branch

Resume an existing worker only when its state is expensive to move, such as a running device session or a long local build. A worker that returns `PARTIAL` leaves a checkpoint file. Its continuation gets the same brief plus that path, and re-verifies the last recorded step first. Keep both rules in place: small workers save context, and the checkpoint and re-verification keep accuracy.

### Keep the orchestrator thin

The orchestrator plans, briefs, integrates and accepts. Device driving, screenshot loops, build debugging and log digging go to a worker, usually a verifier or implementer, even when the loop looks short. The orchestrator opens contact sheets and the specific frames in dispute, not dozens of images. It may run a deterministic gate itself when one command decides pass or fail, as in the integration rerun below.

A worker may hand mechanical capture, such as recording rows or taking frame sets, to a cheaper-model sub-worker. Do this only when the brief allows it and the capture is bulk and mechanical (many screens or frames). Keep the judgment in the worker. The sub-worker's brief maps every Proof row to a named capture or measurement, and the worker takes its own captures for every Proof row before giving a verdict. In a 2026-12-09 test the cheap sub-worker skipped the two checks it was not told to measure (clipped label, dark-mode contrast) and tabbed to the first link only; the verifier caught all three with its own captures, so accuracy held but little work was saved. For a single page, the worker captures it itself.

### Returns

Reports are leads, not acceptance. A report missing the shape in `worker.md` (status line, evidence paths, source identity) is re-run once with the same brief plus a note naming what was missing; after a second miss, record a gap. "Not reproducible", "not a bug" and "too risky, stopped" are results, not failures. Reviewers judge evidence only: no trading approvals, and never downgrade a real finding to keep the peace. For shared append-only files that many workers extend, such as fixtures and changelogs, set a merge rule or serialize the merges.

## Coordinate rather than duplicate

Keep an owner/status/dependency map. Continue independent work while another lane is blocked. Before retrying a slow external action, inspect the existing worker's status and any uncertain outcome. When a worker runs past its expected wall time, check its status directly (task status, its own log or rollout) rather than waiting on a completion notification that may never arrive. Long gates inside a worker run detached with their exit code written to a file, so a killed worker does not take the result with it. Interrupt only when needed for a new instruction, risk, or abandoned work; preserve process/checkpoint state before replacing an owner. Do not launch duplicate workers for the same pending mutation.

Keep routine messages compact and link raw logs. Useful context is a source or acceptance criterion, not the entire transcript. New directives reach affected workers explicitly. A worker's or reviewer's recommendation cannot settle a user-owned decision. Before acting on a finding about scope, platform support or product behaviour, ask the user one question; do not dispatch a fix for it.

Before asking the user for access, an account or permission, search the checkpoint, memory and project card for a standing grant, and search the project for test accounts and test servers. Ask only when none covers the action.

## Integrate and review

Reopen the actual diff/artifact and verify reported tests; reports are leads, not acceptance. Check for truncated/incomplete worker exits (confirming requested verification actually ran) and inspect newly introduced escape hatches (`as any`, lint disables, `force: true`, silent validation fallbacks). Resolve conflicts before integrating. Review standards and contract conformance separately. Give an independent reviewer the final source and contract before implementation rationale, and prefer cross-family review over same-model self-review when multiple model families are available. Verify a background task is still running before issuing a wait call. Rerun relevant gates on the integrated artifact yourself, including real boundaries a fixture missed.

### Review round limits

A **round** is one review verdict on the same work package. Splitting a package starts fresh counts for the new pieces only. A follow-up PR that chases the same invariant (for example "the list must never move") continues that package's count rather than starting at 1. Keep a per-package `rounds` column in the checkpoint (count, reviewer family, last verdict) so the count is read, not remembered.

Spend tokens on evidence before opinion: rerun the gate, add a failing case, or repeat a noisy measurement before adding another reviewer. Abstract review of a plan tends to produce invented risks, so answer open questions with a prototype instead.

**Review loops.** Before any loop of the form "review until the reviewers agree", record in the checkpoint:

- the scope: design, function or both
- what counts as blocking versus polish
- the pass rule: a sustained bar such as 5 of 6 items GOOD in two consecutive rounds, never "every item passes in the same round"
- a round and usage budget
- that items that already passed are frozen, not rebuilt

Calibrate each reviewer on 3–5 items the user rates, and run the loop only if it agrees with the user on at least 4 of them. After two rounds where the reviewers disagree, ask the user.

- Rounds 1–2: normal review-and-fix.
- Round 3: change the approach before reviewing again (freeze the written contract, add a deterministic check for the recurring defect, or re-split the package), and use a reviewer from a different model family than rounds 1–2.
- Round 4+, or merging over a REJECT: only with the user's sign-off, recorded in the checkpoint before the round-4 dispatch or the merge.
- Any round: stop once no finding this change introduced stays above low priority after your own [triage](pr-readiness.md#triage-feedback-without-accumulating-defensive-patches). Each fix is new code a reviewer can flag again, so waiting for a reviewer to go fully green grows the change instead of finishing it.

A run blocked by a provider's content filter goes to a different model; resending the same prompt to the same model gets the same block.

Reuse the project's existing findings/knowledge convention and authorized destination. Durable notes carry dates and source identity, not timeless claims about changing code. Update stale facts explicitly. A new wiki or recurring schedule is a separate choice, not a prerequisite to delegation.

## Decompose around contracts, not job titles

Good boundaries produce independently inspectable artifacts: one investigator maps actual API behavior, another owns an isolated component, and one integrator connects their accepted contracts. “Frontend team” and “backend team” are not sufficient boundaries if both will edit shared types or change the meaning of an endpoint. Settle the shared contract first, or have one owner evolve it while other workers return findings.

Example ready graph: A establishes a backward-compatible response shape; B implements its consumer and C adds a separate exporter; D verifies their combined journey. B and C start only after A's change is integrated and checked in their input source. D needs B and C. A documentation correction with no dependency can proceed immediately. A worker saying “A is done” is not enough if its files have not reached the integration state.

When a worker reports an unexpected shared-file change, pause that lane and inspect the actual diff before integrating. Preserve the other writer's work; do not resolve overlap by blindly accepting the latest file. If tasks repeatedly need each other's unfinished changes, merge ownership rather than coordinating a fragile dance.

Review has a different job from implementation. Ask one pass whether the user's requested behavior and scope are met, and another risk-focused pass whether the solution is correct, maintainable and safe in its context. These can be sequential rather than separate agents. Changes touching money/payments, authentication/permissions, data migrations, deploys, or destructive deletes always warrant an independent risk-focused review pass plus explicit human approval before irreversible execution. Concrete findings need location, triggering condition, impact, and a check or evidence. Guard against review collusion or rubber-stamping in multi-agent setups by passing the contract and raw artifact before the implementer's rationale and requiring reproducible evidence; count neither review votes nor worker count as proof.
