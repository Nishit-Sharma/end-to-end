# autopilot

Keep a PR merge-ready by triaging comments, resolving clear conflicts, and fixing CI in a loop.

Read the [complete installed instructions](../../bundles/7d080611732075335a014fc51de675c446b6887db776b370376c78fd1f373c9e/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $autopilot for <your task and constraints>.`
- Cursor or Claude Code: `/autopilot <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/autopilot`.
- Resolved source: `~/.cursor/skills-cursor/autopilot`.
- Package source: `~/.cursor/skills-cursor/autopilot`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-300712f39bfd`.
- Skill content SHA-256: `7d080611732075335a014fc51de675c446b6887db776b370376c78fd1f373c9e`.
- Support bundle: `7d080611732075335a014fc51de675c446b6887db776b370376c78fd1f373c9e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-300712f39bfd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
