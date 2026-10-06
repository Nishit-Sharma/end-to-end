# complete-link-purchase

Buys something on a merchant site with a Link wallet by asking the user to authorize a one-time virtual card, then retrieving the credential and entering it at checkout. Use when the user asks to buy something, pay for something, check out, or use their Link wallet on a merchant site.

Read the [complete installed instructions](../../bundles/21a11b3a90d5a21908f21be6da275495a817275e6cf389835f7b6848643d8490/skills/complete-link-purchase/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $complete-link-purchase for <your task and constraints>.`
- Cursor or Claude Code: `/complete-link-purchase <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/link/d0b502744a798f7fb8c1835532464193f5034d4c/skills/complete-link-purchase`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/link/d0b502744a798f7fb8c1835532464193f5034d4c/skills/complete-link-purchase`.
- Package source: `~/.cursor/plugins/cache/cursor-public/link/d0b502744a798f7fb8c1835532464193f5034d4c`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-92a01f39bc98`.
- Skill content SHA-256: `f9521fe658dd7d4dcdb26f65625128abfe8c5d78738d148745d266f7e995b070`.
- Support bundle: `21a11b3a90d5a21908f21be6da275495a817275e6cf389835f7b6848643d8490`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-92a01f39bc98
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
