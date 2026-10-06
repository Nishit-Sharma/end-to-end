# biobankjapan-phewas-skill

Fetch compact BioBank Japan PheWAS summaries for single variants by accepting rsID, GRCh38, or GRCh37 input and resolving to the required GRCh37 query. Use when a user wants concise BBJ association results for one variant

Read the [complete installed instructions](../../bundles/f09fd5eb49e98c463b16454f1f0103dd0b1f8e9fa448a707c70b6a36a882042d/skills/biobankjapan-phewas-skill/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $biobankjapan-phewas-skill for <your task and constraints>.`
- Cursor or Claude Code: `/biobankjapan-phewas-skill <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/biobankjapan-phewas-skill`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/life-science-research/skills/biobankjapan-phewas-skill`.
- Package source: `~/.codex/.tmp/plugins/plugins/life-science-research`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-ae228b442e46`.
- Skill content SHA-256: `bb2e4b63969dd83eb84549d5ad40dc5df25a213b6659e5248c14704beb493a6c`.
- Support bundle: `f09fd5eb49e98c463b16454f1f0103dd0b1f8e9fa448a707c70b6a36a882042d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-ae228b442e46
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
