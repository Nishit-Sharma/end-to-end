# Frontend work, from direction to real use

This bundled procedure covers UI without requiring another frontend skill. Apply every relevant aspect at the change's scale: a visible-copy correction needs a local assessment, not a full redesign. For a non-UI task this guide does not apply.

## Inspect before changing the surface

Read the brief, existing screens, product behavior, target platform, and actual rendered state when accessible. Identify the main user task, accepted design anchors, and affected supporting states. Resolve routine choices from evidence. A plan, diagnosis, or prototype keeps its stated finish.

Classify the request. Refinement preserves the accepted composition. An explicit full redesign or repeated rejection of the overall design can change hierarchy, layout, density, and in-scope navigation; required behavior, accessibility, brand anchors, and data remain constraints. Do not answer rejected composition with another cosmetic pass.

## Ground direction in the actual product

Discover existing tokens, components, patterns, content vocabulary, and design-system maturity before proposing replacements. Search for an existing component before declaring a gap. For greenfield work, label new values as proposed rather than an established system. Choose the strongest applicable sources for this surface, not every source or the newest plugin; complementary craft, design-system, and platform methods can be combined without duplicate assessments.

When user research is supplied, keep direct observations/quotes separate from interpretations. Count prevalence against the real sample and disclose method, bias, and missing data. Link opportunities to evidence; do not invent participants, segments, research sessions, or usability outcomes. Research retrieval or a screenshot review is not measured human testing.

For a design handoff, specify affected states/variants, behaviors, responsive changes, content edge cases, focus/announcements, gestures, and motion contract at component scale. Preserve coherent tokens and document migration implications when changing shared primitives. Do not publish research, submit design-system requests, create tracker tasks, or install a Figma bridge as an assumed side effect.

## Direction before UI code

For consequential design choices, inspect supplied references and find additional references only to answer a specific open question. Saved visual material must actually be viewed before supporting a visual claim. Record the chosen composition, information hierarchy, density, type/color/icon intent, and motion stance. For a small fix, record the affected component decision. A plausible recommendation is not user acceptance when that acceptance is required.

Cover each triggered aspect with a concrete decision or finding, not merely a list of loaded skills:

- Structure/layout: grouping, responsive hierarchy, realistic content, long/empty states, overflow, navigation, and scroll/sticky behavior.
- Type/color/icons: legibility, coherent scale and emphasis, semantic contrast, recognizable actions, and density appropriate to the task.
- Accessibility: semantic roles and names, keyboard path, focus visibility/order/restoration, contrast, touch targets, and assistive behavior. Use the project's standard, otherwise WCAG 2.2 AA for web work. Its target-size minimum is 24×24 CSS pixels with criterion exceptions; 44×44 belongs to the enhanced AAA target-size criterion and can also be a useful usability preference. Do not call a preference an AA requirement or claim compliance from a screenshot alone.
- Copy: user intent, accurate labels, useful errors, and consistency.
- Interaction/motion: feedback, continuity, interruption, repeated actions, reduced motion, cancellation, and state changes. For interactive changes use [motion and micro-interactions](motion-and-interactions.md): specify and test the affected states/transitions. Reading animation guidance does not satisfy the requirement.

For parallel specialists, each owns its findings file or disjoint edits; one integrator reconciles proposals against the direction. Do not let isolated optimizations fragment the experience.

When direction is uncertain or component states are fragile, use [comparable UI variants or real-component specimens](design-experiments.md). For a broad product assessment, first make the [behavior map](verification-methods.md#describe-the-product-to-discover-missing-behavior). These methods produce actual artifacts and observations, not a list of suggested skills.

## Implement the whole affected flow

Reuse sound components/tokens and change them when the direction calls for it. Connect visible controls to real behavior within scope. Include applicable loading, empty, error, success, permission-denied/repaired, offline, and persistent states. Inspect one representative case at real target sizes before spreading the pattern.

For native/mobile auth or forms, include keyboard opening/dismissal, focus and viewport resize, submit/loading/error recovery, deep links and auth callback return, app background/foreground, and back navigation when affected. A browser version does not cover these native boundaries. For data shown as fresh/current, define age, invalidation, refresh, and stale labeling explicitly.

## Accept function and appearance separately

Run automated checks, then drive the actual affected journey on its target surface. Use fresh observations after structural actions. Confirm the runtime is serving the intended source/build before accepting captures. Compare rendered final states to the direction and actual references; do not infer visual quality from compilation or a saved image path. Trace unexpected appearance to styles/shared primitives and recheck the repaired states.

Give stage-appropriate critique with specific user impact and evidence; preserve deliberate successful choices without a required praise quota. Review the whole journey as well as individual fixes. A set of closed defect tickets is not a coherent design verdict. Record observed evidence, unavailable surfaces, remaining user decisions, and source identity. Use [product readiness](product-readiness.md) for real dependencies and launch status. Reopen affected gates after changes.
