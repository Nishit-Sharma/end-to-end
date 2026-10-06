# How I work on projects with AI

I use AI to work through a project, from figuring out what is missing to trying the finished result myself. The skills give me ways to ask better questions, review a codebase, design an interface, and carry work between sessions. Having a large collection matters because different projects need different kinds of help.

This document reconstructs my approach from my direct requests in the locally available Codex session files, through October 2, 2026. It describes repeated habits and the changes I asked for over time. It is written for a person who wants to understand how I work. It is not a system prompt or a claim that I use every installed skill every day. The [evidence notes](workflow-evidence.md) explain the review and its limits.

## Start by finding out where the project actually stands

For an existing project, I often start by asking what is working, what is unfinished, and what needs attention. I want the agent to look at the running app, existing code, project documents, open work, and previous changes before adding another plan.

The backlog can be behind the code. In the CRM sessions, I asked for completed tickets to be checked and marked correctly, and for the remaining work to be identified before implementation continued. A handoff can also be behind the project. It gives the next session a starting point, but the current files and behavior still need checking.

Reviews sometimes need to cover a whole branch, a range of earlier commits, or everything in the working tree. Looking only at the last message's edits misses how the changes fit together. I also want existing work from other sessions preserved.

For a new project, I begin with the person who will use it and the problem they need solved. The esports analysis project was about a team's short turnaround before another match. Blueprint's tools were about the actual work of students and an executive board. Those situations shape the feature set, the research, and what a useful prototype needs to prove.

## Work out the decisions before making a large plan

I repeatedly use [Wayfinder](usage/shared-92fae48561f9.md) to orient a project or a substantial continuation. [Grill with Docs](usage/shared-15f6b9bc3438.md) helps when the idea needs questions, research, or a clearer set of decisions. I use these for product choices as well as technical ones.

I prefer questions together when they belong to the same decision. I often ask for the whole set so I can answer them in one pass, usually with a recommended option and an explanation. Questions about permissions, who receives a notification, which users see a feature, and whether a dependency is worth adding are useful. Repeated approval requests for routine work slow everything down.

I often accept the recommendation, but I also remove proposed work. Payment, messaging, performance work, and operational extras have all been deferred when they were not needed yet. An exhaustive audit is useful for discovering options. It does not make every option part of the next release.

For product ideation, I have also asked for gstack's [Office Hours](usage/shared-1b5a8668463d.md) and [Plan CEO Review](usage/shared-28da24910ee8.md), alongside Improve. In those requests I wanted possible new features, with code quality outside that particular scope.

There are real approval points. I have approved a ticket graph while explicitly stopping before implementation. In other sessions I have authorized the whole remaining backlog and asked the agent to finish before I review. The current request decides how far the work should go.

## Turn larger work into a spec and tickets

The most repeated planning sequence is [To Spec](usage/shared-ea844fd72adf.md), then [To Tickets](usage/shared-ad876f9c770f.md), then [Implement](usage/shared-b4a3e44196aa.md). I also ask for [Implement Spec](usage/shared-866c061356ab.md). Earlier sessions used names such as To PRD and To Issues. Skill names and versions have changed, so the archive keeps their provenance rather than assuming those names are interchangeable forever.

I want the spec to capture the whole agreed scope. If an audit produced several workstreams, writing a ticket for the first finding is not enough. In larger CRM work, I asked for the groups of work and their dependencies to be planned together before authorizing implementation.

Plans often live locally under `.scratch`, alongside findings and handoffs. Local planning is useful while the scope is still moving. I also use issues and pull requests when the project calls for them. There is no requirement to publish every intermediate note.

I want plans to identify the skills that could help, including specialist skills and appropriate agent work. A generic list of steps loses the value of the collection. The plan should explain where the methods fit: investigating a bug, testing a permission boundary, comparing interface choices, reviewing architecture, or checking a finished flow.

Small fixes do not always need this whole sequence. A display correction or a clearly understood bug can go straight to implementation and an appropriate check.

## Use broad reviews to find product opportunities as well as problems

I commissioned [Burn](usage/codex-adec55390e31.md) and [Improve AIO](usage/codex-78d4ee49bb47.md) because I wanted more of the installed specialist skills to contribute to a project review. The July sessions include corrections when the review used only a small subset.

