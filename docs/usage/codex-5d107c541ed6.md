# locus-to-gene-mapper-skill

Map GWAS loci to ranked candidate genes using a deterministic multi-skill chain (EFO -> GWAS -> coordinates -> Open Targets L2G/coloc -> eQTL -> burden/coding context), with reproducible tables and optional figures. Use when a user provides a trait/EFO term and/or lead variants and needs locus-to-gene prioritization for downstream biology decisions.

Read the [complete installed instructions](../../bundles/f09fd5eb49e98c463b16454f1f0103dd0b1f8e9fa448a707c70b6a36a882042d/skills/locus-to-gene-mapper-skill/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $locus-to-gene-mapper-skill for <your task and constraints>.`
- Cursor or Claude Code: `/locus-to-gene-mapper-skill <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/life-science-research/skills/locus-to-gene-mapper-skill`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/life-science-research/skills/locus-to-gene-mapper-skill`.
- Package source: `~/.codex/.tmp/plugins/plugins/life-science-research`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-5d107c541ed6`.
- Skill content SHA-256: `6c7f27ce466fc247bfa2b6442fe47ae36cbff7398aeeca225705106e325d7b83`.
- Support bundle: `f09fd5eb49e98c463b16454f1f0103dd0b1f8e9fa448a707c70b6a36a882042d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-5d107c541ed6
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
