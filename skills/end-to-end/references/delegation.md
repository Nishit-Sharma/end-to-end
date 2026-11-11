# Bounded delegation and integration

Use agents only when the host supports and authorizes them. Delegate independent research, disjoint implementation slices, or fresh review where it improves the result. For tightly coupled work use one owner; parallel activity is not throughput when workers race on the same state. Without agents, run the roles sequentially and label self-review.

Before fan-out identify blocking setup, independent lanes, shared resources, and the smallest safe decomposition. Give separate files/checkouts/state directories to independent writers. Where one shared object is necessary, use one writer or actual serialization supported by the project, not a promise that writers will be careful. Only one controller should drive a shared browser/device/app instance at a time.

## Execute the ready frontier

For multi-item work, give each item an ID, observable result, real prerequisites, and exclusive resource needs. Distinguish a worker's returned artifact from accepted integration. An item is ready only when its prerequisites are integrated and checked, its inputs exist, and its resources are available. Remove dependencies that are merely habitual ordering.

Dispatch ready work within available capacity. After each accepted integration, recompute readiness rather than waiting for a whole batch. Confirm the worker's source includes its prerequisite changes. A failed prerequisite blocks its descendants, not unrelated items. Diagnose cycles and missing IDs before spawning. Finish when required items are accepted and final integrated checks pass, or blocked chains have exact owners/next actions.

The optional [frontier checker](../scripts/ready_frontier.py) validates a small JSON task graph and reports ready/waiting work. It is a read-only snapshot, not a scheduler, resource lock, or authority to execute. Use it only when a graph saves real coordination work; its `--help` describes the schema.

Source: [Matt's implementation workflow](https://x.com/mattpocockuk/status/2090744569960824949), current [implement-spec](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md) and [to-tickets](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md). Accepted-integration gating is this package's stricter adaptation. No tracker, commit, or branch operation is implied.

## Handoff contract

Give each worker:

1. Outcome and observable completion criteria.
2. Owned files/resources, excluded work, integration owner, and dependencies.
3. Exact relevant user authorization and restrictions, including later changes. No commit, send, publish, deployment, install, or other reserved action by implication.
4. Minimal authoritative pointers: source/revision, contract, existing project knowledge, raw artifacts, and current checkpoint. Paste context only when the worker cannot access its source. Start independent work in a fresh context where supported.
5. Required checks, evidence formats, and what those checks miss.
6. A short report contract: useful result first; changed paths; commands/results; exact source identity; observed versus inferred claims; blockers and next permitted step. For a blocker include action, target, reason, completed work, and denied/pending/uncertain status. Send an early update for a material discovery or scope change.

Pass the task-specific procedure inline when the worker cannot access this package. Do not assume its role name or parent context carries necessary instructions.

## Coordinate rather than duplicate

Keep an owner/status/dependency map. Continue independent work while another lane is blocked. Before retrying a slow external action, inspect the existing worker's status and any uncertain outcome. Interrupt only when needed for a new instruction, risk, or abandoned work; preserve process/checkpoint state before replacing an owner. Do not launch duplicate workers for the same pending mutation.

Keep routine messages compact and link raw logs. Useful context is a source or acceptance criterion, not the entire transcript. New directives reach affected workers explicitly. A worker's recommendation cannot settle a user-owned decision.

## Integrate and review

Reopen the actual diff/artifact and verify reported tests; reports are leads, not acceptance. Resolve conflicts before integrating. Review standards and contract conformance separately. Give an independent reviewer the final source and contract before implementation rationale. Rerun relevant gates on the integrated artifact yourself, including real boundaries a fixture missed.

Reuse the project's existing findings/knowledge convention and authorized destination. Durable notes carry dates and source identity, not timeless claims about changing code. Update stale facts explicitly. A new wiki or recurring schedule is a separate choice, not a prerequisite to delegation.
