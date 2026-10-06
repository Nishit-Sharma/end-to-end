# ngs-scrna-seq

Route single-cell or single-nucleus RNA-seq FASTQs to public count-generation workflows and defer post-count matrix QC, annotation, clustering, and UMAP analysis to the embedded scrna-seq-qc skill.

Read the [complete installed instructions](../../bundles/fe581218acc2b9bed1e73b728970c44f06b832c88e25532fe3c7a3ce03e4d748/skills/ngs-scrna-seq/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ngs-scrna-seq for <your task and constraints>.`
- Cursor or Claude Code: `/ngs-scrna-seq <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/ngs-analysis/skills/ngs-scrna-seq`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/ngs-analysis/skills/ngs-scrna-seq`.
- Package source: `~/.codex/.tmp/plugins/plugins/ngs-analysis`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-fce82d923d64`.
- Skill content SHA-256: `a8303e91a01370ab08f5d3d87cb50b52bee12d53f7a45a9857144bc5fafb29e8`.
- Support bundle: `fe581218acc2b9bed1e73b728970c44f06b832c88e25532fe3c7a3ce03e4d748`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-fce82d923d64
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
