# ngs-fastq-qc

Validate FASTQ inputs, run local FastQC/MultiQC QC, interpret QC signals, and optionally execute fastp or Cutadapt trimming branches without overwriting raw reads.

Read the [complete installed instructions](../../bundles/fe581218acc2b9bed1e73b728970c44f06b832c88e25532fe3c7a3ce03e4d748/skills/ngs-fastq-qc/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ngs-fastq-qc for <your task and constraints>.`
- Cursor or Claude Code: `/ngs-fastq-qc <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/ngs-fastq-qc`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/ngs-analysis/skills/ngs-fastq-qc`.
- Package source: `~/.codex/.tmp/plugins/plugins/ngs-analysis`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-6ffa267f16b8`.
- Skill content SHA-256: `008be82e8244d655523ea964b548352afd5a205178f96589737cbdfc6c26f19a`.
- Support bundle: `fe581218acc2b9bed1e73b728970c44f06b832c88e25532fe3c7a3ce03e4d748`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-6ffa267f16b8
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
