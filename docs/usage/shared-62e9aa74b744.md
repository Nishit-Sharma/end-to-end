# replayio

Use when you need to record or inspect an agent browser run in Replay, test a local app with the host agent browser using Replay Chromium, or use the Replay MCP server for deeper debugging of an uploaded recording.

Read the [complete installed instructions](../../bundles/aa1aa68552799e5e13c2d093063241b51abb18ddda9bfd6f06f75e17e98bb70e/skills/replayio/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $replayio for <your task and constraints>.`
- Cursor or Claude Code: `/replayio <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/replayio`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/replayio/skills/replayio`.
- Package source: `~/.codex/.tmp/plugins/plugins/replayio`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-62e9aa74b744`.
- Skill content SHA-256: `ee9df01095b9962eaaff400c1d3c4e677f7498314e801777d5ebfb0ac4990c31`.
- Support bundle: `aa1aa68552799e5e13c2d093063241b51abb18ddda9bfd6f06f75e17e98bb70e`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-62e9aa74b744
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
