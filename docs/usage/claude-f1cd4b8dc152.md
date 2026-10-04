# wait-what

Stop. That last message did not land: re-pitch it.

Read the [complete installed instructions](../../bundles/75495c085b5354bc33a89b9de641ae4bf9e8c6030abbb3684ad27c8a561545f8/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $wait-what for <your task and constraints>.`
- Cursor or Claude Code: `/wait-what <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/wait-what`.
- Resolved source: `~/.agents/skills/wait-what`.
- Package source: `~/.agents/skills/wait-what`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-f1cd4b8dc152`.
- Skill content SHA-256: `75495c085b5354bc33a89b9de641ae4bf9e8c6030abbb3684ad27c8a561545f8`.
- Support bundle: `75495c085b5354bc33a89b9de641ae4bf9e8c6030abbb3684ad27c8a561545f8`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-f1cd4b8dc152
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
