# Minimum Burn Families

The live skill catalog is authoritative. Queue every matching unique skill, not merely one per row.

| Family | Known candidate skills |
|---|---|
| Correctness and bugs | `diagnosing-bugs`, `investigate`, `gstack-openclaw-investigate`, `code-review`, `review`, `qa`, `qa-only`, `thermo-nuclear-review`, `github:gh-fix-ci` when relevant |
| Tests and verification | `tdd`, `benchmark`, `health`, `devex-review`, `qa`, `qa-only`, CI/reliability/testing audit skills |
| Code quality | `thermo-nuclear-code-quality-review`, `review`, `code-review`, `improve`, `health`, `plan-eng-review` |
| Architecture | `codebase-design`, `domain-modeling`, `effect`, `plan-eng-review`, `improve`, `thermo-nuclear-code-quality-review` |
| Security and privacy | `cso`, `thermo-nuclear-review`, security-oriented `code-review`, stack-specific security reviewers |
| Performance and reliability | `benchmark`, `canary`, `health`, stack-specific performance, cache, runtime, and observability reviewers |
| Product, UX, and accessibility | `office-hours`, `plan-ceo-review`, `gstack-openclaw-ceo-review`, `design-consultation`, `design-review`, `plan-design-review`, `frontend-aio`, `better-accessibility`, `better-layout`, `better-typography`, `better-colors`, `better-writing`, `better-ui`, `make-interfaces-feel-better`, `find-animation-opportunities`, `improve-animations`, `review-animations` |
| Features and change shaping | `office-hours`, `gstack-openclaw-office-hours`, `design-consultation`, `design-shotgun`, `design-html`, `spec`, `prototype`, `domain-modeling`, `research` |
| Documentation and DX | `devex-review`, `plan-devex-review`, `health`, `document-generate`, `document-release`, `writing-for-agents` when agent documentation is in scope |
| Stack-specific | Every installed review, audit, testing, debugging, performance, or best-practice skill for the detected stack |

## Ledger rules

- Keep the main thread as an invocation shell; one non-recursive Burn coordinator owns mapping, metadata classification, dispatch, and synthesis.
- Queue every matching canonical skill name once.
- Exclude user-invoked-only skills unless the user explicitly named them alongside Burn; invocation availability is catalog metadata, not a child-skill body read.
- Queue overlapping reviewers independently.
- Queue generic and stack-specific reviewers together.
- Let the Burn coordinator classify from catalog metadata only; queue ambiguous entries.
- Queue feature discovery, ideation, design exploration, specification, and change-shaping skills; temporary artifacts belong in the Burn report directory.
- Let each assigned subagent read its full skill and linked references, then mark itself completed, completed-with-limitations, not-applicable, or blocked with evidence.
- Treat a completed assessment with an unavailable fix/publish phase as completed-with-limitations, not blocked.
- Allow reversible local runtimes, caches, screenshots, scans, mockups, and specs while keeping tracked source and external systems unchanged.
- Preserve current user-visible behavior explicitly in every proposed change; record non-goals and regression checks.
- Give every queued skill its own fresh reviewer run; never batch multiple skills into one subagent prompt.
- Treat missing, launched, and catch-up entries as unfinished; await or retry them before synthesis.
- Reconcile immutable selection totals, terminal results, compact returns, and report files by stable ledger ID before declaring completion.
- Never let the coordinator read or author reviewer reports; `blocked` requires zero findings and an exact blocker from the assigned reviewer.
- Reconcile every source candidate ID as included, merged, or rejected before final output.
- Match disposition IDs to reviewer-returned candidate counts per ledger ID; any missing, duplicate, or mismatched candidate blocks delivery.
- Persist the mapper brief, every reviewer report, consolidated report, and ledger outside `/tmp`.
- Keep child skill bodies and raw reviewer reports out of the root context.
- Finish with zero unaccounted catalog entries and zero queued/running ledger entries.
