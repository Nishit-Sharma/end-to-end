# base44-troubleshooter

Troubleshoot production issues using backend function logs. Use when investigating app errors, debugging function calls, or diagnosing production problems in Base44 apps.

Read the [complete installed instructions](../../bundles/b65eb673c373b247fdfc1455ebbe042001f8bcdafdf062f8169ebc15c124e8c5/skills/base44-troubleshooter/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $base44-troubleshooter for <your task and constraints>.`
- Cursor or Claude Code: `/base44-troubleshooter <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/base44-troubleshooter`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/base44/skills/base44-troubleshooter`.
- Package source: `~/.codex/.tmp/plugins/plugins/base44`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-11fe7d7ffead`.
- Skill content SHA-256: `0a76c9155a711754ee0c75c3f6088ea4ccbf33101aa903fd2fb206e8994f5526`.
- Support bundle: `b65eb673c373b247fdfc1455ebbe042001f8bcdafdf062f8169ebc15c124e8c5`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-11fe7d7ffead
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