The scope can include correctness, tests, security, performance, code quality, architecture, simplification, and new features. I sometimes explicitly focus the review on product improvements. A codebase can be technically sound and still be missing something its users need.

Burn was shaped around gathering findings and working through them before fixing everything. Findings can then become specs and tickets. Improve AIO has also been used for a broader review and implementation effort, with the allowed mode and scope set for that task.

I want supported findings reconciled with existing work. Duplicate findings, already completed tickets, and unsupported guesses should not create a second backlog. I have also asked for ignored lint and React Doctor findings to be rechecked rather than trusting an earlier claim that they were all false positives.

I have requested [Install Anti-Slop](usage/shared-a4eba237987d.md) and [Biome Anti-Slop](usage/shared-df9b1726e976.md) as part of improving code quality. Overrides need a concrete reason. An earlier decision to ignore a warning is still open to review.

## Delegate when it helps, with enough context to do the job

I ask for parallel agents when independent reviews or research can run at the same time. Examples include several specialist assessments, bookmark research, and a separate agent checking another agent's research before implementation.

The delegated agent needs the relevant skill instructions and project context. Naming a skill in the parent plan is not enough if the child never reads it. Independent tasks can run together; dependent decisions still need an order.

I also use delegation to keep a long session manageable and to get through a larger approved scope. If usage is limited, I ask for the highest impact work first. The agent should account for the whole assignment, including anything deferred.

Models are a task choice. My requests have included Luna, Astra, and specific Cursor models with different reasoning settings. These choices changed over time. A model selected for one research task or prototype is not a permanent requirement for every project.

## Keep the frontend process grounded in what I can see and use

[Frontend AIO](usage/codex-f61fe8850d69.md) is the main frontend workflow I ask for. I combine it with design and interface skills when they fit the problem, including [Emil Design Engineering](usage/shared-aca4ac052225.md), [Apple Design](usage/shared-603066b5b67d.md), [Make Interfaces Feel Better](usage/shared-e0bfa3642c9e.md), [Better Interface](usage/shared-39bd63bd221d.md), and [Interface Review](usage/shared-d7a93e09351c.md).

I want an early rendered result and then real iteration. Screenshots, visual references, and generated images can help choose a direction. A functioning prototype lets me judge the actual layout and interactions. Passing a build does not answer whether the interface looks right.

The audience changes the design. An internal CRM needs clear employee workflows and useful density. A public travel page has different visual expectations. A workshop game can have its own theme. I do not want the same generic interface applied to each project.

When I ask for a full redesign, I mean the composition, information hierarchy, layout, and components can change. Repeatedly adjusting spacing and colors on a rejected layout does not address the request. This became especially explicit in the September recorder work and the October workshop prototypes.

Scope still matters. I have also asked for component-library adoption while preserving the existing layout, or a visual redesign while leaving the backend and content retrieval alone. Approved fonts, logos, brand colors, behavior, and data remain requirements unless I ask to change them.

### References, components, and motion

I use references to point at particular qualities. For an app clone, I have explicitly asked to study the app itself rather than its marketing site. For interfaces, references have included products such as Linear, Notion, Monday, Jira, Asana, and Granola. The useful part is how the screen is organized and behaves.

I ask for [Pick UI Library](usage/shared-b84f1b2ecf36.md) and related research when the component choice matters. Library adoption should have a reason: an interaction, accessibility requirement, styling control, or a maintenance benefit. Rewriting an accepted layout merely because a new library exists is not the goal.

[Motion](usage/codex-020f852342bd.md) and [Improve Animations](usage/shared-8792c86d8f1d.md) help with transitions and interaction feedback. Native work also calls for the platform's own conventions and the available SwiftUI skills. A webview prototype and a finished native app are different deliverables, and I have asked for that distinction to be made clear.

### Details I keep coming back to

Typography, text wrapping, mobile layout, modal placement, tables, sidebars, and keyboard behavior recur in my feedback. I want recognizable icons and appropriate logos. A menu should open near the control that triggered it. Empty, loading, and error states need to work with the surrounding layout.

I often reject redundant labels, unnecessary eyebrow text, vague button names, and copy that repeats what the screen already shows. The wording should explain what the action does. A change to a shared component also needs checking in its other consumers.

Imagery needs enough resolution for the intended display and should match the project's context. I have asked to preserve approved hero video and fonts rather than replacing them during unrelated work. For visual testing, realistic development data matters. A mostly empty screen cannot show whether a busy CRM flow is usable.

