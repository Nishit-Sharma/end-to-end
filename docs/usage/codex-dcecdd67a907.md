# sites-preview-troubleshooting

Diagnose and recover failed supervised sites-preview sessions after sites-building. Applies only to the managed-linux execution profile, not portable previews.

Read the [complete installed instructions](../../bundles/3ed0ac7286b39bdeb7544c69a7e45e8c44e756c9d5b3c074c8be0e8f5e4364ab/skills/sites-preview-troubleshooting/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sites-preview-troubleshooting for <your task and constraints>.`
- Cursor or Claude Code: `/sites-preview-troubleshooting <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/plugins/cache/openai-curated-remote/sites/0.1.75/skills/sites-preview-troubleshooting`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/sites/0.1.75/skills/sites-preview-troubleshooting`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/sites/0.1.75`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-dcecdd67a907`.
- Skill content SHA-256: `8292ae5d123b3896e7575cbf85dcd4cc0060c253f3d2c94c93c4de557038fd03`.
- Support bundle: `3ed0ac7286b39bdeb7544c69a7e45e8c44e756c9d5b3c074c8be0e8f5e4364ab`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-dcecdd67a907
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
