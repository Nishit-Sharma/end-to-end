# circleci-config

Optimize CircleCI configuration for speed, reliability, and maintainability. Use when users ask to improve `.circleci/config.yml`, reduce CI runtime, tune caching/workspaces/parallelism, remove pipeline waste, or fix flaky pipeline behavior caused by configuration choices.

Read the [complete installed instructions](../../bundles/be16434f8c7c3909632e8098495e9890099f38b6534ee7316feb089a6109cda9/skills/config/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $circleci-config for <your task and constraints>.`
- Cursor or Claude Code: `/circleci-config <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/circleci-config`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/circleci/skills/config`.
- Package source: `~/.codex/.tmp/plugins/plugins/circleci`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-16cdf3367c55`.
- Skill content SHA-256: `84bc17e90c038ccf55e7cc132bbc459a53228d5606e87f9b2d477210a7466aac`.
- Support bundle: `be16434f8c7c3909632e8098495e9890099f38b6534ee7316feb089a6109cda9`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-16cdf3367c55
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
