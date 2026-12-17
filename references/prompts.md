# Turn requests into working prompts

Worked examples of turning a request into a working contract, plus a few prompt patterns. Use one when it prevents an actual omission. A polished prompt is the deliverable only when the user asks for a prompt; otherwise use it to do the requested work. The five-part brief itself is defined in step 1 of [SKILL.md](../SKILL.md), and worker briefs in [delegation](delegation.md#brief-workers-with-role-cards).

Fill the fields from evidence before asking. For a short edit they can shrink to one line: "Preserve meaning and voice; verify the changed facts; return the edited paragraph." Define the output rather than assigning the model a flattering role: "World-class expert; be stunning and thorough" says nothing about what should change or how it will be judged. The fields are content, not required visible formatting.

## Worked example: a distinctive frontend

User request: “Make this ceramics studio page feel less like a generic startup.”

Weak expansion: “You are an expert designer. Create a beautiful, modern, responsive and accessible experience.” It neither identifies the rejected composition nor gives a design criterion.

Better internal contract:

- Goal: make the studio's material character and class offering immediately legible to first-time visitors.
- Done: revise the requested page locally, preserving real class data, booking behavior, navigation and established brand anchors. No publishing.
- Proof: inspect the first screen and booking path at the actual desktop/mobile targets; compare hierarchy, composition, real content and interaction states against the chosen direction. A build success is not a visual verdict.
- Known: inspect the existing render, tokens, assets, supplied references and prior rejection. Determine whether the owner rejected styling or the overall composition.
- Constraints: use actual available assets and truthful copy. Preserve working behavior and accessible interaction. No fake testimonials, invented stock photography, or automatic new design system.

Then load [frontend](frontend.md) for composition, typography, layout, content and implementation judgment. Use [design experiments](design-experiments.md) only if a consequential direction is unresolved or the real component needs state stress-testing. A direction can be confidently chosen without building three variants for every request. For changed interaction behavior, add [motion/interactions](motion-and-interactions.md).

## Worked example: writing in the user's voice

User request: “Make this update sound like me, less corporate.”

Useful internal contract: preserve the update's facts, uncertainty and ask; infer voice from relevant supplied samples; remove inflated framing; make the main news concrete; return only the rewritten update. Read [writing](writing.md) to extract observable voice patterns and perform the editorial passes. Keep the user's own rhythm rather than a generic casual voice, use only supplied anecdotes, keep a tentative date tentative, and return only the final text when that is what was asked.

Proof is a source-to-draft check: same numbers, dates, actors, conditions, certainty and commitments; recognizable rhythm/diction for this audience; no unsupported claims. It is not an AI-detection score or a promise of indistinguishability.

## Worked example: a narrow bug versus a broad redesign

User request: “The filter menu clips in the scrolling table at narrow widths. Fix that.”

Goal is usable filtering, not a new aesthetic. Done is a local repair preserving table scrolling and selection. Known includes the real dropdown/component, containing overflow/stacking contexts, trigger geometry and narrow-width reproduction. Proof reproduces the clipping before repair and checks open/close, scroll/resize, keyboard focus and relevant collision behavior afterward. Route to [engineering](engineering.md) plus frontend at component scale. Inspect the existing popup primitive before inventing a portal or changing shared CSS. No moodboard, extra design variants or full-site audit is implied.

If no repository or artifact is supplied, identify that missing input. A plausible CSS suggestion is not an implemented or verified fix.

## Verification design

“What observation would distinguish [working behavior] from [credible failure]? Use [real input/surface] on [source/build identity]. Specify expected result before observing actual result. Preserve [raw evidence] and label boundaries it does not cover. If a fixture is necessary, keep real acceptance open.”

Specify the failure the check should catch. “Test everything” is weaker than “Replay the same import event twice and confirm exactly one persisted record.” For prose, “ensure high quality” is weaker than “the uncertainty about Friday must remain explicit.” See [verification methods](verification-methods.md) for product proof and [writing](writing.md) for editorial checks.

## Deepen a prompt after criticism

If the user's criticism is “too shallow,” the next prompt must identify the missing mechanism or source depth, not just append “be more detailed.” To make a prompt deeper rather than bigger, first name what a top practitioner would do that it does not ask for, the rawest material they would start from instead of a digest, the methods and tools they would use, and what outside check (not the author or the agent) would show the result is right; then rewrite the prompt to ask for exactly that. The rewrite settles experiment-answerable choices by prototype and leaves preference choices to the user. If it is “same generic design,” reopen hierarchy/composition rather than ordering more polish. Use [clarification](clarification.md) for a material direction correction.

## Conditional specialist patterns

- **Hidden state:** “Within [scope], extract lifecycles encoded by flags/callbacks. Show reachable states, events, guards, effects, code pointers and invariants. Separate current/intended behavior. Propose the smallest useful change and verify accepted changes with event sequences.” See [state diagnosis](state-and-boundaries.md).
- **Proof sensitivity:** “Identify a credible broken behavior the current checks should reject. Test it in an isolated copy, distinguish a valid survivor from an invalid mutation, improve only missing proof, and show restored-baseline results.” See [challenge a green suite](verification-methods.md#challenge-a-green-test-suite).
- **Caller-first design:** “Before implementing [interface], show a real caller completing its task and handling failure. Compare consequential alternatives with the same example. Reopen the design if implementation forces repeated caller workarounds.” See [design experiments](design-experiments.md).

Add a pattern only when the task needs it.
