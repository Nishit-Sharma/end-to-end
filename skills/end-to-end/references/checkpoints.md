# Compact continuity

Use the project's existing findings/work-log convention. Otherwise keep one task-specific note in the permitted workspace or temporary directory. A one-step edit may keep its record in working context. Do not overwrite another task's note or publish private raw sources.

Keep only what the next worker needs:

- Contract: outcome, scope, finish criteria, authority, exclusions, pending user decisions.
- Identity: repository/branch/base/HEAD and dirty-file or artifact hashes; runtime build/bundle identity when relevant.
- Requirements/aspects: pending, applied, verified, blocked, deferred, or not applicable; decision/procedure changed and raw evidence pointer. Reading a file is only read.
- Decisions: settled, proposed, or unknown; source/authority, consequence, owner/next step.
- Work: lane owners, changed files, integration status, next action, owned processes/resources and cleanup plan.
- Evidence: check/procedure, UTC date, source identity, surface, real/fixture/static mode, result, raw pointer, uncovered boundaries.
- Review: exact target, independence, findings, disposition, checks invalidated by later edits.
- Blockers: failed gate, attempts, reason, exact missing input/capability/permission, owner, next permitted action.

Use status fields according to their subject: guidance can be read/applied; acceptance can be pending/verified/blocked. Do not collapse a read receipt into verified acceptance. If a machine-readable ledger is used, follow its declared schema rather than inventing status synonyms.

Keep logs/screenshots outside the compact note, with redacted pointers. This record contains operational facts, not hidden reasoning or new authority.

On resume compare the latest request/permissions, repository and branch, dirty state, artifact hashes, process/build identity, and evidence availability. Reopen relevant sources. Same HEAD with a changed working tree is different evidence. Mark mismatched checks stale, inspect intervening edits, and rerun affected gates. A previous done label cannot settle today's acceptance or override a denial.

## Keep evidence recoverable

For potentially large outputs, preserve the complete authorized result in a task-owned file before displaying an excerpt when tools support it. Record size/path and inspect targeted ranges. If output was truncated, recover relevant complete evidence before drawing a whole-result conclusion. Saving output does not authorize exporting sensitive data.

Rewrite the compact current-state note rather than appending obsolete narration. Retain pointers to accessible original logs/history. After compaction, recover missing decisions from those sources, especially the latest correction and authority; do not infer that an omitted item was resolved. No host transcript access is assumed.

Source: [Eric's harness prompt](https://x.com/ericzakariasson/status/2102853511637774551), adapted without its efficiency claims or commit defaults.
