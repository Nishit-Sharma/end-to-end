# shopify-polaris-admin-extensions

Add custom actions and blocks from your app at contextually relevant spots throughout the Shopify Admin. Admin UI Extensions also supports scaffolding new adminextensions using Shopify CLI commands.

Read the [complete installed instructions](../../bundles/f0540528e20dcac73b6f53311e28f1091fa73f760a2b686013fbc4618f8d1631/skills/shopify-polaris-admin-extensions/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $shopify-polaris-admin-extensions for <your task and constraints>.`
- Cursor or Claude Code: `/shopify-polaris-admin-extensions <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/shopify-polaris-admin-extensions`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/shopify/skills/shopify-polaris-admin-extensions`.
- Package source: `~/.codex/.tmp/plugins/plugins/shopify`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-4f2ecec5cef1`.
- Skill content SHA-256: `07066775d46222adcf20f70a4276afd838a8d47c27f9a96de068cbb110415f8a`.
- Support bundle: `f0540528e20dcac73b6f53311e28f1091fa73f760a2b686013fbc4618f8d1631`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-4f2ecec5cef1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
