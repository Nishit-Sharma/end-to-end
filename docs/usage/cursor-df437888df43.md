# metronome

Guides Metronome usage-based billing integration decisions — event ingestion (single and batch, idempotency, billable metrics), contract design (rate cards, overrides, dimensional pricing, products), invoicing lifecycle (grace periods, finalization, Stripe sync), credit and commit management (prepaid, postpaid, thresholds, auto-recharge), and Stripe integration (arrears invoicing, tax providers, line item limits). Use when building, modifying, or reviewing any Metronome integration — including ingesting usage events, creating customers, contracts, or rate cards, designing billable metric group keys, managing credits and commits, configuring invoicing, syncing invoices with Stripe Billing, billing AI applications for token usage, setting up self-serve (PLG) pricing, reviewing customer health, commit burn, portfolios, or renewals, or migrating from Stripe Billing Meters to Metronome.

Read the [complete installed instructions](../../bundles/8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938/skills/metronome/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $metronome for <your task and constraints>.`
- Cursor or Claude Code: `/metronome <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/stripe/e4856d5f871fb9c347db2ce8e5a96f6513393d11/skills/metronome`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/stripe/e4856d5f871fb9c347db2ce8e5a96f6513393d11/skills/metronome`.
- Package source: `~/.cursor/plugins/cache/cursor-public/stripe/e4856d5f871fb9c347db2ce8e5a96f6513393d11`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-df437888df43`.
- Skill content SHA-256: `35d7adef320d2b178e7ef31269aeb8b6dcb3b02c0efb2d04e3d933e2c75e8edf`.
- Support bundle: `8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-df437888df43
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
