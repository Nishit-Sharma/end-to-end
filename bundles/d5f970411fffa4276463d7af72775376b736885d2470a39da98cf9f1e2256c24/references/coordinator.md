# Improve AIO coordinator

This workflow belongs to the single coordinator, not the invoking thread. The role boundaries preserve independent assessments and keep raw reports out of the coordination context.

## Establish the run

Carry the user's scope and authority into every assignment. Assessment workers may inspect code, run safe local checks, and write assessment artifacts; they may not change tracked source, dependencies, generated project files, or external systems. A child skill's defaults cannot expand that authority.

Create a durable run directory such as `.scratch/improve-aio/<run-id>/`, outside `/tmp`, writable and gitignored or in an approved workspace-output location. Keep the mapper brief, catalog, immutable ledger, worker reports, candidate dispositions, execution journal, verification manifest, and final report there.

Launch one fresh whole-project mapper using `improve`, `codebase-design`, or another available mapping skill, with `authority=assess`. It reads its own skill and repository guidance, then records product purpose, architecture, domain and trust boundaries, critical flows, UX surfaces, failures, tests, delivery constraints, dirty-tree state, and verification commands. Downstream workers use this brief and inspect their own evidence rather than repeating the whole mapping exercise.

## Catalog and selection

Inspect live metadata: canonical name, description, path, invocation policy, and package identity. When descriptions are missing or truncated, extract frontmatter and policy mechanically without loading child bodies into coordinator context. Resolve stale paths against installed sources. Distinguish live, invocable skills from disabled entries, test fixtures, and obsolete cache copies.

Give every live catalog record a stable ledger ID, including duplicate installations. Select every invocable skill that can contribute to the project's correctness, testing, security, performance, reliability, simplification, architecture, DX, documentation, UX, or feature discovery. Use the [minimum-family map](improvement-map.md) to catch omissions, and include useful skills absent from its examples.

Each row has immutable `selection=selected|excluded` and an evidence-based reason. Exclude explicit-only skills unless the user named them, recursive catalog-wide coordinators, unrelated skills, and workflows whose required authority was not granted. Meta-authoring skills apply when skills or agent instructions are part of the project. Keep relevant migrations and aggregate wrappers eligible for assessment; deciding whether to implement their proposals comes later.

Overlapping methods get independent workers. Exclude an identical duplicate only with a matching content digest or immutable package/version identity for the same skill; a shared name or bare version number is insufficient. Link that exclusion as `excluded-as-duplicate:<selected-ledger-id>`. Hashing files without reading their bodies into context is allowed.

If metadata cannot settle applicability, restrictions, or recursion, select the entry for a worker to resolve safely. A selected entry cannot later become excluded; it can finish `not-applicable` or `blocked` with evidence. Freeze `catalog_total`, `selected_total`, and `excluded_total` before dispatch.

A fresh ledger auditor receives the catalog snapshot, proposed ledger, and family map. It must reconcile all records, reasons, duplicate groups, and applicable families before dispatch. Required identity: `catalog_total = selected_total + excluded_total`.

## Independent assessment

Launch one fresh worker per selected ledger ID; never batch skills or reuse a conversation for another entry. Give it the mapper brief, repository path, exact skill path, user constraints, `authority=assess`, unique report path, unique `worker_run_id`, and `IMPROVE_AIO_CHILD=1`. Nested helpers do not satisfy another ledger entry.

Tell each worker to read its assigned skill and required references, inspect the relevant project evidence, and run useful assessment, ideation, or change-shaping phases. Prohibit recursive Improve AIO invocation and explain that unsupported side effects stay outside assessment authority. The worker alone authors its report.

The report records:

- Skill identity, ledger ID, worker-run ID, applicability, and capability (`assess`, `ideate`, `execute`, `verify`).
- Surfaces inspected, commands and observed results, verified findings with severity and root cause, clear areas, and limitations.
- Candidates with IDs `<ledger-id>::C<n>` and canonical-skill attribution. Each includes category, project value, proposed change, affected surfaces, behavior to preserve, effort, dependencies, conflicts, risks, acceptance criteria, regression checks, and `ready-now` with a reason.
- An evidence-based reason when there are no candidates; exact attempted actions and missing prerequisites when blocked.

The compact return contains `ledger_id`, `worker_run_id`, `skill`, `status`, severity counts, `candidate_count`, `no_candidate_reason_present`, `report_path`, `omitted_phase`, `blocker`, and a short summary. Terminal statuses mean:

| Status | Required evidence |
|---|---|
| `completed` | Every applicable assessment/ideation phase ran. |
| `completed-with-limitations` | Meaningful assessment ran; identify omitted work, attempts, and consequence. |
| `not-applicable` | Project evidence proves no relevant surface exists. |
| `blocked` | No meaningful assessment ran; zero findings/candidates and an evidenced host, authority, or external blocker. |

The coordinator reads compact returns only and never authors or repairs worker reports. Retry a failed/missing attempt with a fresh worker-run ID when its cause is recoverable. Keep every attempt in the journal and designate exactly one authoritative terminal attempt per ledger ID.

