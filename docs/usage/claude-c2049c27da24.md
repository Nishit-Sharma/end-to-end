# eva-skill

Submit compact EVA REST requests for species metadata and archived variant lookups. Use when a user wants concise European Variation Archive summaries

Read the [complete installed instructions](../../bundles/f09fd5eb49e98c463b16454f1f0103dd0b1f8e9fa448a707c70b6a36a882042d/skills/eva-skill/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $eva-skill for <your task and constraints>.`
- Cursor or Claude Code: `/eva-skill <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/eva-skill`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/life-science-research/skills/eva-skill`.
- Package source: `~/.codex/.tmp/plugins/plugins/life-science-research`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-c2049c27da24`.
- Skill content SHA-256: `5c7f3e61e101bb27706fd1f5202a3b6bf8a24efb574418d2e63811f7eba7a90f`.
- Support bundle: `f09fd5eb49e98c463b16454f1f0103dd0b1f8e9fa448a707c70b6a36a882042d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-c2049c27da24
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
