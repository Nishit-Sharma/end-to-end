# gstack-upgrade

Upgrade gstack to the latest version. Detects global vs vendored install, runs the upgrade, and shows what's new. Use when asked to "upgrade gstack", "update gstack", or "get latest version". Voice triggers (speech-to-text aliases): "upgrade the tools", "update the tools", "gee stack upgrade", "g stack upgrade".

Read the [complete installed instructions](../../bundles/882c245b3b0ade479db961a68a9cb32e08146256933c516f63a914749f93c668/.cursor/skills/gstack-upgrade/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $gstack-upgrade for <your task and constraints>.`
- Cursor or Claude Code: `/gstack-upgrade <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/gstack/.cursor/skills/gstack-upgrade`.
- Resolved source: `~/.agents/skills/gstack/.cursor/skills/gstack-upgrade`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `shared-8a1839ec9c45`.
- Skill content SHA-256: `2b1e33e4318a516cc231befa2c7034e92fa0b005f617c87fc6ffeeafcb7ac35f`.
- Support bundle: `882c245b3b0ade479db961a68a9cb32e08146256933c516f63a914749f93c668`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-8a1839ec9c45
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


