# guidance-tracker

Track management guidance accuracy over time for a given company

Read the [complete installed instructions](../../bundles/06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c/skills/guidance-tracker/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $guidance-tracker for <your task and constraints>.`
- Cursor or Claude Code: `/guidance-tracker <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/guidance-tracker`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/daloopa/skills/guidance-tracker`.
- Package source: `~/.codex/.tmp/plugins/plugins/daloopa`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-4bd34cd9e4b7`.
- Skill content SHA-256: `a92736cb24426dfb75e168feb24044a42c64db5543971f460a3ebec2cc15ae2e`.
- Support bundle: `06bb531e656bbeab9dd86d30dc1bc50e318efeef3a4bede947e380bb1249097c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-4bd34cd9e4b7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
