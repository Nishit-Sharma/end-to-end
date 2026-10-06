# stripe-best-practices

Guides Stripe integration decisions — API selection (Checkout Sessions vs PaymentIntents), Connect platform setup (Accounts v2, controller properties), billing/subscriptions, Treasury financial accounts, integration surfaces (Checkout, Payment Element), and migrating from deprecated Stripe APIs. Use when building, modifying, or reviewing any Stripe integration — including accepting payments, building marketplaces, integrating Stripe, processing payments, setting up subscriptions, or creating connected accounts.

Read the [complete installed instructions](../../bundles/b18de582efcee4a4d4adbb1223a190634234ff6ec3771ae2b2619d55da681cfe/skills/stripe-best-practices/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $stripe-best-practices for <your task and constraints>.`
- Cursor or Claude Code: `/stripe-best-practices <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/build-web-apps/skills/stripe-best-practices`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/build-web-apps/skills/stripe-best-practices`.
- Package source: `~/.codex/.tmp/plugins/plugins/build-web-apps`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-a378e3e6cb33`.
- Skill content SHA-256: `7b302ed298cdbfc2475c87b151eeb734b401d5e9886158cbbed150a4c19288fc`.
- Support bundle: `b18de582efcee4a4d4adbb1223a190634234ff6ec3771ae2b2619d55da681cfe`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-a378e3e6cb33
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
