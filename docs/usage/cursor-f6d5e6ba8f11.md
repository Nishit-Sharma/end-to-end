# Make Bot UI

Use when building a custom UI (page, dashboard, buttons) that should wake a Grok Bot over a webhook, when the user must provide a webhook sender key, or when exposing that UI on Tailscale.

Read the [complete installed instructions](../../bundles/ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4/skills/make-bot-ui/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $Make Bot UI for <your task and constraints>.`
- Cursor or Claude Code: `/Make Bot UI <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/pstack/skills/make-bot-ui`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/pstack/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/make-bot-ui`.
- Package source: `~/.cursor/plugins/cache/cursor-public/pstack/e5a8186d7b43be8d6ac4452440fbead5f1a51c70`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-f6d5e6ba8f11`.
- Skill content SHA-256: `44bf52206b027749dc5a3a0a86f3a7787b0ad8ff241f029f92d144a11103a003`.
- Support bundle: `ceaeab6dc92b5c6c1a5460ee3b0bb4817cb120215af45d6ca45de7c7be3f36d4`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-f6d5e6ba8f11
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
