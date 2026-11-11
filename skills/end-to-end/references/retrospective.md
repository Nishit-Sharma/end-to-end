# Evidence-led retrospective

Use only when the user requests reflection or authorizes workflow improvement. Bound the source set: sessions, dates, project, query, and included/excluded artifacts. Inspect relevant original user turns and tool/result pairs rather than treating an assistant summary as proof. Distinguish a confirmed failure, a user report, an untested claim, and a plausible cause. Report coverage and unavailable sources; a sample is not an exhaustive audit.

For each candidate record: event and source pointer, observed impact, mechanism, existing safeguard, proposed prevention, and a regression scenario. Read existing checks and CI before inventing another check. Determine whether the check was absent, not run, or running against the wrong artifact.

Prefer a better structure/API/type constraint, then deterministic validation or behavioral test, then concise guidance where judgment is unavoidable. Route navigation failures to precise pointers, context failures to bounded artifacts/handoffs, and recurring judgment mistakes to review criteria. Avoid general rules based on a single incidental example.

For skill changes, make the smallest change supported by evidence, test it against a realistic new scenario, and check nearby behavior/permissions. A file containing the right words is not a behavioral test. Remove obsolete rules when replacement checks cover them. Keep private transcripts and account details out of a distributable package; publish only sanitized general lessons if authorized.

Exit with ranked findings, concrete changes within granted scope, their checks, and unresolved limits. Do not recursively launch another retrofit of this retrofit or silently create global instructions, hooks, schedules, or tracker issues.
