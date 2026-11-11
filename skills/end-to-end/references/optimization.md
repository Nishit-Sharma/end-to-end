# Optimize the right feedback loop

## Validate the metric before climbing it

For performance work, choose an actual user journey and measure from user action to useful rendered result. Separate client, server, and waiting time. If a faster deterministic proxy is useful, demonstrate that improving it also improves the user-visible measure on representative workloads. Reject proxies that reward skipped work or fail that relationship.

Run bounded experiments with a hypothesis, comparable baseline/treatment, correctness gate, result, and keep/revert decision. Retain null and negative results so later attempts do not repeat them. Preserve user edits; use isolated variants where reverting a trial would be ambiguous. Stop at the agreed target/budget, a blocker, or diminishing returns, not an endless improvement loop.

Protect a demonstrated win with a proportionate check when authorized. A laboratory result is not a production result; production observation, flags, deployment, and recurring checks require the corresponding access and authority. Weigh maintenance complexity against measured user benefit.

Source: [Anthropic's performance methods](https://claude.dev/blog/how-we-made-claude-ai-faster/), found through [the saved ClaudeDevs post](https://x.com/ClaudeDevs/status/2102839691154427983). Its reported speedups are not promises for another project.

## Diagnose slow CI by phase

When the check loop is the bottleneck, inspect real runs and separate queue wait, checkout/install/setup, and test execution. Optimize the dominant phase, not the most visible one. Compare cold/warm cache behavior, resource contention, and the longest dependency chain before adding parallelism or removing tests.

If using affected-only selection, prove the selector schedules a known changed dependency and fails closed when its baseline is unavailable. A successful job with no relevant tests is not proof. Preserve isolation unless cleanup is demonstrated; more workers can make a constrained runner slower. Runner purchases, tool replacements, hooks and CI changes require task authority.

Source: [Owen Gretzinger's CI case study](https://x.com/owengretzinger/status/2116291924219060319). Adopt the diagnostic method, not its vendor choices, paid capacity, or blanket isolation setting.
