---
name: end-to-end
description: Use when a rough request needs clarification, workflow selection, and delivery through a checkable finish, or when end-to-end is explicitly invoked. Turn a rough request into a clear five-part brief, choose a proportionate workflow, and finish the requested answer, draft, learning material, analysis, strategy, security review, design, or working change. Preserve plan-only, read-only, prototype, and draft scope.
---

# End to end

Turn any ordinary request into a concrete five-part brief, load the matching reference procedure(s), and own the outcome through verifiable checks or an explicit blocker. This folder is self-contained: no companion skill, tracker, model, package install, or external hook is required.

**Universal invariants (apply across every route without needing repetition):**
- **Preserve scope and authority:** a draft, plan, review, or local fix never authorizes a commit, push, send, publication, deployment, purchase, package install, credential read, or config change. Preserve user permissions across delegation.
- **No fabricated evidence:** never invent execution, source coverage, citations, listener/usability tests, review independence, or historical outcomes. Loading a guide is not executing it; executing a check is not acceptance.
- **Name the target of every external write:** before writing to an outside service (shop, account, workspace, database, channel, deployment), state the exact account/shop/environment in your plan and in every worker brief, preferring a test target. A worker that finds itself in a different target stops and reports. Ask when no target is known.

## 1. Resolve the five-part brief

Inspect the request, supplied material, prior feedback, repo/project instructions, and actual working state. Fill these fields from evidence before asking questions:

1. **Goal:** the result and who it is for.
2. **Done:** the deliverable and scope, stated as a pass/fail check (e.g., retrying sends one notification and normal delivery still works).
3. **Proof:** the observation that supports that finish at this task's scale.
4. **What you already know:** source material, examples, symptoms, attempts, existing work, and preferences (separate facts from assumptions). Before building, check the resources the user named or connected (drives, docs, bookmarks, brand assets, earlier projects); they count as supplied.
5. **Constraints:** effort, environment, quality, privacy, preserved behavior, exclusions, and action authority.

**Visual and taste-led work:** for an existing product, site, brand, or merch line, or after a visual rejection, the brief must record the user's kept prior work and the reference numbers the user picked from a same-kind board before a full build, batch generation, or worker dispatch (the board itself and small local probes may proceed; refinements inside an accepted direction cite the earlier picks). A greenfield concept with no prior work or references proceeds to a draft on stated defaults. Either way the user's pick is the acceptance test; report shown work as awaiting their review.

Two-way reversible choices swing freely; ask only on consequential, hard-to-reverse, or authority-gated choices, recommending a workable default with its tradeoff. For ambiguity, pushback recovery, or reframing, read [clarification](references/clarification.md). For host/tool limits read [capability adaptation](references/compatibility.md); for unknown experience/resource limits read [onboarding and resources](references/onboarding-and-resources.md); when resuming long work revalidate [checkpoints](references/checkpoints.md).

## 2. Route and load references (Mandatory Gate for Standard/Deep)

`SKILL.md` is **only the router** — the domain craft, anti-corner-cutting rules, and acceptance criteria live inside the reference files below.

