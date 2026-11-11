# Build evidence that can catch the mistake

## Describe the product to discover missing behavior

For unfamiliar products, broad improvement requests, or incomplete acceptance coverage, walk the in-scope product feature by feature. For each feature record a stable name, real entry path, preconditions, user actions, visible outcome, failure/recovery behavior, and source/evidence pointer. Separate intended behavior, observed behavior, and unknowns; contradictions become findings rather than silently rewriting the spec to match the app.

Use this map to select acceptance journeys and locate features on later runs. Keep it bounded to the request, update affected rows when behavior changes, and inspect the actual runtime before marking a row verified.

Sources: [Steve Ruiz's product-description method](https://x.com/steveruizok/status/2091595981603185077), [Almonk's description and linked source](https://x.com/almonk/status/2092136993366872339). The linked gist was unavailable during this review; no unseen implementation is claimed.

## Turn repeated verification into a reusable tool

When agents repeatedly reinvent setup or interaction scripts, inspect existing harnesses first. If the missing automation is within scope, create the smallest project-local commands for launch, doctor/readiness diagnosis, controlled interaction, evidence capture, and owned cleanup. Reuse the project's auth/test-data seams, expose readable help and machine-readable outcomes, and make destructive operations explicit rather than implicit in setup. No new service, package, account, or persistent job is required by this method.

Connect commands to the feature map, then execute one representative journey from clean owned state. Verify the harness actually launches the intended build, reports its own setup failures separately from product regressions, preserves evidence through cleanup, and stops only owned resources. For a repeated edit or codemod, prove safe reruns on an owned sample before broad application; do not build an automation framework for a one-off change. A generated but unrun helper is a draft. Reuse it on subsequent slices; maintain the affected map/recipe when source changes.

Source: [poteto's verification-infrastructure guide](https://x.com/poteto/status/2094457600259842065). Adapted without its infrastructure purchases, cloud-agent requirement, or recurring-job defaults.

## Challenge a green test suite

For a suspicious test, ask what observable contract it owns, which credible regression would make it fail, and what distinct risk it adds beyond existing coverage. Prefer the actual caller boundary; avoid production hooks whose only purpose is helping a test inspect internals.

Preserve an immutable baseline of both implementation and tests before comparing variants. Make repeat runs load that baseline rather than silently treating the improved suite as the original. On an isolated owned copy, introduce one plausible defect or negative input. A valid challenge runs and demonstrates wrong behavior. If the intended test stays green, improve its independent expected result or covered path. Compilation errors, unrelated failures, timeouts, and equivalent mutations do not establish sensitivity. Restore the baseline and rerun it.

Keep distinct security, compatibility, storage, transport, and lifecycle contracts. Do not delete tests by count, slowness, or an E2E-only slogan. For authorized removal, identify remaining proof first; a failing baseline may reveal a product bug.

Sources: [saved mutation-testing lead](https://x.com/steveruizok/status/2117339249532182937), [cargo-mutants](https://mutants.rs/), [OpenClaw's test-audit authoring gate](https://github.com/openclaw/openclaw/blob/main/.agents/skills/test-audit/SKILL.md), discovered through [steipete's bookmark](https://x.com/steipete/status/2103147927313199260). No mutation-tool installation is assumed.
