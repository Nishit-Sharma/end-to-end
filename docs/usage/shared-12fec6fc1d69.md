# ship

Ship workflow: detect + merge base branch, run tests, review diff, bump VERSION, update CHANGELOG, commit, push, create PR. Use when asked to "ship", "deploy", "push to main", "create a PR", "merge and push", or "get it deployed". Proactively invoke this skill (do NOT push/PR directly) when the user says code is ready, asks about deploying, wants to push code up, or asks to create a PR. (gstack)

Read the [complete installed instructions](../../bundles/39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c/.openclaw/skills/gstack-ship/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ship for <your task and constraints>.`
- Cursor or Claude Code: `/ship <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/ship__gstack-harness__.openclaw`.
- Resolved source: `~/.agents/skills/gstack/.openclaw/skills/gstack-ship`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `shared-12fec6fc1d69`.
- Skill content SHA-256: `8a3b72291c50bc6a85d18b9e18e3cf4cbac193416afbc4ed33e26e9ad584c3aa`.
- Support bundle: `39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-12fec6fc1d69
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
