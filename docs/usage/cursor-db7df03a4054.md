# connect-recommend

Use this skill when the user asks about Stripe Connect configuration, charge patterns, Dashboard access, or how to get started with Connect, is building a marketplace, platform, multi-vendor store, gig platform, or subscription platform, needs to pay out sellers, vendors, or providers, mentions split payments, revenue sharing, multi-party payments, or similar payment distribution concepts, provides a company URL or business description for a recommendation, builds SaaS that routes money between parties (for example, POS, booking, invoicing — not operational SaaS without payment routing), asks about onboarding or KYC for merchants, sellers, and vendors, mentions connected account Dashboard or responsibility configurations, or asks about payment flows, white-label payments, or embedded payments.

Read the [complete installed instructions](../../bundles/ca76902ad26bb30170cfa448b61cd83dadc0d20fc57be95d74df981d37d2858d/skills/connect-recommend/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $connect-recommend for <your task and constraints>.`
- Cursor or Claude Code: `/connect-recommend <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/stripe/skills/connect-recommend`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/stripe/1953b6cce7344d880a054c42b8dd21ca3e50ebd5/skills/connect-recommend`.
- Package source: `~/.cursor/plugins/cache/cursor-public/stripe/1953b6cce7344d880a054c42b8dd21ca3e50ebd5`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-db7df03a4054`.
- Skill content SHA-256: `d7537274f8200539ecfa7325f7f1f2ac2df7620cda499b6ac9cd561135a6169e`.
- Support bundle: `ca76902ad26bb30170cfa448b61cd83dadc0d20fc57be95d74df981d37d2858d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-db7df03a4054
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
