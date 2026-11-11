# Expose the structure hiding in behavior

## Extract implicit state machines

Use for tangled flags, async flows, retry/cancellation bugs, or a requested state audit. Scope the subsystem first; an app-wide audit inventories candidates before choosing a migration.

1. Trace where related flags/status values are read and written. Group values governing the same user lifecycle; enumerate reachable combinations from real transitions, not every mathematical combination.
2. Write a state/event table or diagram. Each edge names its guard, state change, side effect, and code location. Distinguish implemented behavior from desired behavior and missing evidence.
3. Identify impossible combinations, duplicated transitions, late callbacks after cancellation, retries, and recovery paths. State the invariants and what users observe when one breaks.
4. Rank candidate fixes by user experience, maintenance cost, and how reliably another agent can understand/change the system. An explicit reducer or transition function earns its place when it removes ambiguity; a framework installation is not the goal.
5. With implementation authority, migrate one bounded lifecycle, preserve legitimate behavior, and run event-sequence regressions through the real interface. Keep model and code correspondence visible. A diagram alone is not a fix or proof.

Exit: scoped machines and invariants are accounted for; each accepted change has reproducible transition evidence. Formal checking remains optional and bounded.

Sources: [Voxyz's implicit-state prompt](https://x.com/Voxyz_ai/status/2119444845890617507), [Matt on reducers/state machines](https://x.com/mattpocockuk/status/2110818314499072493), and [poteto on statecharts and their limits](https://x.com/poteto/status/2118416074601545968).

## Diagnose co-change instead of chasing symptoms

Use for recurring cross-file fixes or a structural refactor. List concrete problem locations and consequences. Compare domain ownership, dependency edges, and available history of files changing together. Shared commits are clues, not proof of a shared responsibility.

Classify the friction: pieces that must change together but hide that relationship; pieces coupled despite changing for different reasons; or machinery with no independent useful role. Flags/retries/wrappers are investigation clues, not automatic deletion targets.

Group several symptoms under the structural fix that would remove their shared cause. Test the proposed boundary against an example future change: does knowledge become local, or merely move behind more forwarding layers? Preserve behavior pins while making authorized moves; recheck dependency edges and callers afterward. Keep unavoidable coupling explicit.

Exit: the scoped symptoms have dispositions, the new boundary reduces a demonstrated change burden, and affected behavior still passes. No unbounded architecture sweep is implied.

Source: [saved Caldo recommendation](https://x.com/mazeincoding/status/2118378948304458062), [full untangle-codebase procedure](https://github.com/caldoai/skills/blob/main/skills/untangle-codebase/SKILL.md).
