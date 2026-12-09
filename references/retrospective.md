# Evidence-led retrospective

Use only when the user requests reflection or authorizes workflow improvement. Bound the source set: sessions, dates, project, query, and included/excluded artifacts. Inspect relevant original user turns and tool/result pairs rather than treating an assistant summary as proof. Distinguish a confirmed failure, a user report, an untested claim, and a plausible cause. Report coverage and unavailable sources; a sample is not an exhaustive audit.

For each candidate record: event and source pointer, observed impact, mechanism, existing safeguard, proposed prevention, and a regression scenario. Read existing checks and CI before inventing another check. Determine whether the check was absent, not run, or running against the wrong artifact.

Prefer a better structure/API/type constraint, then deterministic validation, fast local hook, or behavioral test (prose rules are polite suggestions; deterministic checks enforce), then concise guidance where judgment is unavoidable. Route navigation failures to precise pointers, context failures to bounded artifacts/handoffs, and recurring judgment mistakes to review criteria. After repeated visual or taste corrections, distill concrete anti-patterns and chosen preferences into compact project-local rules only when authorized: inspect **all five correction signals** (explicit pushback, silent user edits in files you wrote, repeated nudges recording the final landing value rather than intermediate steps, reverts/rejections, and confirmed non-obvious choices), filter out one-offs, generalize to the **component class level** (not one instance, not over-broad universal bans), **never invent a why** (mark inferred rationales explicitly for confirmation), prefer a lint rule/token restriction over prose when matchable in code, and **propose-then-stop** for user approval before writing to `DESIGN.md` (ensuring `AGENTS.md`/`CLAUDE.md` actually points to `DESIGN.md`), a project skill, or lint config. Periodically audit stale worktrees, orphan processes, and obsolete instruction bloat. Avoid general rules based on a single incidental example.

When trimming or tuning agent instructions, list each file with its size and sort every claim: restates code or types (delete), mechanically enforceable (move to a type, lint, or test, then delete the prose), or judgment code cannot hold (keep, short). To test what remains, compare full, reduced, and minimal instruction sets on one or two real tasks with a rubric and a prune rule fixed before running, at least three isolated runs per set, a check of which files were actually opened, and blinded grading. Report an unrun comparison as unrun.

For skill or instruction changes, apply two discipline gates:

- **Durable-learning counterfactual:** Write a persistent learning or rule only if removing it would cause a future engineer reading the final code, tests, types, and existing docs to repeat the mistake or redo substantial investigation. Effort or diff size alone does not earn a new doc. When a project maintains a durable docs or Markdown wiki, update the canonical interlinked page once so knowledge compounds across sessions rather than re-synthesizing from raw transcripts every time.
- **Incidents as recurring evals:** Convert every confirmed incident or revert into an expert-checked regression or eval case. Promote a missed review finding to a standing review rule only when it recurred in at least two changes and can be recognized from a diff, and give each rule that diff trigger so a reviewer checks only the rules whose trigger matches; when changing review prompts, tools, or workflows, keep the change only if it improves performance on the eval suite without regressing neighboring legitimate work.
- **Measurement-first retuning:** Make the smallest change supported by observed failure evidence, test it against a realistic new scenario plus a nearby legitimate request it must not obstruct, and remove obsolete rules once deterministic checks cover them. Never rewrite an entire instruction corpus by intuition when tuning for a new model — measure baseline failures first. Keep private transcripts and account details out of any distributable package.

**Config-change gate:** after any change to agent settings, skill catalogs, plugin sync or symlinks, load-check every skill the user keeps on each affected agent (it resolves, its folder is not empty, it is listed) in the same turn. A trim that breaks loading can go unnoticed for many hours because nothing errors.

**Locked-pieces regression:** when a rule change affects work the user already approved (designs, copy, kept components), re-check those approved items against the new rule and report which would change, rather than silently regenerating them.

Exit with ranked findings, concrete changes within granted scope, their checks, and unresolved limits. Do not recursively launch another retrofit of this retrofit or silently create global instructions, hooks, schedules, or tracker issues.

## Trace failure to the missing mechanism

Build the causal chain from the actual record: what the user wanted, what information was available at the decision, what the agent chose, what happened, and which safeguard could have intercepted it. A disappointing outcome is not enough to infer that the agent ignored a rule. Check whether the rule was discoverable, specific enough, actually followed, and capable of preventing this failure.

Useful diagnoses and fixes differ:

- The right file existed but was never reached: sharpen the trigger and pointer, then test discovery on a fresh request.
- A known check existed but was omitted or ran against stale output: repair the execution path or identity gate before adding a duplicate test.
- The check ran and missed a real failure: add a discriminating case or improve the observable contract, then demonstrate failure before repair and success after.
- Review repeatedly disagreed about taste: encode concrete decision criteria and contrastive examples, retaining space for the brief's exceptions.
- Agents raced on shared state: change ownership or isolation; a warning to “coordinate carefully” is weaker than removing the collision.

For each proposed instruction, ask what observable behavior it changes and which nearby legitimate request it might obstruct. Test both the failure scenario and that neighboring case. A rule that fixes a redesign but burdens a typo edit is not yet well scoped. Prefer replacing the weak instruction to stacking a second contradictory one. Keep a clear limit: this is evidence from the inspected runs, not a model-wide reliability estimate.
