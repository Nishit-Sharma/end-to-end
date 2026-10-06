# rivet-sdk

Use when using Rivet SDK.

Read the [complete installed instructions](../../bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/rivet-sdk/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $rivet-sdk for <your task and constraints>.`
- Cursor or Claude Code: `/rivet-sdk <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/zoom/skills/rivet-sdk`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/zoom/skills/rivet-sdk`.
- Package source: `~/.codex/.tmp/plugins/plugins/zoom`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-9c8a0d04c56b`.
- Skill content SHA-256: `2bd2fe28ce67b936941db260417331767285d088f350bd3cef6f712aeaea0fab`.
- Support bundle: `04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-9c8a0d04c56b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
