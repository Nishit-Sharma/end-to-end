# circleci-builds

Diagnose and fix failing CircleCI builds quickly and safely. Use when users ask to investigate failed CircleCI jobs, triage flaky pipelines, identify root causes from logs, and implement minimal fixes in configuration, test setup, or build-related code paths.

Read the [complete installed instructions](../../bundles/be16434f8c7c3909632e8098495e9890099f38b6534ee7316feb089a6109cda9/skills/builds/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $circleci-builds for <your task and constraints>.`
- Cursor or Claude Code: `/circleci-builds <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/circleci/skills/builds`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/circleci/skills/builds`.
- Package source: `~/.codex/.tmp/plugins/plugins/circleci`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-932cadb01ae9`.
- Skill content SHA-256: `e3e23cecde0ed5ace26baa9556c740f6abee89c7f7baf514027e6d5d2d5f13c3`.
- Support bundle: `be16434f8c7c3909632e8098495e9890099f38b6534ee7316feb089a6109cda9`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-932cadb01ae9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
