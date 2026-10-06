# update-pet

Inspect, validate, preview, repair, or update a custom pet in ChatGPT Work mode, including its name, description, or sprite sheet. Use for a pet in ChatGPT or established ChatGPT Pets context. Exclude real-world and other-app pets; clarify before invoking.

Read the [complete installed instructions](../../bundles/2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840/skills/update-pet/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $update-pet for <your task and constraints>.`
- Cursor or Claude Code: `/update-pet <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/update-pet`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840/skills/update-pet`.
- Package source: `~/.local/share/personal-ai-skills/bundles/2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-80a1701a9d0b`.
- Skill content SHA-256: `c367336ae6db0d711c8932fc8005ba31ec129bac8a32da7bd263ead2a059285f`.
- Support bundle: `2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-80a1701a9d0b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
