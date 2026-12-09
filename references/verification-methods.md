# Build evidence that can catch the mistake

## Describe the product to discover missing behavior

For unfamiliar products, broad improvement requests, or incomplete acceptance coverage, walk the in-scope product feature by feature. For each feature record a stable name, real entry path, preconditions, user actions, visible outcome, failure/recovery behavior, and source/evidence pointer. Separate intended behavior, observed behavior, and unknowns; contradictions become findings rather than silently rewriting the spec to match the app.

Use this map to select acceptance journeys and locate features on later runs. Keep it bounded to the request, update affected rows when behavior changes, and inspect the actual runtime before marking a row verified.

A useful row reads like an executable recipe: `Draft restore | open editor with an existing saved draft | change one sentence, save, close, reopen | the saved sentence appears once | failed save leaves edits available | editor route + storage adapter + capture`. “Editor works” cannot guide a later check. Give each row a stable ID and point to the command or steps; do not make a second prose spec that drifts independently from behavior and tests.

Sample at meaningful boundaries. For an empty-state copy edit, inspect that state and its neighboring action. For a new upload flow, follow selection, validation, transfer, processing, useful result, and failure/retry because those boundaries can fail independently. A feature inventory is a map for coverage selection, not an obligation to exercise every product feature on every change.

### Use the same interruption questions across the scoped features

For every feature included in a behavior map, consider the same seven interruption families. Adapt examples to the product; record observed behavior, unresolved behavior, or a reason it is not applicable rather than inventing unsupported states:

- Explicit user cancellation, such as Escape, Stop or a cancel control.
- A competing user action while work is pending, such as changing mode or starting another operation.
- An event that ends the interaction normally, including completion triggered elsewhere.
- Environmental disruption, including lost focus, network failure, timeout or expired authentication.
- Loss of the page or process, including reload, closure or backgrounding.
- Concurrent changes to the target, including another editor's update, deletion or lock.
- Changes in the input path, including device handoff, autofill, cancellation or a closed stream.

Repeat these questions across the scoped map so cross-feature inconsistencies become visible. Scale execution to the task's risk and actual capabilities. Do not expand a label fix into a whole-product audit. For relevant cases, capture the starting state, interrupted event, expected ownership/recovery and observed outcome; a filled checklist without exercising behavior remains a map, not runtime proof.

## Turn repeated verification into a reusable tool

When agents repeatedly reinvent setup or interaction scripts, inspect existing harnesses first. If the missing automation is within scope, create the smallest project-local commands for launch, doctor/readiness diagnosis, controlled interaction, evidence capture, and owned cleanup. Store reusable harnesses and independent oracles in a durable workspace/repo directory (never `/tmp`-only, where OS sweeps can wipe them), and expose a fast inner-loop pre-check whenever the full suite takes tens of minutes. Reuse the project's auth/test-data seams, expose readable help and machine-readable outcomes, and make destructive operations explicit rather than implicit in setup. No new service, package, account, or persistent job is required by this method.

Design the command contract before its internals. An existing project script can expose operations such as:

- `doctor`: identify missing dependencies, wrong build/runtime, occupied resources and auth requirements without silently repairing account/security settings.
- `start`: launch an owned instance and return its identity/endpoint when a bounded readiness probe passes.
- `run <journey-id>`: consume explicit fixture/input and mode, drive the real interface, assert an observable result and return a nonzero outcome on failure.
- `capture <run-id>`: retain relevant output, logs/screenshots and source/runtime identity with secrets redacted.
- `stop <run-id>`: preserve evidence, then stop only the instance/state the run owns.

These are illustrative operations, not five mandatory new commands. Reuse a test runner, existing scripts or one small command where sufficient. The tool should distinguish setup blocked, product assertion failed, inconclusive and passed in its output. Do not swallow a failed command and print success from cleanup. Use explicit input/state directories, bounded waits and deterministic seeds/time where relevant so a second run does not accidentally pass on the first run's output.

**Trigger:** the second time anyone (you or a worker) runs the same manual check by hand (seeding a state, driving the same tap sequence, grepping the same logs), stop and turn it into a project command with `--help`, a machine-readable result (JSON or exit codes), and `--dry-run` for anything that writes. Record it in the project card and cite it in later briefs as `run: <command>` instead of describing the steps. Commands write long output to a file and print only the outcome and the file path, so a worker's context does not fill with logs.

Connect commands to the feature map, then execute one representative journey from clean owned state. Verify the harness actually launches the intended build, reports its own setup failures separately from product regressions, preserves evidence through cleanup, and stops only owned resources. For a repeated edit or codemod, prove safe reruns on an owned sample before broad application; do not build an automation framework for a one-off change. A generated but unrun helper is a draft. Reuse it on subsequent slices; maintain the affected map/recipe when source changes.

## Challenge a green test suite

Hashes and source comparisons establish artifact identity; repeating them cannot substitute for testing the user-visible result. Choose evidence that could actually contradict the requested outcome, rather than accumulating identity checks as proof of correctness.

### Choose an oracle and a boundary that can disagree

First name the promise, input and external observation. For “saving makes the draft retrievable,” save through the supported interface and retrieve it through that interface; checking that a private storage helper was called ties the test to wiring. For a storage adapter whose promise is a schema/transaction constraint, a direct database assertion can be the correct boundary. Choose by contract, not a blanket ban on one assertion style.

