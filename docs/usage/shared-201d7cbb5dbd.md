# figma-implement-design

Translates Figma designs into production-ready application code with 1:1 visual fidelity. Use when implementing UI code from Figma files, when user mentions "implement design", "generate code", "implement component", provides Figma URLs, or asks to build components matching Figma specs. For Figma canvas writes via `use_figma`, use `figma-use`.

Read the [complete installed instructions](../../bundles/d04627b783bef0fc3090bf81314dfff8bf8b71041866edd96e82b831e2e4a4e2/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-implement-design for <your task and constraints>.`
- Cursor or Claude Code: `/figma-implement-design <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/figma-implement-design`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/figma-implement-design`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/figma-implement-design`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-201d7cbb5dbd`.
- Skill content SHA-256: `d04627b783bef0fc3090bf81314dfff8bf8b71041866edd96e82b831e2e4a4e2`.
- Support bundle: `d04627b783bef0fc3090bf81314dfff8bf8b71041866edd96e82b831e2e4a4e2`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-201d7cbb5dbd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