I keep testing and sending corrections after the first implementation. Sometimes the issue is stale local state or the wrong running build. The next step is to identify what I am actually seeing and reproduce the problem.

## Use bookmarks and research as working material

My saved X bookmarks are a recurring source of components, design references, developer tools, and implementation ideas. I ask for [X Bookmarks](usage/codex-29001e721491.md) when an idea in that collection might help. The local archive became useful when the paid API route did not fit what I wanted.

I want broad retrieval when I ask for the full collection to be considered. Reusing a few familiar results is not the same as checking the relevant sources. Visual resources also need their images considered; text alone can miss the reason I saved them.

For technical choices, I often ask to look at GitHub code, documentation, and comparable implementations. Research should explain what a dependency would do in this project. The Effect discussions, Next.js Cache Components adoption, chat SDK investigations, and native speech work all involved that kind of comparison.

Two specific skills in that work were [Effect](usage/shared-76e326cf9722.md) and [Next Cache Components Adoption](usage/codex-59942fde8b7e.md). I asked about where Effect would help and explicitly installed the cache adoption skill before applying it to the project.

New versions can be worth using, but I do not have a blanket preference for migrations. I have asked for selective adoption where it helps, preserved existing behavior, and deferred other changes. For native utilities, speed, resource use, and battery cost have been explicit reasons to compare approaches.

## Build against the real workflow

I tend to describe a feature through the people and actions involved. In the CRM this includes the person creating a query, the team assigning work, the person receiving an alert, and the staff member who needs a file later. A fix has to work through that sequence.

Permissions, notification recipients, backend validation, and shared file behavior often need to agree. A form that accepts a value the next step rejects is unfinished. A document endpoint returning successfully does not prove the viewer opens the file. Spreadsheet templates need to survive the intended import and export workflow.

For Blueprint chat and resource indexing, the actual connected sources matter. A plausible answer that overlooks a source is not enough. I test across the sources users expect to have, and I want missing coverage identified. The product's integrations also need to work for its users, rather than only through tools available to my coding agent.

I prefer an installed or running deliverable I can try. That can be a local app, a preview, a working prototype, or a document in the format I will use. A screenshot alone is useful evidence for appearance, but it does not complete an interactive feature.

## Verify behavior without adding busywork

I ask for checks that can catch a meaningful failure. Depending on the change, that includes type checking, lint, tests, real interactions, permissions, and visual review. [Systematic Debugging](usage/codex-0c6c73486cb6.md), [Requesting Code Review](usage/codex-45f1e74c4c7b.md), and [Code Review](usage/shared-c52c686ae6e6.md) are methods I have requested for this work.

I have pushed back on tests for tiny display changes and tests that only confirm the chosen implementation exists. For teaching projects, I want tests that accept another valid implementation. [TDD](usage/shared-523d30826d8e.md) is available in the collection, but the session evidence does not justify claiming I require it for every change.

The test must establish the thing being claimed. In the document-viewer sessions, successful automated checks still left the file downloading instead of opening. That needed a real workflow check. The same standard applies to source retrieval, file access, notifications, and UI controls.

Broader checks make sense when they address the scope. Repeating a completed review, demanding production measurements for an unmerged feature, or inventing a benchmark baseline does not help. If evidence is unavailable, I want that stated plainly.

## Choose the environment and release path for the project

My version-control requests evolved. Early CRM sessions often kept everything local on main, with no separate branch, commit, or production deployment. Later sessions explicitly asked for branches, worktrees, pull requests, and stacked work by product area.

That history should not become a universal branch rule. I want the current task's environment and release instructions followed. Local and preview environments let me try changes before they affect users. Production access, changes, and messages need the authority I gave for that task.

When I ask for a merge after review, I do not want an unnecessary second review of the same finished work. When a broader review is needed, I say so. Worktrees and pull requests should also be cleaned up when I ask for cleanup.

I care about accidental effects. In notification work, stopping unwanted messages meant finding the actual paths that could send them. Admin controls can be useful when they allow the intended behavior to be managed, but extra operational work still needs to earn its place in the scope.

## Make cost and dependencies explicit