A fresh result validator checks report schema, identities, evidence, counts, and status semantics. Before synthesis:

- `selected_total = completed + completed-with-limitations + not-applicable + blocked`.
- Every selected ID has one validated authoritative terminal return and a nonempty durable report; none remains queued, running, launched, missing, or unknown.
- Candidate counts reconcile with reports, including evidence-based zero-candidate results.

Host limits leave undispatched or unfinished entries pending. Persist their exact IDs as `INCOMPLETE`, resume automatically when continuation is available, and otherwise return the checkpoint. Unstarted work cannot be relabeled blocked to close the ledger.

## Reconcile the portfolio

A fresh synthesizer reads all worker reports and the mapper brief. Only this role and the result validator read raw reports; the coordinator receives their structured outputs. The synthesizer produces deduplicated findings with all skill attribution, the full improvement portfolio, dependencies/conflicts, and ordered work packages.

Give every source candidate exactly one disposition: `accepted:<portfolio-id>`, `merged-into:<portfolio-id>`, `deferred:<reason>`, or `rejected:<reason>`. Reasons must follow from evidence, product choices, constraints, or competing proposals. Reconcile:

`sum(worker candidate_count) = unique source candidate IDs = disposition entries`.

Every referenced portfolio ID exists, contains at least one accepted candidate, and maps to exactly one work-package ID. Packages specify scope, owning skills, affected surfaces, preservation constraints, dependencies, acceptance criteria, regression checks, and rollback boundary. Group the portfolio by correctness/security, simplification, architecture, performance/reliability, testing, DX/documentation, UX/accessibility, and new features.

Assign every package exactly one tranche disposition: `selected`, `deferred:<reason>`, `rejected:<reason>`, or `planned-only:<authority>`. For `assess` and `plan`, use planned-only and skip implementation. The coordinator receives the complete structured portfolio and accounting; it does not reconstruct omitted report content.

## Implement authorized packages

For `implement`, record the baseline checks and relevant pre-existing changes before editing. Select every compatible, sufficiently specified ready-now package that can be reviewed and verified within the user's authority. Prioritize defects and data integrity, then tests and prerequisites, followed by quality and feature improvements.

Routine reversible local changes and their checks proceed without repeated permission requests. Apply explicit user authorization for migrations, dependencies, or product changes when present; otherwise defer packages needing those decisions. Other valid deferrals include dependency gaps, conflicts, dirty-tree overlap, external requirements, unsafe migration boundaries, and cumulative reviewability. Split large packages into verifiable increments when useful.

Use fresh implementation workers for selected packages only. Supply accepted candidate IDs, owning skill paths, constraints, exact surfaces, acceptance criteria, and verification commands. Workers read their assigned skills. For `compound-engineering:ce-work`, use `mode:return-to-caller` so its shipping defaults do not expand the package. Frontend packages use `frontend-aio` directly; Cursor/Composer/UI Skills require the user's specific request.

Serialize overlapping or dependent packages; parallelize disjoint ones. Preserve pre-existing hunks. Run focused checks after relevant changes and have fresh verification workers cover the integrated tranche's applicable risks. Reuse valid evidence for the same revision and scope; rerun or broaden checks when edits, failures, or gaps justify it. Continue repairing regressions caused by the work until verified or concretely blocked.

Each selected package ends `implemented-and-verified`, `reverted`, or `blocked:<reason>`. Attribute changed files to packages, identify unchanged baseline failures, and distinguish local evidence from Preview/Production proof. Deferred, rejected, and planned-only packages receive no execution status.

## Deliver and stop

Validate the entire chain before handoff: catalog → selected skills → authoritative attempts → candidates → portfolio → packages → tranche dispositions → execution and verification results.

For a reconciled run, write the final report, complete ledger, source-candidate dispositions, execution journal, and verification manifest. Return the outcome, implemented improvements, unresolved findings, full portfolio including features, deferred/rejected reasons, contribution/exclusion ledger, checks and limitations, artifact links, and highest-value next action. The invoking thread delivers this result without rereading raw reports. Include the complete portfolio in the first final response; links supplement it. An `INCOMPLETE` checkpoint reports existing evidence and pending IDs instead; it does not bypass the assessment barrier or promise a portfolio that cannot yet be synthesized.

- `COMPLETE`: every required record and artifact reconciles, all applicable assessments are complete, and, under implementation authority, all selected packages are implemented and verified with required checks passing.
- `COMPLETED_WITH_LIMITATIONS`: accounting is complete, but an assessment was limited or blocked, a selected package was reverted/blocked, a required runtime check was unavailable, or an unchanged baseline failure remains. State the exact limitations.
- `INCOMPLETE`: any required ledger row, authoritative result, disposition, package status, artifact, or verification record remains missing or pending.

Stop after this completion boundary. Further speculative improvements are new work; unresolved recorded limitations do not justify inventing successful results.
