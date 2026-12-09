# Expose the structure hiding in behavior

## Extract implicit state machines

Use for tangled flags, async flows, retry/cancellation bugs, or a requested state audit. Scope the subsystem first; an app-wide audit inventories candidates before choosing a migration.

1. Trace where related flags/status values are read and written. Group values governing the same user lifecycle; enumerate reachable combinations from real transitions, not every mathematical combination.
2. Write a state/event table or diagram. Each edge names its guard, state change, side effect, and code location. Distinguish implemented behavior from desired behavior and missing evidence.
3. Identify impossible combinations, duplicated transitions, late callbacks after cancellation, retries, and recovery paths. State the invariants and what users observe when one breaks.
4. Rank candidate fixes by user experience, maintenance cost, and how reliably another agent can understand/change the system. An explicit reducer or transition function earns its place when it removes ambiguity; a framework installation is not the goal.
5. With implementation authority, migrate one bounded lifecycle, preserve legitimate behavior, and run event-sequence regressions through the real interface. Keep model and code correspondence visible. A diagram alone is not a fix or proof.

### Make the state model carry the rule

Use state names the reader recognizes and retain the data that makes each state meaningful. For an asynchronous search, `idle`, `loading(requestId, query)`, `ready(query, results)` and `failed(query, error)` say more than independent `loading`, `hasError` and `hasResults` booleans. Whether old results remain visible while loading is a product decision: represent that deliberately rather than accidentally preserving a stale flag. Independent facts, such as connectivity and editor content, need not become one giant cross-product enum.

One bounded transition example:

| Current state | Event and guard | Next state / effect | Observable rule |
| --- | --- | --- | --- |
| Idle or ready | Submit query A | Loading request A; start work | UI identifies the pending query. |
| Loading A | Submit query B | Loading request B; supersede A | The latest requested query owns the result surface. |
| Loading B | A completes | Ignore A for current results | A late completion must not replace B's results. |
| Loading B | B completes successfully | Ready B with returned results | Results correspond to the active query/identity. |
| Loading B | Cancel | Prior stable/idle state per contract | A later B completion cannot revive cancelled work. |
| Failed B | Retry | New attempt identity for B | A delayed failure from the first attempt cannot fail the retry. |

Bind each row to the actual handler/guard/effect. Request IDs are one possible mechanism, not a universal prescription. Determine where cancellation actually stops work versus merely suppresses its result. Treat user input, network completion, timers, process restarts, and external callbacks as separate event sources. Enumerate what happens to an unexpected event: ignored, rejected, queued, or a defined transition. Do not silently fall through to success.

Test sequences rather than isolated snapshots: submit A, submit B, complete B, complete A; cancel before completion; retry before the old failure returns; restore after restart when persistence is part of the contract. Assert caller-visible results and external effects, not flags the test set itself. A state workbench can inspect each visual branch but cannot prove event ordering or a race fix.

Separate the pure decision from the effect when that clarifies ownership: `(state, event) → next state + requested effects`, with effect completions returning as events. Keep a direct handler when it is already clear. Treat explicit state machines as inspectable, composable building blocks rather than brittle prose workflows, and draw the statechart before model-checking invariants so both UX flow and edge cases are visible. For local-first or sync-engine UIs, keep one canonical server source of truth, drive live reactive client queries from it, and pair optimistic writes with **automatic rollback on failure**. A reducer, library or diagram earns its cost only by making transitions/invariants easier to change and verify.

### Use a bounded model only when it adds coverage

For a consequential race with many interleavings, identify atomic actions at the actual code's granularity, map each guard and mutable value back to source, and state bounds such as two clients and one retry. Keep independent regions independent. Prefer lightweight, fast state-machine/TLA+ checkers where available (including zero-Java binaries with machine-readable output and trace conformance checking that validates real runtime logs against the spec, or typed spec/contract tools for TypeScript stacks). When simplifying or auditing complex protocols, apply six targeted formal checks where proportionate:

