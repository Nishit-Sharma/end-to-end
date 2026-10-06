# deepnote-data-execution

Use when running Deepnote notebooks, inspecting notebook inputs, reviewing integration references and cached table structure, listing run history, or interpreting run status and snapshot outputs through the Deepnote app tools.

Read the [complete installed instructions](../../bundles/4594042a5a45f515e2468515e8984fea35455cf5c7f0a642e8ad762652d3e7b4/skills/deepnote-data-execution/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $deepnote-data-execution for <your task and constraints>.`
- Cursor or Claude Code: `/deepnote-data-execution <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/deepnote-data-execution`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/deepnote/skills/deepnote-data-execution`.
- Package source: `~/.codex/.tmp/plugins/plugins/deepnote`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-63b6444edac2`.
- Skill content SHA-256: `af4ab6b584b1a5a42a09ca3b96e0b3c15f991758b7098e352fb8fd06a6338536`.
- Support bundle: `4594042a5a45f515e2468515e8984fea35455cf5c7f0a642e8ad762652d3e7b4`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-63b6444edac2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
