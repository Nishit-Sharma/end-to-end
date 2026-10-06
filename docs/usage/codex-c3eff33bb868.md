# magicpath

Use when the user mentions MagicPath, designs, UI components, themes, canvas selections, or repo-to-canvas UI work; run magicpath-ai to search, inspect, install, or author components.

Read the [complete installed instructions](../../bundles/b1380b6364ca13a97b148bb775e508ad6570be5cd113f131601c18a0f5558868/skills/magicpath/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $magicpath for <your task and constraints>.`
- Cursor or Claude Code: `/magicpath <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/magicpath/skills/magicpath`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/magicpath/skills/magicpath`.
- Package source: `~/.codex/.tmp/plugins/plugins/magicpath`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-c3eff33bb868`.
- Skill content SHA-256: `9aa429f2591b18c631e28db02ce230de0a41c9ddd3a7bfdddc4097138d4550e7`.
- Support bundle: `b1380b6364ca13a97b148bb775e508ad6570be5cd113f131601c18a0f5558868`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-c3eff33bb868
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
