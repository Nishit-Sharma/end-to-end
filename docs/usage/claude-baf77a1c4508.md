# circleci-cli

Operate and troubleshoot CircleCI using the CircleCI CLI. Use when users ask to authenticate CLI access, inspect pipeline/workflow/job status, validate configuration locally, rerun pipelines/jobs, trigger pipelines, or gather actionable diagnostics from CLI outputs.

Read the [complete installed instructions](../../bundles/be16434f8c7c3909632e8098495e9890099f38b6534ee7316feb089a6109cda9/skills/cli/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $circleci-cli for <your task and constraints>.`
- Cursor or Claude Code: `/circleci-cli <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/circleci-cli`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/circleci/skills/cli`.
- Package source: `~/.codex/.tmp/plugins/plugins/circleci`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-baf77a1c4508`.
- Skill content SHA-256: `0c702c80e9e32f5654f55ac4cb6b42cde1864977d761956c0f2ec643093ab046`.
- Support bundle: `be16434f8c7c3909632e8098495e9890099f38b6534ee7316feb089a6109cda9`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-baf77a1c4508
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
