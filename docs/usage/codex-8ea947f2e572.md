# gtex-eqtl-skill

Fetch GTEx single-tissue eQTL associations from one variant input by accepting rsID, GRCh37, or GRCh38 input and resolving to the required GRCh38 query for the GTEx v2 API. Use when a user wants eQTL associations returned as JSON.

Read the [complete installed instructions](../../bundles/f09fd5eb49e98c463b16454f1f0103dd0b1f8e9fa448a707c70b6a36a882042d/skills/gtex-eqtl-skill/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $gtex-eqtl-skill for <your task and constraints>.`
- Cursor or Claude Code: `/gtex-eqtl-skill <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/life-science-research/skills/gtex-eqtl-skill`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/life-science-research/skills/gtex-eqtl-skill`.
- Package source: `~/.codex/.tmp/plugins/plugins/life-science-research`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-8ea947f2e572`.
- Skill content SHA-256: `caf9ba7055f409bdad5fc9f796dc814ec1012d8e6be57ad37e3d48f343f18d9a`.
- Support bundle: `f09fd5eb49e98c463b16454f1f0103dd0b1f8e9fa448a707c70b6a36a882042d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-8ea947f2e572
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
