---
name: end-to-end
description: Turn a rough request into a clear five-part brief, choose a proportionate workflow, and finish the requested answer, draft, learning material, design, or working change. Preserve plan-only, read-only, prototype, and draft scope.
---

# End to end

Turn the user's ordinary request into a good working prompt, then do the work. The optimized brief is usually internal, not the deliverable. If the user asks only for a prompt, plan, answer, or draft, that is the finish. Own the outcome until the relevant checks pass or a specific blocker remains. This folder is self-contained; no companion skill, tracker, model, or orchestration package is required.

## 1. Resolve the five-part brief

Inspect the request, supplied material, relevant prior feedback, applicable instructions, and actual working state. Fill these fields from evidence before asking questions:

1. **Goal:** the result and who it is for.
2. **Done:** the complete deliverable, scope, and finish condition.
3. **Proof:** what observation would support that finish, at this task's scale.
4. **What you already know:** source material, examples, symptoms, attempts, existing work, and relevant preferences. Separate facts from assumptions.
5. **Constraints:** time/effort, budget, environment, quality, privacy, preserved behavior, exclusions, and action authority.

Infer routine reversible choices. Ask only about consequential missing choices or authority; do not hand back five empty questions. For substantial or ambiguous work, show a short resolved brief when it helps alignment. The user can be unsure: recommend a workable default and explain the consequential tradeoff. For question selection and repeated-pushback recovery use [clarification](references/clarification.md).

Start the requested work before onboarding. For unknown experience, resource limits, or first use, read [onboarding and resources](references/onboarding-and-resources.md). For host/tool limitations use [capability adaptation](references/compatibility.md). Revalidate the [checkpoint](references/checkpoints.md) when resuming long work.

## 2. Route by intended result, then actual risk

Load only the relevant branch, not a catalog of all possible skills:

- Answer, research, decision, plan, or small targeted edit: [general routes](references/routes.md).
- Draft, edit, authentic voice, technical documentation, or agent instructions: [writing](references/writing.md).
- Explain, tutor, build a full study guide, or make an exam reference: [learning](references/learning.md).
- Explore ideas, compare directions, or name something: [ideation and naming](references/ideation-and-naming.md).
- Design, redesign, or any visible UI/copy change: [frontend](references/frontend.md), at the affected surface's scale. For interactive changes also read [motion and micro-interactions](references/motion-and-interactions.md).
- Feature, bug, refactor, performance, or bounded invariant: [engineering](references/engineering.md). Combine with frontend for visible behavior.
- A working product/integration: [product readiness](references/product-readiness.md), with the earliest feasible real input-to-outcome journey.
- “Improve this,” an audit, or a project improvement portfolio: [improvement](references/improvement.md), separating coverage depth from write authority.
- PR review, readiness, inherited work, or an old PR: [PR readiness](references/pr-readiness.md).
- Parallel work or an independent reviewer: [delegation](references/delegation.md) before the first handoff. Requested reflection or authorized workflow improvement: [retrospective](references/retrospective.md). Ordinary recovery from a mismatch stays with clarification.

Choose depth from ambiguity, blast radius, stakes, reversibility, dependencies, and resources, not word count or diff size:

- **Light (low effort):** ordinary explanation, short edit, naming iteration, or narrow reversible fix. Read the real material, do the task, and check accuracy/fidelity or the affected diff. No required plan file, ledger, fresh reviewer, browser sweep, or new test framework.
- **Standard:** bounded feature/bug, substantial research/document, course guide, or small flow. Compact brief, focused acceptance checks, and a resumable checkpoint when useful. Preserve bug reproduction/regression evidence and render-check formatted artifacts.
- **Deep:** security/trust/payment boundaries, data-loss/migration risk, consequential state/concurrency, multi-system delivery, broad redesign, or explicitly exhaustive assessment. Add risk/dependency mapping, useful independent review, integration proof, and precise coverage limits. Formal/mutation checks apply only to suitable important properties or weak test sensitivity.

A one-line authorization change can be deep; a long harmless formatting pass can be light. Increase depth when evidence reveals risk, reduce ceremony when a simpler route suffices. Resource limits change strategy, not required safety or permission. For standard/deep work, keep a compact requirement-to-evidence map when it prevents omissions: pending, applied with result, blocked, or not applicable with reason.

## 3. Produce and check proportionately

Complete the requested output, using the smallest useful checkable slice for substantial work. Proof fits the deliverable: source-supported accuracy for an answer, meaning and voice for prose, checked reasoning and coverage for a guide, dated public screening for names, rendered inspection for a document, and actual runtime behavior for a working feature. No route turns a claim of execution into evidence that execution happened.

For runtime work, record source/build identity, check, result, raw evidence, and limits; verify the app serves the changed artifact. A fixture, compilation, or delegate report proves only its boundary. Review the requested result and applicable standards, fix material in-scope issues, then recheck the integrated final state. Independent review is useful when it adds coverage; label self-review where independence matters. Agreement never replaces empirical proof.

Apply feedback immediately. After repeated rejected assumptions or a major misunderstanding, stop the affected expensive iteration, show the corrected brief and a small concrete example, and obtain alignment before extending it. Change the criterion or method that caused the mismatch. After two failed technical attempts sharing a premise, test that premise before another patch. Continue independent authorized work.

## 4. Deliver or hand off

Return the actual outcome/artifact, the checks that matter, and open limitations. Keep a small task's final reply small. For multi-stage work update the [checkpoint](references/checkpoints.md) at meaningful boundaries. Failed, stale, unavailable, or unrun required checks remain open. A launch blocker names its owner and next permitted step. Preserve evidence before cleaning up only resources this task owns.

A local draft does not authorize a commit, send, publication, deployment, purchase, installation, or account/configuration change. Preserve the user's current permissions across routing and delegation. Never invent execution, source coverage, listener tests, learner mastery, review, usage, or historical outcomes.

Use [prompt patterns](references/prompts.md) for reusable briefs/handoffs, [sources](references/sources.md) for provenance, and [the portability checker](scripts/check-workflow-links.py) for static package checks. Static integrity and [behavioral scenarios](tests/behavioral-scenarios.md) are separate from real product verification.
