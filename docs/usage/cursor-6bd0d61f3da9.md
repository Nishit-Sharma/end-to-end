# marketplace

Vercel Marketplace expert guidance — discovering, installing, and managing third-party integrations via the `vercel integration` CLI. Use when building any app that needs an external capability without a dedicated skill — commerce (stores, storefronts, selling products), payments (checkout, subscriptions, billing), observability/monitoring, messaging/email, search, or CMS — or when discovering, installing, or managing integrations.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/skills/marketplace/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $marketplace for <your task and constraints>.`
- Cursor or Claude Code: `/marketplace <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/marketplace`.
- Resolved source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/marketplace`.
- Package source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-6bd0d61f3da9`.
- Skill content SHA-256: `d19bee1cc5c8b3f309ba6552cbb068e32e62cd91aec926514c77f057b8165043`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-6bd0d61f3da9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
