# plan-zoom-integration

Use when planning Zoom integrations.

Read the [complete installed instructions](../../bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/plan-zoom-integration/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $plan-zoom-integration for <your task and constraints>.`
- Cursor or Claude Code: `/plan-zoom-integration <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/plan-zoom-integration`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/plan-zoom-integration`.
- Package source: `~/.local/share/personal-ai-skills/bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-23f82fb06adf`.
- Skill content SHA-256: `6b3d8a6c70f6da79d08fbd9ad89e16efe0d253df54358c5ee93e461f5f5765f3`.
- Support bundle: `04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-23f82fb06adf
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
