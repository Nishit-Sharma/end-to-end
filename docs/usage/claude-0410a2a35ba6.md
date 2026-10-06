# deepnote-notebooks

Use when reading, reviewing, inspecting, or reasoning about hosted Deepnote notebooks, blocks, inputs, SQL, Python, or notebook outputs through the Deepnote app tools.

Read the [complete installed instructions](../../bundles/4594042a5a45f515e2468515e8984fea35455cf5c7f0a642e8ad762652d3e7b4/skills/deepnote-notebooks/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $deepnote-notebooks for <your task and constraints>.`
- Cursor or Claude Code: `/deepnote-notebooks <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/deepnote-notebooks`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/deepnote/skills/deepnote-notebooks`.
- Package source: `~/.codex/.tmp/plugins/plugins/deepnote`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-0410a2a35ba6`.
- Skill content SHA-256: `3517e9b364e7a2f028e43abc4c46bd4dcb5c68675605a20d80a5333426e99871`.
- Support bundle: `4594042a5a45f515e2468515e8984fea35455cf5c7f0a642e8ad762652d3e7b4`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-0410a2a35ba6
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