I often prefer free models, existing tools, or a local approach first. I have rejected a paid bookmark access route and asked for budget limits in model-backed products. I have also asked about paid options when a required capability warranted them. The constraint belongs to the project, not an assumption that everything must always be free.

Research should make the dependency clear: what it provides, whether the existing stack can do the job, what account or runtime it needs, and how I would use it. New SDKs and services are useful when they solve a concrete problem.

I want incomplete integrations called out. A planned provider, sign-in, or future feature should not look finished because its UI is present.

## Write for the person who will read it

I use [Unslop](usage/shared-17f58ad3821c.md) and other writing skills on documents and interface copy. My feedback repeatedly asks for less AI jargon, less formality where it does not fit, and more useful detail for the actual reader.

A travel-company director needs a different explanation from the next coding agent. In the messaging research, I asked for the practical choices and actions to be explained without unnecessary engineering or planning-state detail. Technical completeness is not a reason to make the reader decode the document.

For proposals and Blueprint documents, I use previous work, project context, and existing templates to keep the voice and branding consistent. I care about the delivered DOCX, PDF, or Google Docs result, including fonts and layout. Converting a file is not enough if the result loses the template's appearance.

I also ask for concise, informal writing when that suits the assignment. A short problem pitch should explain the problem and audience without turning into a formal report or jumping ahead to a solution. [Wait What](usage/shared-1fd533fd651d.md) is another method I have requested when the explanation needs work.

I have also requested pstack's [Bro](usage/shared-f516390fa5f2.md) for a more natural explanation. That request appears in a Codex session even though the installed package came from Cursor. The collection's tool labels describe where a copy was found, not a restriction on every place I have used it.

## Teaching and coursework have their own goals

For Blueprint workshops, I start with what beginners need to understand and do. I have asked for terminal, editor, Git, and authentication setup to be explained without assumed knowledge. The workshop should use an actual project, examples, and meaningful tasks for the people involved.

Using AI does not remove the learning goal. I want students to debug, explain decisions, and learn the tools. Tests and assignments should support that rather than reward one exact generated solution. Project briefs also need appropriate scope and accessible sources for the students who will receive them.

For coursework, I commissioned reusable [Universal Study Guide](usage/codex-a0c48dc56087.md) and [Universal Cheatsheet Maker](usage/codex-ad6d11372fc6.md) skills from existing local templates, with [Writing for Agents](usage/shared-86a1d67daa41.md) helping turn those templates into skills. These are a separate branch of the collection. Their goals include covering the supplied material, explaining prerequisites and worked examples, and respecting the requested page limits.

## Leave enough context to continue

[Handoff](usage/shared-9eb20917fed9.md) is one of the most repeated skills in my requests. I use it when stopping a session, changing agents, moving between planning and implementation, or continuing a large project later.

A continuation handoff needs the current stage, completed work, pending decisions, findings, remaining tasks, and the next action. I often keep it local under `.scratch`. I want another agent to resume without making me reconstruct the conversation.

That is different from a human-facing update. For me or a nontechnical reader, explain what changed, why it matters, what was checked, and what remains. Private planning detail belongs in the continuation material when it is useful there.

## Keep the skills reusable across tools

I have repeatedly asked to gather skills across Codex, Cursor, Claude, and shared locations. The August request explicitly asked for copies without removing the originals. I also wanted plugin skills included, rather than only the obvious standalone folders.

The collection includes third-party skills, native app skills, and workflows I commissioned or customized. Burn, Improve AIO, Frontend AIO, and the study templates reflect that customization. Having their names in the collection does not establish authorship of every file or grant redistribution rights.

I want the whole archive preserved, with sources and distinct versions visible. The active installation still needs a compatible version choice and the relevant tools. This repository's [catalog](catalog.md), [source records](sources.md), and [installation guide](installation.md) handle that part.

## Changes worth remembering

Early July frontend instructions routed work through Cursor tools. Later July requests removed automatic Composer routing and asked for direct frontend work. The current default reflected in the customized frontend skill is direct Codex work unless I request Cursor for the task. In October I explicitly tried Cursor models for a prototype, then asked to stop and return to Codex. That was a deliberate task choice.

I also moved between local main work and isolated branches, between planning-only reviews and authorized implementation, and between broad audits and narrow corrections. The stable pattern is to understand the project, decide the scope, use the skills that can contribute, and check the result I will actually use. The details stay responsive to the project and my current instructions.
