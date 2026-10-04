# context-save

Save working context. Captures git state, decisions made, and remaining work so any future session can pick up without losing a beat. Use when asked to "save progress", "save state", "context save", or "save my work". Pair with /context-restore to resume later. Formerly /checkpoint — renamed because Claude Code treats /checkpoint as a native rewind alias in current environments, which was shadowing this skill. (gstack) - save progress - save state - save my work - context save

Read the [complete installed instructions](../../bundles/39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c/.gbrain/skills/gstack-context-save/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $context-save for <your task and constraints>.`
- Cursor or Claude Code: `/context-save <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/context-save__gstack-harness__.gbrain`.
- Resolved source: `~/.agents/skills/gstack/.gbrain/skills/gstack-context-save`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `shared-188cc9e05d99`.
- Skill content SHA-256: `a0e9b9a5fc2672838bda457417d18b5cb96cd855381e967ec2059c0b818b38ff`.
- Support bundle: `39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-188cc9e05d99
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
