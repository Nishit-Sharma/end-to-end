# teach

Teach the user a new skill or concept, within this workspace.

Read the [complete installed instructions](../../bundles/2ca5bc24296e3bd4046163763fe74a1c15ee15b14663d686f844ec40463d5b7f/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $teach for <your task and constraints>.`
- Cursor or Claude Code: `/teach <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/teach`.
- Resolved source: `~/.agents/skills/teach`.
- Package source: `~/.agents/skills/teach`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-92bbb75c26ea`.
- Skill content SHA-256: `2ca5bc24296e3bd4046163763fe74a1c15ee15b14663d686f844ec40463d5b7f`.
- Support bundle: `2ca5bc24296e3bd4046163763fe74a1c15ee15b14663d686f844ec40463d5b7f`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-92bbb75c26ea
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
