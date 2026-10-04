# teams-notification-triage

Triage recent Microsoft Teams activity into a priority queue or task list for the user.

Read the [complete installed instructions](../../bundles/34dc91417b870e0954d5cd774f62c51a9c5bd39fff9174f24f0388efcd0d3a81/skills/teams-notification-triage/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $teams-notification-triage for <your task and constraints>.`
- Cursor or Claude Code: `/teams-notification-triage <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/teams-notification-triage`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/teams/skills/teams-notification-triage`.
- Package source: `~/.codex/.tmp/plugins/plugins/teams`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-f3df8b18afd0`.
- Skill content SHA-256: `6cfa3660a3bd3f65aa419e2233bf3a1aa0b3b7741b594fe8216a1f367cc2e6fb`.
- Support bundle: `34dc91417b870e0954d5cd774f62c51a9c5bd39fff9174f24f0388efcd0d3a81`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-f3df8b18afd0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
