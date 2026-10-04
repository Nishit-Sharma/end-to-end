# stripe-best-practices

Guides Stripe integration decisions across API selection (Checkout Sessions vs PaymentIntents), Connect platform setup (Accounts v2, controller properties), billing/subscriptions, tax and registrations (Stripe Tax, automatic_tax, product tax codes), Treasury financial accounts, integration options (Checkout, Payment Element), migrating from deprecated Stripe APIs, and security best practices (API key management, restricted keys, webhooks, OAuth). Use when building, modifying, or reviewing any Stripe integration, including accepting payments, building marketplaces, integrating Stripe, processing payments, setting up subscriptions, collecting sales tax, VAT, or GST, creating connected accounts, or implementing secure key handling.

Read the [complete installed instructions](../../bundles/ca76902ad26bb30170cfa448b61cd83dadc0d20fc57be95d74df981d37d2858d/skills/stripe-best-practices/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $stripe-best-practices for <your task and constraints>.`
- Cursor or Claude Code: `/stripe-best-practices <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/stripe-best-practices__cursor-plugin__cache__cursor-public__stripe__1953b6cce7344d880a054c42b8dd21ca3e50ebd5`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/stripe/1953b6cce7344d880a054c42b8dd21ca3e50ebd5/skills/stripe-best-practices`.
- Package source: `~/.cursor/plugins/cache/cursor-public/stripe/1953b6cce7344d880a054c42b8dd21ca3e50ebd5`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-475eefc86c33`.
- Skill content SHA-256: `0a6afca7b26472703099bf19b695a6bd1c4cbbfe957a1071375466b19da2b232`.
- Support bundle: `ca76902ad26bb30170cfa448b61cd83dadc0d20fc57be95d74df981d37d2858d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-475eefc86c33
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
