# shopify-customer

The Customer Account API allows customers to access their own data including orders, payment methods, and addresses.

Read the [complete installed instructions](../../bundles/f0540528e20dcac73b6f53311e28f1091fa73f760a2b686013fbc4618f8d1631/skills/shopify-customer/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $shopify-customer for <your task and constraints>.`
- Cursor or Claude Code: `/shopify-customer <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/shopify-customer`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/shopify/skills/shopify-customer`.
- Package source: `~/.codex/.tmp/plugins/plugins/shopify`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-a4f6ea8a1fa4`.
- Skill content SHA-256: `48a7a2cc0795aa9490905eb790ca8ed7b698f1b92053ec826410176579ef4152`.
- Support bundle: `f0540528e20dcac73b6f53311e28f1091fa73f760a2b686013fbc4618f8d1631`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-a4f6ea8a1fa4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
