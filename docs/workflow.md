# Coding workflow

This describes what the installed instructions support. It does not claim that every available skill is part of a daily routine.

## Conventions supported by local evidence

Nishit's global Codex guidance routes frontend work through Frontend AIO and the project's own guidance. A full redesign permits changes to the composition, information hierarchy, and components while preserving required behavior and explicit brand requirements. Repeated rejection of the overall design calls for another composition assessment before more cosmetic edits.

The installed [Frontend AIO](usage/codex-f61fe8850d69.md) instructions make that concrete. Inspect the running interface and affected flow, read applicable skills, translate visual references into specific design choices, render a representative screen early, then review and repair the result. Keep loading, empty, error, responsive, keyboard, and reduced-motion states consistent with the task. Compilation and passing tests establish functional checks; rendered evidence is also required for visual claims.

The same instructions allow several useful skills to contribute. Selection follows the task and platform rather than a fixed skill count. Cursor CLI, Cursor Composer, and UI Skills require an explicit request for the current task. Delegating a task does not itself authorize those tools. Local implementation and verification continue within the user's existing authority; publishing and external actions need the authority appropriate to the task.

The installed [Improve AIO](usage/codex-78d4ee49bb47.md) is a separate, explicit orchestration workflow. It asks for independent assessments, a reconciled improvement portfolio, implementation of compatible authorized work, and verification. Its presence does not mean every coding request should launch it. Follow its invocation contract only when it is requested.

The shared catalog and plugin mirror are established local maintenance conventions. Actual symlinks, the mirror refresh script, and the aggregation manifests show that Codex and Cursor plugin copies are reused through a shared location. This export preserves those source relationships while requiring a choice among conflicting versions at install time.

## Evidence and its limits

The frontend routing above comes from `~/.codex/AGENTS.md`, read locally and summarized here. That global instruction file is not published. The detailed execution conventions come from the exported Frontend AIO and Improve AIO instructions. The shared mirror convention was checked against live paths and `~/.agents/scripts/refresh-plugin-mirror.py`. A local memory summary also supported the convention of checking project state first; raw memory and chats are excluded.

These sources establish local instructions and available methods. They do not prove that a skill was used in a particular past session, that Nishit authored every instruction, or that every marketplace workflow reflects his preferences. The inventory's source records are provenance, not authorship claims.

## A suggested general coding loop

The following sequence combines available methods. It is a recommendation, not a recovered transcript of how every project was done.

1. Check the current branch, working tree, project instructions, affected code, and runtime state. State the intended result and constraints. Preserve unrelated work.
2. Select skills whose instructions fit the task. Use [domain modeling](usage/shared-f2c1b9277d38.md) when the domain needs clarification, or [diagnosing bugs](usage/shared-03f4ad888b20.md) when reproducing a failure. Read required references and tool policies.
3. For larger work, agree on the behavior and implementation seams before editing. The installed [Implement](usage/shared-b4a3e44196aa.md) workflow accepts a spec or tickets and suggests [usage/shared-523d30826d8e.md](usage/shared-523d30826d8e.md) at agreed seams. That is a method available here, not evidence that every small edit uses usage/shared-523d30826d8e.md.
4. Implement in the project's existing tools. Run focused checks after meaningful changes, then the broader checks required by the project. For interface work, follow the Frontend AIO reference-to-render workflow and exercise the affected interaction states.
5. Use a review method suited to the change, such as the installed [code review](usage/shared-c52c686ae6e6.md) skill. Fix supported findings and verify the final source again after relevant repairs.
6. Report what changed, what was tested, rendered evidence when relevant, and any remaining limits. Commit, open a pull request, deploy, or send messages only within the current task's authorization and project rules.

Use the [catalog](catalog.md) to find the other available methods. Study guides, documents, pets, research, security, deployment, and animation skills have their own invocation rules and dependencies. Their availability is not a requirement to use them for unrelated work.
