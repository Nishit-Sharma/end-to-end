# ngs-runtime-env

Check whether public NGS tools and packages already exist before downloading, installing, or running a sequencing pipeline.

Read the [complete installed instructions](../../bundles/fe581218acc2b9bed1e73b728970c44f06b832c88e25532fe3c7a3ce03e4d748/skills/ngs-runtime-env/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ngs-runtime-env for <your task and constraints>.`
- Cursor or Claude Code: `/ngs-runtime-env <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/ngs-analysis/skills/ngs-runtime-env`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/ngs-analysis/skills/ngs-runtime-env`.
- Package source: `~/.codex/.tmp/plugins/plugins/ngs-analysis`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-fda9c8253892`.
- Skill content SHA-256: `ed843e7a1caf1455ac9d46db7051070ae1870e73b5b8765a8a716779d007a5dd`.
- Support bundle: `fe581218acc2b9bed1e73b728970c44f06b832c88e25532fe3c7a3ce03e4d748`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-fda9c8253892
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