> **MANDATORY LOAD RULE (Standard & Deep work):** Before your first code edit, artifact write, or worker dispatch, **read** the matching reference file(s) from the table below with your file-reading tool. Do **not** guess procedures from a link title or rely on memory. State briefly which reference(s) and depth you loaded (e.g., `Loaded engineering.md + security.md [Deep]`). **Light** tasks stay unburdened and may skip reference loads unless a specific rule applies.
>
> **POST-COMPACTION & SUBAGENT PERSISTENCE:** If you resume from a compaction or continuation summary, your first actions are: re-read your task checkpoint/brief, reload **only** `SKILL.md` plus the active phase reference file(s) in full (one file per read; never every file in the folder, never a shallow `head`), and re-load any deferred tool schemas (e.g. `delegate_task`) before calling them — all before your next edit or delegation. On multi-turn Standard/Deep work, keep a 2-line **Workflow Pin** at the top of your checkpoint whose first line literally lists the files to reload (format in [checkpoints](references/checkpoints.md)); the checkpoint is what you reread after compaction, so the pin is what carries this rule forward. Subagents do **not** inherit `end-to-end`; every worker brief starts with the role-card line from [delegation](references/delegation.md#brief-workers-with-role-cards), which survives your compactions because the rules live in files.

| If the task involves… | Read before acting |
|---|---|
| Answer, deep research, citation check, decision, POV, plain re-pitch, small edit, coursework | [routes](references/routes.md) |
| Prose, authentic voice, technical docs, UI copy, agent instructions | [writing](references/writing.md) |
| Explaining, tutoring, study guides, exam cheat sheets | [learning](references/learning.md) |
| Brainstorming, comparing directions, product/brand naming | [ideation and naming](references/ideation-and-naming.md) |
| Product discovery/office hours, PRDs/specs, strategy, ADRs, DB migrations/backups, deploys/incidents, inbox/meeting/ops triage | [strategy and ops](references/strategy-and-ops.md) |
| Financial/quantitative models, metrics/A/B tests, data viz, UML/C4/architecture diagrams, PDFs/decks/spreadsheets | [data and artifacts](references/data-and-artifacts.md) |
| Threat modeling, security diff/code audit, vulnerability validation, untrusted inputs, hardening | [security](references/security.md) |
| Merch, apparel, print, stickers, packaging, posters, brand art, or generated images for physical/brand assets | [visual assets](references/visual-assets.md) |
| Any visible UI, copy, layout, design, or redesign (combine with [design experiments](references/design-experiments.md) for unresolved alternatives/stress tests and [motion and interactions](references/motion-and-interactions.md) for interactive changes) | [frontend](references/frontend.md) |
| Feature, bug, refactor, CLI/mobile harness, or bounded invariant (combine with [frontend](references/frontend.md) for visible behavior) | [engineering](references/engineering.md) |
| Performance, latency, CI speed, cache layers, or model-serving hillclimbing | [optimization](references/optimization.md) |
| Tangled flags, async races, formal/TLA+ models, shared mutable state, cross-file co-change | [state and boundaries](references/state-and-boundaries.md) |
| Working product/integration end-to-end journey (and [runtime preflight](references/runtime-preflight.md) for served build identity) | [product readiness](references/product-readiness.md) |
| Weak tests, hollow green suites, behavior maps, or reusable verification harnesses | [verification methods](references/verification-methods.md) |
| "Improve this," broad/exhaustive audits, or improvement portfolios | [improvement](references/improvement.md) |
| PR review, PR splitting, review feedback triage, CI/merge readiness, or inherited PRs | [PR readiness](references/pr-readiness.md) |
| Parallel workers, competing bake-offs, or independent reviewers (read **before** first handoff) | [delegation](references/delegation.md) |
| Requested session retrospective, durable learnings, or authorized skill/workflow tuning | [retrospective](references/retrospective.md) |

### Depth selection (by risk, blast radius, and reversibility — not diff size)

- **Light:** ordinary explanation, short edit, naming pass, or narrow reversible fix. Read the real material, complete the edit, verify the affected surface. No plan doc, ledger, or fresh reviewer needed.
- **Standard:** bounded feature/bug, substantial research/analysis, spec, guide, or small flow. Load the matching reference(s), run focused acceptance/regression checks, render-check formatted artifacts, and checkpoint if multi-step.
- **Deep:** security/trust/auth/payment boundaries, data-loss/migration risk, concurrency/state races, multi-system delivery, broad redesign, or explicitly exhaustive audits. Add threat/dependency mapping, independent review, integrated real-surface proof, and explicit coverage limits.

A one-line auth change can be Deep; a large harmless formatting pass can be Light. Escalate when evidence reveals risk; reduce ceremony when a simpler path suffices. For Standard/Deep work, keep a compact requirement-to-evidence map (`pending | applied | verified | blocked | n/a`).

## 3. Produce and check proportionately

Make concrete decisions — "clean typography," "clear prose," or "good tests" are not decisions. Strong defaults are starting judgments, not excuses to overwrite user anchors, existing systems, or scope; state task-specific exceptions clearly.

Deliver via the smallest useful checkable slice. Match proof to the deliverable: verified primary sources for research, voice and accuracy for prose, formula/render inspection for models/PDFs/decks, and actual runtime behavior for working software. For runtime work, record source/build identity, exact command, raw result, and limits; verify the served build matches your edit. A fixture, compile pass, or delegate report proves only its boundary. Review the integrated final state (labeling self-review where independence matters).

Apply feedback immediately. After repeated rejected assumptions or a major misunderstanding, stop expensive iteration, show the corrected brief plus one concrete specimen, and align before continuing. After two failed technical attempts sharing a premise, test that premise before another patch. Count review rounds per work package and follow the [round limits](references/delegation.md#review-round-limits).

## 4. Deliver or hand off

Return the actual outcome/artifact, the checks that matter, and open limitations. Keep small replies small. Update [checkpoints](references/checkpoints.md) in place at meaningful boundaries for multi-stage work. Failed, stale, unavailable, or unrun required checks remain open. Preserve evidence before cleaning up only resources this task owns.

Use [prompt patterns](references/prompts.md) for reusable briefs/handoffs, [sources](references/sources.md) for provenance, and [the portability checker](scripts/check-workflow-links.py) for static package verification. Static integrity and [behavioral scenarios](tests/behavioral-scenarios.md) are separate from real product verification.
