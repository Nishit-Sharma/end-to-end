# PR readiness and inherited work

Read only for a PR task. This is an original provider-neutral synthesis of selected tstack and existing review methods, not a bundled watcher or permission to run upstream commands.

## Authority first

Distinguish read-only watch/review, local fix/update, commit, push, PR publication/comment, and merge. A request for one does not automatically grant the others. Preserve user/project confirmation rules, existing authorship, and private material boundaries. Use draft PRs where the host requires them. Readiness is a finding, not merge authority.

## Current-state proof

Identify the actual repository, PR, head and base revisions, current diff, draft state, merge/conflict state, required checks, required human approvals, unresolved review threads, and branch protection. Paginate relevant API results; a last-100 sample is not complete. Distinguish missing, queued, running, skipped, failed, and passed checks. A successful watcher exit code is not sufficient proof of all conditions.

Tie evidence to the current head/base and verify it after meaningful edits, rebases, or updates. Invalidate affected prior proof; recheck the integrated result rather than announcing old green CI. Preserve a baseline when diagnosing a pre-existing failure. Report ready, waiting, blocked, or merged only from current observations. Monitoring requires an actually supported schedule and authorization; do not launch endless polling as a review side effect.

## Review and follow-through

Use stable finding IDs and concrete evidence so fixes map back to concerns. Bound review rounds by the user's effort budget; subsequent review can focus on fixes plus their regression surface. Budget exhaustion is not approval. Rare security/data-loss bugs can be serious even if infrequent. Independent opinions complement tests and actual behavior rather than vote them correct.

Before modernizing an old PR, recover intent and compare it with current architecture, competing/merged work, and present user value. Recommend update, substantial rework, or closure with reasons; do not blindly rebase obsolete work. When takeover is authorized, preserve attribution and check inherited claims. Compare old/new diffs after rework so intended behavior does not disappear unnoticed. A force-with-lease must be within explicit push authority and tied to the observed remote state; no push is implied by this guide.

Use the host's available PR tools and live policies. Do not import provider/model pins, bot-specific approval rules, automatic merging, test-rule overrides, or broad “full send” authority from source workflows.
