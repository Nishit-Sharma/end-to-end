# efo-ontology-skill

Submit compact EFO OLS4 requests for search, term lookup, children, and descendants. Use when a user wants concise EFO resolution or ontology-expansion summaries

Read the [complete installed instructions](../../bundles/f09fd5eb49e98c463b16454f1f0103dd0b1f8e9fa448a707c70b6a36a882042d/skills/efo-ontology-skill/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $efo-ontology-skill for <your task and constraints>.`
- Cursor or Claude Code: `/efo-ontology-skill <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/efo-ontology-skill`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/life-science-research/skills/efo-ontology-skill`.
- Package source: `~/.codex/.tmp/plugins/plugins/life-science-research`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-ee1d8087f425`.
- Skill content SHA-256: `02b9997869581ed509d9995134a449696da4622d33bfa09414186141670df105`.
- Support bundle: `f09fd5eb49e98c463b16454f1f0103dd0b1f8e9fa448a707c70b6a36a882042d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-ee1d8087f425
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
