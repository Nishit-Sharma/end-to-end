# stripe-best-practices

Guides Stripe integration decisions — API selection (Checkout Sessions vs PaymentIntents), Connect platform setup (Accounts v2, controller properties), billing/subscriptions, Treasury financial accounts, integration surfaces (Checkout, Payment Element), and migrating from deprecated Stripe APIs. Use when building, modifying, or reviewing any Stripe integration — including accepting payments, building marketplaces, integrating Stripe, processing payments, setting up subscriptions, or creating connected accounts.

Read the [complete installed instructions](../../bundles/578b81f4e655096f1a6692e95394a1ade0af70f611dcd52db881714af3db7c83/skills/stripe-best-practices/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $stripe-best-practices for <your task and constraints>.`
- Cursor or Claude Code: `/stripe-best-practices <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/stripe/skills/stripe-best-practices`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/stripe/skills/stripe-best-practices`.
- Package source: `~/.codex/.tmp/plugins/plugins/stripe`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-5fdc5938b288`.
- Skill content SHA-256: `b8ed8e83a5c6fd1667e515ebc9b86aa151f602ab2a74b1da2b93544331e9a2b5`.
- Support bundle: `578b81f4e655096f1a6692e95394a1ade0af70f611dcd52db881714af3db7c83`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-5fdc5938b288
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
