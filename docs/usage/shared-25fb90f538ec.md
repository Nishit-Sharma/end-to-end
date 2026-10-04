# ios-clean

Remove the DebugBridge SPM package and all #if DEBUG wiring from an iOS app. (gstack)

Read the [complete installed instructions](../../bundles/882c245b3b0ade479db961a68a9cb32e08146256933c516f63a914749f93c668/ios-clean/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ios-clean for <your task and constraints>.`
- Cursor or Claude Code: `/ios-clean <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/gstack/ios-clean`.
- Resolved source: `~/.agents/skills/gstack/ios-clean`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `shared-25fb90f538ec`.
- Skill content SHA-256: `4e6dacca335ecc536923a9f7402bbcd25face00c1673f33e022642bc2bf67658`.
- Support bundle: `882c245b3b0ade479db961a68a9cb32e08146256933c516f63a914749f93c668`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-25fb90f538ec
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