- **State minimization:** collapse observationally equivalent redundant state and prove behavior is preserved.
- **CEGAR refinement:** start with the minimal abstraction; classify counterexamples as spurious versus concrete before refining.
- **Weakest assumptions:** from a minimal violation, derive the weakest assumption that restores the guarantee.
- **Hyperproperties:** check determinism, noninterference, and cross-tenant non-leakage where two runs interact.
- **Termination:** give an explicit progress/ranking argument for retry or polling loops, or characterize divergence.
- **Discriminating experiments:** design the smallest test that eliminates whole families of competing hypotheses.

Label safety (“never show a result from another account”) separately from progress (“an accepted job eventually reaches a terminal state”), including scheduler/network assumptions needed for the latter.

Replay a model's counterexample through reachable application entry points. If it cannot occur in the implementation, first challenge the model's abstraction or scheduling assumptions; do not report a real defect merely because a simplified model fails. If code does reproduce it, turn the trace into a regression sequence. Demonstrate the checker catches a deliberately broken variant when feasible, and retain omitted behavior. Never weaken the invariant to make the model green. A design-only model can support a design decision while runtime correspondence remains unverified; no checker installation or live mutation follows from this guide.

Exit: scoped machines and invariants are accounted for; each accepted change has reproducible transition evidence. Formal checking remains optional and bounded.

## Separate mutable ownership before adding a lock

Identify the actual shared object and why it must be shared. Two workers updating independent fields in one JSON file still race on one read-modify-write operation. If their outputs are independent facts, give each an owned file/key and combine at the read boundary. Use one shared writer, a transaction, atomic compare-and-swap or a lock only when a canonical invariant really requires shared mutation.

For a required shared record, state what must be atomic and how failure releases ownership or recovers. Test the collision at that boundary: two updates from the same version, duplicate delivery, interruption after the external effect but before acknowledgment. “The workers promise to take turns” is not concurrency control. In a documentation-only audit, report the unsafe sequence and proposed ownership mechanism rather than changing runtime coordination unasked.

## Diagnose co-change instead of chasing symptoms

Use for recurring cross-file fixes or a structural refactor. List concrete problem locations and consequences. Compare domain ownership, dependency edges, and available history of files changing together. Shared commits are clues, not proof of a shared responsibility.

Classify the friction: pieces that must change together but hide that relationship; pieces coupled despite changing for different reasons; or machinery with no independent useful role. Flags/retries/wrappers are investigation clues, not automatic deletion targets.

Group several symptoms under the structural fix that would remove their shared cause. Test the proposed boundary against an example future change: does knowledge become local, or merely move behind more forwarding layers? Preserve behavior pins while making authorized moves; recheck dependency edges and callers afterward. Keep unavoidable coupling explicit.

Build a small evidence chain: `requested change → touched places → duplicated domain fact → proposed owner → callers that become simpler`. For example, if adding an export format repeatedly edits a validation switch, label map, serializer selector and extension table, inspect whether these encode one format definition. A typed format registry may localize that definition. If authorization rules differ by deployment, folding them into that registry merely because they share the word “format” would hide a different responsibility.

Use history as a lead, then read the code. Bulk formatting, generated files and broad commits can create false co-change signals. Likewise, two files can be coupled through a persisted format without appearing together in recent commits. Compare actual dependency edges, external readers and the relevant change examples, not just the graph's visual shape.

Prefer moving knowledge to its real owner over inserting a generic `utils` layer. State what becomes easier: a new format is one definition, a lifecycle rule has one transition owner, or a storage detail no longer leaks into every screen. Check the deletion test and dependency categories in [engineering](engineering.md) before adding a seam. Re-run preserved behavior and inspect dynamic/config/string callers after the move.

Exit: the scoped symptoms have dispositions, the new boundary reduces a demonstrated change burden, and affected behavior still passes. No unbounded architecture sweep is implied.