Use an independent oracle: a worked example, specification, known-good fixture or independently validated implementation. If a total should be 37, assert 37 from the worked example; do not calculate the expected value by copying the same loop and rounding policy as production. A snapshot is useful only when someone inspected the baseline and the changes it captures matter. Auto-updating every snapshot after a failure can erase the evidence.

Judge both directions: a plausible user-visible break must fail; a behavior-preserving internal refactor should keep passing. Useful examples:

| Promise | Sensitive observation | Hollow substitute |
| --- | --- | --- |
| Invalid input never sends an external request | Exercise invalid input; observe no request at the external seam, paired with a valid case proving the observer can see a request. | Assert an internal validator ran. |
| Retry creates only one result | Deliver the relevant duplicate/retry sequence; read back one result and required effects. | Assert a helper was called once in a scenario that never retries. |
| Created record is usable | Create and retrieve through supported operations; compare meaningful fields. | Assert a fixture object contains the fields the test itself assigned. |
| Wrong owner cannot access data | Exercise two identities and verify denied access at the real policy boundary. | Search source for a permission-check function name. |

Mocks belong where control or isolation is needed: external services, clock/randomness, and sometimes storage or filesystem. Prefer the project's real local/test store when its semantics matter. Mocking every internal collaborator proves an imagined conversation among stubs, not the integrated behavior. Conversely, payloads and call counts at an external boundary can be legitimate behavior, such as “emit once” or “do not charge on invalid input.” Keep local fixture proof distinct from real-provider acceptance.

For a suspicious test, ask what observable contract it owns, which credible regression would make it fail, and what distinct risk it adds beyond existing coverage. Prefer the actual caller boundary; avoid production hooks whose only purpose is helping a test inspect internals.

Give each observable contract one primary regression owner at the strongest faithful boundary. Add another layer only for a distinct transport, persistence, security or lifecycle risk; do not replay the same regression at every crossed layer. Retain genuinely different contracts rather than deleting tests by count.

Preserve an immutable baseline of both implementation and tests before comparing variants, and never edit an HMR-watched app while a baseline check is running against it. Make repeat runs load that baseline rather than silently treating the improved suite as the original. On an isolated owned copy, introduce one plausible defect or negative input. A valid challenge runs and demonstrates wrong behavior. If the intended test stays green, improve its independent expected result or covered path. Compilation errors, unrelated failures, timeouts, and equivalent mutations do not establish sensitivity. Restore the baseline and rerun it.

Reject soft corner-cutting in verification:

- **No tautological post-hoc unit tests:** never write unit tests *after* the code that merely restate the implementation, confirm a feature exists, duplicate simple typechecks, or mock unstable external provider shapes — they pass vacuously while breaking on every refactor. Prefer **E2E / contract tests that produce a verifiable, repeatable artifact**; when testing in isolation, **list all concrete failure modes first, then write the code**.
- **No hollow or no-op tests:** reject tests that only assert "does not throw," inspect invisible Suspense/fallback placeholders, or run against empty/no-op event streams where deleting the feature still passes. For non-trivial new regression or invariant tests, confirm you **see it fail** against the broken/reverted behavior before trusting the green pass.
- **Escalate verification strength proportionately:** climb from strict types (making illegal states unrepresentable) → **expect/fixture tests** (capturing legible serialized outputs to shrink review surface) → **property-based tests & fuzzing** → **full-system deterministic simulation testing (DST)** → **formal proof** (where tractable, falling back to empirical tests and browser/computer-use checks where proof isn't practical).
- **No unverified "flaky" dismissals:** never dismiss a failing test as flaky or unrelated without reproducing it or citing isolating evidence.
- **No green-check shortcuts:** make a failing check pass by fixing the cause, never by loosening the check. Judge a change only with checks it cannot edit: read gating tests, rules and review criteria from the base branch, and treat a change that also rewrites its own gate as unverified. Wait on the operation or an event it emits rather than a fixed sleep or network-idle wait; run the real implementation and mock only the external edge; keep assertions unconditional (not behind if/catch/ternary); surface every rejection instead of an empty catch; fix a test that passes on rerun rather than adding retries or a longer timeout; assert ordering rather than a wall-clock upper bound.
- **Real interaction boundaries:** prove UI reachability with real pointer/touch hit-testing and focus navigation, not synthetic `element.click()` or `force: true` overrides, and verify clipped or scrollable containers remain reachable.
- **Continuous and off-grid boundaries:** sample beyond happy discrete grid points (for example, between preset angles, or past cache/scan caps at `cap + 1`).
- **Clean lifecycle and honest metrics:** collect or stop owned background test processes before finishing, and never present uncalibrated heuristic scores as calibrated probabilities.

Use a small challenge matrix when coverage is suspect: remove the guard, return the wrong owner/value, skip a required write, perform the effect twice, or accept a stale completion, choosing only mutations credible for this contract. Confirm the variant builds and actually reaches wrong behavior, then run the intended check. Classify it as detected, survived, invalid setup, equivalent, or inconclusive. Only detected/survived behaviorally valid variants say something about sensitivity. For a real bug, the observed original failure is usually a better challenge than inventing a mutation.

Keep distinct security, compatibility, storage, transport, and lifecycle contracts. Do not delete tests by count, slowness, or an E2E-only slogan. For authorized removal, identify remaining proof first; a failing baseline may reveal a product bug.
