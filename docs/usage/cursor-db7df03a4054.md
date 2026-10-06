# connect-recommend

Use this skill when the user asks about Stripe Connect configuration, charge patterns, Dashboard access, or how to get started with Connect, is building a marketplace, platform, multi-vendor store, gig platform, or subscription platform, needs to pay out sellers, vendors, or providers, mentions split payments, revenue sharing, multi-party payments, or similar payment distribution concepts, provides a company URL or business description for a recommendation, builds SaaS that routes money between parties (for example, POS, booking, invoicing — not operational SaaS without payment routing), asks about onboarding or KYC for merchants, sellers, and vendors, mentions connected account Dashboard or responsibility configurations, or asks about payment flows, white-label payments, or embedded payments.

Read the [complete installed instructions](../../bundles/8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938/skills/connect-recommend/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $connect-recommend for <your task and constraints>.`
- Cursor or Claude Code: `/connect-recommend <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/stripe/skills/connect-recommend`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/stripe/e4856d5f871fb9c347db2ce8e5a96f6513393d11/skills/connect-recommend`.
- Package source: `~/.cursor/plugins/cache/cursor-public/stripe/e4856d5f871fb9c347db2ce8e5a96f6513393d11`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-db7df03a4054`.
- Skill content SHA-256: `d0fb1f7bf1fafd8c143ce3568556b74fc375c162e03a249b2ed04dd255ada7a6`.
- Support bundle: `8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-db7df03a4054
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
