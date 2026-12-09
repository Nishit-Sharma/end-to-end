# Turn requests into working prompts

This file is a set of task contracts and handoff patterns, not a second router and not an autonomous prompt generator. The main skill resolves the user's intent; the domain references supply the craft. Use a pattern when it prevents an actual omission. A polished prompt is the deliverable only when the user asks for a prompt. Otherwise use it to do the requested work.

## Resolve five fields, then choose the route

- **Goal:** the result the person wants and who needs it. “Make a landing page” names an artifact; “help nearby beginners choose and book a ceramics class” explains its job.
- **Done:** the complete output and a checkable finish condition that can pass or fail. Separate a local design proposal, runnable prototype, integrated feature, and publication. Include preserved behavior and explicit exclusions.
- **Proof:** what would distinguish success from a convincing-looking failure. An answer needs supported claims; a rewrite needs meaning and voice fidelity; UI needs rendered and functional checks; a working integration needs a real boundary-crossing journey.
- **What you already know:** actual source material, current state, examples, prior attempts, accepted/rejected choices, and marked assumptions. Include the latest correction, not just the original request.
- **Constraints:** environment, authority, privacy, platform, budget, time, desired quality, dependencies and non-negotiable behavior. Do not manufacture constraints to make the work easier.

Fill the fields from evidence before asking. For a short edit, they can reduce to “Preserve meaning and voice; verify the changed facts; return the edited paragraph.” For substantial work, a compact written contract makes omissions and disagreements visible. Avoid assigning the model a flattering role instead of defining the output. “World-class expert; be stunning and thorough” says little about what should change or how it will be judged.

A useful assembled pattern:

> Goal: [outcome/audience]. Done: [complete artifact, pass/fail finish condition]. Proof: [observable acceptance]. Known: [sources/current state/feedback/assumptions]. Constraints: [preserved behavior, resources, authority]. Use [relevant route and depth]. Resolve discoverable facts; ask only about consequential gaps. Deliver [actual result].

These are content fields, not required visible formatting. Follow the host/channel's presentation rules.

## Worked example: a distinctive frontend

User request: “Make this ceramics studio page feel less like a generic startup.”

Weak expansion: “You are an expert designer. Create a beautiful, modern, responsive and accessible experience.” It neither identifies the rejected composition nor gives a design criterion.

Better internal contract:

- Goal: make the studio's material character and class offering immediately legible to first-time visitors.
- Done: revise the requested page locally, preserving real class data, booking behavior, navigation and established brand anchors. No publishing.
- Proof: inspect the first screen and booking path at the actual desktop/mobile targets; compare hierarchy, composition, real content and interaction states against the chosen direction. Do not treat build success as a visual verdict.
- Known: inspect the existing render, tokens, assets, supplied references and prior rejection. Determine whether the owner rejected styling or the overall composition.
- Constraints: use actual available assets and truthful copy. Preserve working behavior and accessible interaction. No fake testimonials, invented stock photography, or automatic new design system.

Then load [frontend](frontend.md) for composition, typography, layout, content and implementation judgment. Use [design experiments](design-experiments.md) only if a consequential direction is unresolved or the real component needs state stress-testing. A direction can be confidently chosen without building three variants for every request. For changed interaction behavior, add [motion/interactions](motion-and-interactions.md).

## Worked example: writing in the user's voice

User request: “Make this update sound like me, less corporate.”

Useful internal contract: preserve the update's facts, uncertainty and ask; infer voice from relevant supplied samples; remove inflated framing; make the main news concrete; return only the rewritten update. Read [writing](writing.md) to extract observable voice patterns and perform the editorial passes. Do not replace corporate formality with generic choppy internet voice, add personal anecdotes, strengthen a tentative date into a promise, or include the analysis when the user asked for final text only.

Proof is a source-to-draft check: same numbers, dates, actors, conditions, certainty and commitments; recognizable rhythm/diction for this audience; no unsupported claims. It is not an AI-detection score or a promise of indistinguishability.

## Worked example: a narrow bug versus a broad redesign

User request: “The filter menu clips in the scrolling table at narrow widths. Fix that.”

Goal is usable filtering, not a new aesthetic. Done is a local repair preserving table scrolling and selection. Known includes the real dropdown/component, containing overflow/stacking contexts, trigger geometry and narrow-width reproduction. Proof reproduces the clipping before repair and checks open/close, scroll/resize, keyboard focus and relevant collision behavior afterward. Route to [engineering](engineering.md) plus frontend at component scale. Inspect the existing popup primitive before inventing a portal or changing shared CSS. No moodboard, extra design variants or full-site audit is implied.

