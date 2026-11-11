# Resolve design with concrete specimens

## Design the caller before the implementation

For a new shared API or consequential interface change, write a minimal realistic usage example before internals: inputs, normal outcome, failure/cancellation behavior, and what callers must know. Sketch only the types/signatures needed by that example. Try it against actual consumers and inspect whether complexity is hidden or pushed into every call site.

If a material design choice remains, compare a few distinct sketches or permitted throwaway implementations using the same usage examples. Prefer evidence over long abstract argument. During implementation, unexpected parameters, repeated caller workarounds, or forced type escapes reopen the design decision; do not accumulate adapters merely to preserve the initial sketch. Changes to public contracts still need their own scope/compatibility decision.

Exit: the example is usable, the accepted interface serves real callers, and the implementation verifies those examples. A plan-only request delivers the sketch without building.

Source: [poteto's planning and architecture guide](https://x.com/poteto/status/2097732320606507506).

## Build a focused reference board

Before exploring visual directions, state the surface, platform, target outcome, and actual constraints in one line. Start with supplied examples or authorized saved references; use short concept and synonym families to fill concrete gaps. Inspect each selected example rather than trusting its title or thumbnail. Keep a small task-local board grouped by the design decision it informs. Each entry needs its source link, the exact element worth borrowing, and whether it is a shipped product, a concept, or unknown. Unknown provenance is not production evidence.

Use the board to propose a direction, not to copy a whole product or replace the user's brief. For “more like this,” preserve the selected characteristics and exclude prior URLs. No fixed reference quota, new integration, external upload, or persistent gallery is implied.

Source: [Raphael Salaja's gather announcement](https://x.com/raphaelsalaja/status/2119931555875282991), [reviewed primary procedure](https://github.com/raphaelsalaja/skills/blob/29f08b5c177e2a86c1786b691fe1d84f222b58f5/skills/gather/SKILL.md). Original synthesis; the source repository declares MIT licensing. “Unknown” is an explicit evidence-limit adaptation.

## Make UI alternatives comparable

For unresolved consequential layout or interaction choices, pick a named axis of difference such as density, navigation, or motion. Build a few working variants with the same realistic content, surrounding app context, and target dimensions; superficial color swaps do not explore a layout decision. Exercise the same task in each and compare tradeoffs. Keep experimentation isolated from production. The user retains taste decisions reserved to them; promote only the selected direction within authority.

Source: [Emil's prototype recommendation](https://x.com/emilkowalski/status/2099948779864793303), [full prototype procedure](https://github.com/emilkowalski/skills/blob/main/skills/prototype/SKILL.md).

## Stress the real component, not a lookalike

For complex component states or layout fragility, import the actual component into an authorized scratch route or existing story harness. Derive scenarios from its reachable code/data branches; vary only meaningful inputs and combinations. Feed fixtures through existing props/query/provider seams, preserve app styles, and keep live production data out. Hold loading/error states deterministically and check that fixtures actually arrive.

Compare labeled specimens for relevant long/empty/multilingual content, item counts, constrained width, permissions, and supported environment modes. Do not add fictional production branches or rebuild the component to make the demonstration easier. Report observed breaks separately from design opinions. Recheck affected specimens after a repair; a fixture does not replace the real journey. Preserve requested evidence and handle only owned temporary artifacts under the task's cleanup authority.

Sources: [Jakub's break/variant announcement](https://x.com/jakubkrehel/status/2092323505387745540), [state workbench announcement](https://x.com/jakubkrehel/status/2108217939556233615), and the corresponding locally inspected source procedures from [jakubkrehel/skills](https://github.com/jakubkrehel/skills).
