# stripe-best-practices

Guides Stripe integration decisions across development and test environment planning (separate sandboxes vs the shared test mode sandbox), API selection (Checkout Sessions vs PaymentIntents), Connect platform setup (Accounts v2, controller properties), billing/subscriptions, tax and registrations (Stripe Tax, automatic_tax, product tax codes), Treasury financial accounts, integration options (Checkout, Payment Element), migrating from deprecated Stripe APIs, and security best practices (API key management, API key permissions, webhooks, OAuth). Use when planning, building, modifying, testing, or reviewing any Stripe integration, including choosing a development environment, accepting payments, building marketplaces, integrating Stripe, processing payments, setting up subscriptions, collecting sales tax, VAT, or GST, creating connected accounts, or implementing secure key handling.

Read the [complete installed instructions](../../bundles/8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938/skills/stripe-best-practices/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $stripe-best-practices for <your task and constraints>.`
- Cursor or Claude Code: `/stripe-best-practices <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/stripe-best-practices__cursor-plugin__cache__cursor-public__stripe__1953b6cce7344d880a054c42b8dd21ca3e50ebd5`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/stripe/e4856d5f871fb9c347db2ce8e5a96f6513393d11/skills/stripe-best-practices`.
- Package source: `~/.cursor/plugins/cache/cursor-public/stripe/e4856d5f871fb9c347db2ce8e5a96f6513393d11`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-475eefc86c33`.
- Skill content SHA-256: `53d5c9cbe9bb0cf78b9edc6a430840cc5d5ca1bf50520ddf5929a10decc90fa6`.
- Support bundle: `8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-475eefc86c33
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