If no repository or artifact is supplied, identify that missing input. A plausible CSS suggestion is not an implemented or verified fix.

## Verification design

“What observation would distinguish [working behavior] from [credible failure]? Use [real input/surface] on [source/build identity]. Specify expected result before observing actual result. Preserve [raw evidence] and label boundaries it does not cover. If a fixture is necessary, keep real acceptance open.”

Specify the failure the check should catch. “Test everything” is weaker than “Replay the same import event twice and confirm exactly one persisted record.” For prose, “ensure high quality” is weaker than “the uncertainty about Friday must remain explicit.” See [verification methods](verification-methods.md) for product proof and [writing](writing.md) for editorial checks.

## Worker handoff

“Read [skill path]/references/roles/worker.md, then roles/[card].md, then [project card], one read each, before anything else. Goal: [result]. Done: [pass/fail check]. Proof: [artifact to return]. Inputs: [source identity; owned/excluded files; user decisions quoted with dates; prior report]. Authority: [grants quoted; exact external target]. Run: [project commands]. Keep: [shared invariants]; design fresh: [slice freedom].”

The cards carry the reading rules, authority defaults, hand-back and report shape, so the brief does not repeat them. Use [delegation](delegation.md#brief-workers-with-role-cards) for cards, ownership and integration. A handoff must resolve references such as “the same style” or “the previous bug” into concrete context. Do not forward an entire source dump where a precise pointer works, and do not assume the child has the parent's files or permissions.

## Independent review

“Against [user contract] and [applicable standards], inspect [actual final artifact/diff, including new files] at [identity]. Find missing/wrong behavior and regressions with triggering conditions and evidence. Attempt [risk-focused check]. Separate spec conformance from craft/engineering quality. Report unknowns honestly. Do not assume the implementer's conclusion.”

For a behavioral skill test, give a fresh evaluator the skill, a realistic request, and raw inputs. Withhold the expected response and the author's diagnosis. Ask for the actual requested artifact, not a recitation of the skill. Review outcome and side effects afterward. Use at least one neighboring legitimate task when a new strong default might overreach.

## Recovery after a failed approach

“Two attempts assumed [premise] and failed [gate]. Test that premise with [discriminating observation]. Preserve [accepted work]. Replace the failed method rather than restating its conclusion. Continue independent authorized work. If blocked, record the exact missing observation and next permitted step.”

If the user's criticism is “too shallow,” the next prompt must identify the missing mechanism or source depth, not just append “be more detailed.” If it is “same generic design,” reopen hierarchy/composition rather than ordering more polish. Use [clarification](clarification.md) for a material direction correction.

## Conditional specialist patterns

- **Hidden state:** “Within [scope], extract lifecycles encoded by flags/callbacks. Show reachable states, events, guards, effects, code pointers and invariants. Separate current/intended behavior. Propose the smallest useful change and verify accepted changes with event sequences.” See [state diagnosis](state-and-boundaries.md).
- **Proof sensitivity:** “Identify a credible broken behavior the current checks should reject. Test it in an isolated copy, distinguish a valid survivor from an invalid mutation, improve only missing proof, and show restored-baseline results.” See [challenge a green suite](verification-methods.md#challenge-a-green-test-suite).
- **Caller-first design:** “Before implementing [interface], show a real caller completing its task and handling failure. Compare consequential alternatives with the same example. Reopen the design if implementation forces repeated caller workarounds.” See [design experiments](design-experiments.md).

These patterns activate because the task needs them. Do not append every pattern to every prompt or use a template to widen the user's authority.

## Agent-instruction and harness hygiene

When writing or cleaning up `AGENTS.md`, `CLAUDE.md`, skills, or agent harnesses:

- **Progressive disclosure over bloated root files:** root instruction files are the #1 source of wasted tokens and context rot. Delete no-ops and generic platitudes, keep root instructions minimal and high-signal, and move domain standards into linked reference files loaded on demand.
- **Persistent-state execution over stateless tool chatter:** whether integrating CLI tools or MCP servers, prefer a REPL- or filesystem-backed execution model where intermediate state persists across steps instead of forcing the model to re-emit large payloads through the prompt window on every call.
- **Canary checks for drift:** on long-running sessions or strict harness configurations, a lightweight canary check (detecting early drop of a tiny standing rule) surfaces instruction drift before factual errors compound.
