# start

Use when starting Zoom work.

Read the [complete installed instructions](../../bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/start/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $start for <your task and constraints>.`
- Cursor or Claude Code: `/start <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/zoom/skills/start`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/zoom/skills/start`.
- Package source: `~/.codex/.tmp/plugins/plugins/zoom`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-9d7b12b54c9c`.
- Skill content SHA-256: `24f19a42253237104cdc1e9128b2fdd28efc7d323b7e4995ee4a12a6325854c0`.
- Support bundle: `04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-9d7b12b54c9c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
