---
name: frontend-aio
description: Coordinate design, implementation, debugging, and review of web or native interfaces. Use for frontend implementation, redesign, refinement, debugging, or review, and when the user invokes Frontend AIO.
---

# Frontend AIO

Deliver the requested interface using whichever installed skills improve the result. Scale investigation and implementation to the actual surface and preserve the user's design anchors, product behavior, and repository conventions.

## Outcome and scope

Establish the platform, requested behavior, affected surfaces, supplied references, and what would demonstrate completion. Use repository and runtime evidence to resolve routine choices. Ask only for decisions that materially change the product or exceed the user's authority.

Treat review, diagnosis, planning, and prototype requests at their stated scope. For implementation, continue through the requested behavior, rendered inspection, and repairs caused by the change; the first draft is not the handoff point.

## Redesign contract

Treat “full redesign,” “overhaul,” or repeated rejection of the overall design as authorization to reconsider information hierarchy, composition, navigation within scope, component structure, density, and interactions. Separate required behavior, data, accessibility, and explicit brand anchors from replaceable design. The existing layout, JSX, and CSS are not requirements unless the user makes them so.

Small-diff and reuse preferences must not turn a redesign into a styling pass. Reuse sound components and behavior while replacing the composition when needed. A requested refinement or isolated fix still keeps its narrower scope. Routine design decisions do not require another approval or a more detailed user prompt.

## Skill selection

Select any combination of skills that would help. There is no skill-count limit, single-lead requirement, or preference for minimal skill use. Overlapping design, engineering, and review perspectives may all contribute. Resolve conflicting recommendations against the user's intent, platform correctness, and the product's design system.

The live catalog and each skill's invocation policy determine availability. If descriptions are omitted or shortened, inspect candidate frontmatter and policy; resolve stale paths before depending on them. Read selected skills before applying them and load their supporting material when its condition applies.

Consult the relevant sections of [routing.md](references/routing.md) for design, web engineering, motion, native platforms, assets, or verification. These are discovery aids, not an allowlist. Consider other installed skills when the task benefits from them.

## Execution

Implement directly in the shared workspace with the project's tools. Cursor CLI, Cursor Composer, `ui-skills`, and the UI Skills CLI require the user to request that specific tool for the current task, including when work is delegated. Skill selection alone does not require subagents.

Reuse existing tokens, components, and behavior where they serve the requested design; change or replace them when they prevent it. Trace shared consumers where a change can affect other screens. Keep affected loading, empty, error, success, responsive, keyboard, and reduced-motion states consistent with the requested experience.

Follow the user's selected artifact and platform. A specialist's defaults do not authorize a framework migration, new provider, publishing, or a different product. Continue local work and verification under authority already granted; obtain only missing authority for external changes.

## Reference-to-render workflow

For new interfaces and substantial redesigns:

1. **Diagnose the screen.** Inspect the current rendered interface and affected flow. Identify the user's primary task and concrete design failures before editing. Separate behavior and brand invariants from the layout that can change.
2. **Translate references into decisions.** Visually inspect supplied or relevant existing references, not just research summaries or library descriptions. Identify which composition, hierarchy, density, typography, or interaction will transfer and where. “Inspired by Granola” is insufficient; “an editable document heading and compact properties replace the boxed form” is a concrete decision. Reuse prior research; additional research should resolve an actual design question.
3. **Choose a composition.** Consider genuinely different structures before settling on a direction; render alternatives when needed to resolve the choice. Color and corner-radius variations are not different compositions. Choose within the brief without making the user approve every detail.
4. **Render a representative screen early.** Use real components and plausible content at the actual target window size before spreading its patterns across the app. If native packaging or backend setup is blocked, use an available safe UI preview and label mocked behavior. Those blockers should not stall independent design work.
5. **Review and repair the result.** Compare the rendered screen with the old screen and selected references. Judge task clarity, hierarchy, grouping, density, typography, empty space, and interaction quality. Check realistic long content, truncation, sticky controls, and affected responsive states. If the old structural flaw remains, revise the composition instead of adding another polish layer. When appearance differs from intent, inspect computed styles and shared components for the root cause.

Keep reference-to-decision notes brief in working context or existing project documentation. Preserve accepted screenshots and record rejected approaches there when useful for continuation; do not create a separate documentation framework or impose one project's aesthetic on another.

Repeated “still looks poor” feedback about the overall design triggers a fresh composition assessment before further cosmetic changes. Do not repeat the same approach with different spacing. These are internal quality checks, not new user approval gates. When subagent review is authorized or required, give the reviewer the user brief, references, and rendered result before the implementer's rationale so it can independently reject a weak design.

## Completion

Complete when the requested scope works, required checks pass, and visual or interaction claims have rendered evidence from the final source. Functional correctness and visual quality are separate acceptance checks: compilation, passing tests, screenshots existing, and lack of overflow do not establish a coherent design. Compare reproductions and redesigns with their anchors; exercise affected flows and states in a browser, simulator, or device as appropriate. Reject a weak composition internally before handing it back as polished.

Use repository checks and focused verification proportional to the change. Repeat checks after relevant edits or failures, and broaden them when evidence exposes a wider regression surface. If runtime verification is unavailable, finish the feasible work and report exactly what remains unverified. Local checks do not prove a hosted deployment.

Report the outcome, material changes, representative rendered evidence, and remaining limitations. Distinguish mocked preview, native build, native interaction, and deployed verification. Explain skill choices when they account for a consequential decision.
