# Compact continuity

Use the project's existing findings/work-log convention. Otherwise keep one task-specific note in the permitted workspace or temporary directory. A one-step edit may keep its record in working context. Do not overwrite another task's note or publish private raw sources.

Keep only what the next worker needs:

- Workflow pin (top 2 lines of the file). Line 1 is an instruction, not a label: `After compaction, before any edit or dispatch: reload <abs path>/SKILL.md, <abs path>/references/<a>.md, ... (one read each, in full); re-load deferred tool schemas (e.g. delegate_task) before calling them.` Line 2: active depth, the project card path, and settled invariants vs. slice-specific freedom. Workers get the role-card line from [delegation](delegation.md#brief-workers-with-role-cards), not this list.
- Contract: outcome, scope, finish criteria, authority, exclusions, pending user decisions.
- Identity: repository/branch/base/HEAD and dirty-file or artifact hashes; runtime build/bundle identity when relevant.
- Requirements/aspects: pending, applied, verified, blocked, deferred, or not applicable; decision/procedure changed and raw evidence pointer. Reading a file is only read.
- Decisions: settled, proposed, or unknown; source/authority, consequence, owner/next step.
- Work: lane owners, changed files, integration status, next action, owned processes/resources and cleanup plan.
- Evidence: check/procedure, UTC timestamp, source identity, surface, real/fixture/static mode, result, raw pointer, uncovered boundaries.
- Review: exact target, independence, findings, disposition, checks invalidated by later edits, and the per-package `rounds` column (count, reviewer family, last verdict) that the [round limits](delegation.md#review-round-limits) read.

Take every timestamp from the clock (`date -u +%FT%H:%MZ`) at the moment you write it. A time estimated from memory drifts by hours across compactions and corrupts the timeline the next resume relies on.
- Blockers: failed gate, attempts, reason, exact missing input/capability/permission, owner, next permitted action.

Use status fields according to their subject: guidance can be read/applied; acceptance can be pending/verified/blocked. Do not collapse a read receipt into verified acceptance. If a machine-readable ledger is used, follow its declared schema rather than inventing status synonyms.

Keep logs/screenshots outside the compact note, with redacted pointers. This record contains operational facts, not hidden reasoning or new authority.

On resume compare the latest request/permissions, repository and branch, dirty state, artifact hashes, process/build identity, and evidence availability. Reopen relevant sources. Same HEAD with a changed working tree is different evidence. Mark mismatched checks stale, inspect intervening edits, and rerun affected gates. A previous done label cannot settle today's acceptance or override a denial.

## Keep evidence recoverable

For potentially large outputs, preserve the complete authorized result in a task-owned file before displaying an excerpt when tools support it. Record size/path and inspect targeted ranges. If output was truncated, recover relevant complete evidence before drawing a whole-result conclusion. Saving output does not authorize exporting sensitive data. Keep reusable verification harnesses, oracles, and project scripts inside the workspace/repo rather than only in OS temp directories (`/tmp` can be purged across reboots or long runs). A screenshot/capture or probe script run a second time is reusable: move it into the workspace and fix it once (stable waits, visible-only selectors, one retry) instead of rewriting it per run.

Rewrite the compact current-state note in place rather than appending obsolete narration so status files stay small and scannable (never accumulating hundreds of kilobytes of historical chatter). Retain pointers to accessible original logs/history. After compaction, do what the Workflow Pin's first line says, then recover missing decisions from primary sources (especially the latest correction and authority); do not infer that an omitted item was resolved. No host transcript access is assumed.

- **Lean memory and thin-parent hygiene:** persist only what cannot be re-derived from code, git, or primary files (user decisions, constraints, non-obvious findings, open progress). Keep heavy iterative screenshot or log-inspection loops inside bounded workers (returning only compact findings and final specimens to the parent): the parent opens contact sheets, not dozens of individual images, because each image read is the fastest route to another compaction. Keep the checkpoint under ~12 KB: replace a changed row with its current value and move superseded history to a sibling `*-history.md`, rather than nesting "(was: …)" chains. Load a compact index on resume rather than every historical file, and prune stale or superseded entries during handoffs.
- **Raw record first, summaries derived:** keep command logs, transcripts, and source excerpts append-only, and treat the checkpoint and notes as views that point back to them. When a detail is missing after compaction, search the raw record before trusting a summary. For long research, update one running synthesis per new source and flag contradictions with earlier claims.
- **Pausing at a pending decision:** before stopping for a user pick or approval, update the task checkpoint even if nothing was built: the exact pending choice, artifact links, reviewer status, the next permitted action, and still-valid operating facts such as the user's dev URL, port, and launch command.
- **Feedback ledger for visual and taste work:** split each piece of user feedback into item rows (`item | status: open/fixed/approved | render evidence path`) and mark an item fixed only with a rendered capture. Approved items become invariants listed beside the Workflow Pin (logo placement, header material, footer texture, picked references); changing an invariant, even for performance, needs the user's OK first. Re-read the ledger before each new round and report against its rows.
- **Skill edited mid-session:** when this skill or a role card changes while you run, reload the changed files before your next dispatch; a long session otherwise keeps working from the old rules.
- **Bidirectional mode handoffs:** checkpoints are not only for session end — use them to hand off cleanly into a focused sub-mode (e.g., spec clarification -> UI prototype -> back to spec) carrying only settled constraints, then return the chosen direction and evidence to the parent loop.
- **Continuous orchestrator ownership & instruction-drift canary:** one orchestrator should own the full delivery continuously across compactions rather than fragmenting ownership across new threads. Keep the orchestrator thin so compactions stay infrequent and lossless. Watch for early drop of small standing rules or formatting invariants (small rules tend to slip before factual drift appears) — when drift appears, refresh the compact checkpoint (preserving the Workflow Pin at the top) and reload only the active phase references in full.

## Example of a useful resumption note

For an import change, a compact record might say:

- Contract: CSV import preserves row order and rejects malformed headers; local implementation only.
- Current artifact: named source revision plus dirty-diff fingerprint; app instance and build ID recorded separately.
- Verified: parser fixture with quoted commas and duplicate-row replay, with exact command and raw log pointer.
- Open: real upload-to-persisted-record journey; a fixture never exercised authentication or storage.
- Decision: unsupported columns are ignored only because the supplied spec says so; duplicate header policy is unresolved.
- Next: inspect the existing upload handler, then run one authorized test upload; do not publish or alter production data.

This is more useful than “backend done, frontend in progress.” A next worker can recover both the work and the limits. Preserve the input that produced a conclusion as well as the conclusion, especially a rejected design, an unresolved user choice, or a non-obvious regression case. If a pointer is no longer readable, treat the fact it supported as unverified until recovered.
