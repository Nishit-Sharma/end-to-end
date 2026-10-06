# hex

Search Hex projects and ask Hex Threads questions. Use when the user explicitly references Hex, Hex projects, Hex dashboards, Hex data apps, Hex Threads, or asks to search an existing Hex workspace asset.

Read the [complete installed instructions](../../bundles/0d663876426d0f80777ea7d90c441bd96f74ed84ca7c7b4e0d348d86954e6896/skills/hex/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $hex for <your task and constraints>.`
- Cursor or Claude Code: `/hex <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/hex/skills/hex`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/hex/skills/hex`.
- Package source: `~/.codex/.tmp/plugins/plugins/hex`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-f140245bf77c`.
- Skill content SHA-256: `bfe599fc8682388369e82bcaaab0e250569c4f1a4dcde9ddaf12c51ef0f71da0`.
- Support bundle: `0d663876426d0f80777ea7d90c441bd96f74ed84ca7c7b4e0d348d86954e6896`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-f140245bf77c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
