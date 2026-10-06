# scrna-seq-qc

Process, quality-control, annotate, and visualize single-cell or single-nucleus RNA-seq datasets across tissues and species. Use when Codex needs to build, adapt, or review a general scRNA-seq QC pipeline; choose dataset-appropriate cell-level filters from QC distributions; run required scDblFinder-based doublet and ambient-RNA filtering; annotate cells with matched references or marker-based fallbacks; or generate global and per-group UMAP visualizations for large scRNA-seq datasets.

Read the [complete installed instructions](../../bundles/fe581218acc2b9bed1e73b728970c44f06b832c88e25532fe3c7a3ce03e4d748/skills/scrna-seq-qc/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $scrna-seq-qc for <your task and constraints>.`
- Cursor or Claude Code: `/scrna-seq-qc <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/ngs-analysis/skills/scrna-seq-qc`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/ngs-analysis/skills/scrna-seq-qc`.
- Package source: `~/.codex/.tmp/plugins/plugins/ngs-analysis`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-e30fb83520cd`.
- Skill content SHA-256: `742dded820a97ad243808e7b34888a3260c37cb758cd0cf9a10f5962b0631e35`.
- Support bundle: `fe581218acc2b9bed1e73b728970c44f06b832c88e25532fe3c7a3ce03e4d748`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-e30fb83520cd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
