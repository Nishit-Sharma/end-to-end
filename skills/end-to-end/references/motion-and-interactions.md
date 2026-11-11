# Motion and micro-interactions that support the task

Read for interactive UI changes, not a text-only correction. Cover behavior first; motion can clarify feedback, continuity, spatial relationships, or a rare moment of delight. No motion is a valid choice. A frequent control or urgent task must remain responsive without waiting through a performance.

## State and interaction contract

Map only the changed control/journey's relevant states: idle, hover where available, focus, pressed, disabled, pending, success, error, cancel/retry, exit, and re-entry. Record events and ownership: what starts work, what can overlap, what cancels, what survives navigation, and which result is still current. For fragile lifecycle logic use [state diagnosis](state-and-boundaries.md).

Specify the trigger, beginning/end state, purpose, timing/easing or spring, spatial origin, interruption/retargeting, cancel behavior, reduced-motion equivalent, focus/announcement behavior, and performance target. Scale this to the component; a drawer does not need a whole design-system dossier.

## Choose and implement

Reuse the project's tokens, primitives, platform behavior, and strongest applicable specialist guidance. Treat fixed timing tables, press scales, ease-in/out bans, and blanket layout-animation bans as starting opinions, not universal standards. Choose by task frequency, distance, continuity, and measured cost. Preserve sound existing design decisions.

Implement one representative interaction before spreading it. Direct manipulation follows input without a lagging timing curve; release may settle with appropriate momentum. Keep linked properties driven by one progress/state source so they do not drift. Give users a keyboard/non-gesture path. Do not hijack scrolling or require hover on touch.

For multiple elements, distinguish the focus of attention, useful supporting motion, decoration, and what stays still. Run related changes together unless order carries meaning. Avoid stacking parent entrances and delayed child sequences that make a frequent interface wait. Tie accents to the actual event, not an arbitrary timer. Cancellation and newer input must win over stale completion callbacks. Do not gate a visible control on decorative motion finishing.

Reduced motion preserves information and action completion through stable states, concise non-motion feedback, or a simpler transition appropriate to the platform. Do not indiscriminately zero every CSS duration when completion logic depends on an event. Decorative bounce, parallax, and repeated attention loops need particular restraint. Never call motion an accessibility improvement without evidence.

## Observe the real transition

Drive the representative case on the actual target surface, then affected neighboring flows. Check relevant rapid repeat, reversal, open-close-open, Escape/back, focus restoration, mid-flight navigation/unmount, slow/failing responses, retry/cancel, keyboard/touch, reduced motion, long/localized content, and re-entry. Verify no duplicate requests, stuck pending state, ghost overlays, stale result, lost focus, or dead control remains.

Inspect actual transitions or recordings; a screenshot proves a state only. Measure rendering/interaction cost when making a performance claim; choose transform/opacity where appropriate but inspect layout, paint, compositing, and main-thread effects instead of trusting a slogan. Label unavailable device, assistive-technology, or motion checks. Recheck after integration; maintain a reusable check only when repetition justifies it.
