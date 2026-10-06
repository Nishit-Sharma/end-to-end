# teams-reply-drafting

Draft Microsoft Teams replies from available context. Use when the user wants help finding messages that likely need a response and preparing reply drafts.

Read the [complete installed instructions](../../bundles/34dc91417b870e0954d5cd774f62c51a9c5bd39fff9174f24f0388efcd0d3a81/skills/teams-reply-drafting/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $teams-reply-drafting for <your task and constraints>.`
- Cursor or Claude Code: `/teams-reply-drafting <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/teams-reply-drafting`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/teams/skills/teams-reply-drafting`.
- Package source: `~/.codex/.tmp/plugins/plugins/teams`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-560a4d1c3c5e`.
- Skill content SHA-256: `77099bc0fdfd329b6128d3b5a33bac1a8e485eef363a19a6768d4def1675bc7e`.
- Support bundle: `34dc91417b870e0954d5cd774f62c51a9c5bd39fff9174f24f0388efcd0d3a81`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-560a4d1c3c5e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
