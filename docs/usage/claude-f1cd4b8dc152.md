# wait-what

Stop. That last message did not land: re-pitch it.

Read the [complete installed instructions](../../bundles/4db77610c1f7ab3e94a0f441d382b294edf9056999f95b3cd6bd04e47da03609/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $wait-what for <your task and constraints>.`
- Cursor or Claude Code: `/wait-what <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/wait-what`.
- Resolved source: `~/.agents/skills/wait-what`.
- Package source: `~/.agents/skills/wait-what`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-f1cd4b8dc152`.
- Skill content SHA-256: `4db77610c1f7ab3e94a0f441d382b294edf9056999f95b3cd6bd04e47da03609`.
- Support bundle: `4db77610c1f7ab3e94a0f441d382b294edf9056999f95b3cd6bd04e47da03609`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-f1cd4b8dc152
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
