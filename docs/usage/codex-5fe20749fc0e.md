# using-superpowers

Use when starting any conversation - establishes how to find and use skills, requiring Skill tool invocation before ANY response including clarifying questions

Read the [complete installed instructions](../../bundles/d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403/skills/using-superpowers/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $using-superpowers for <your task and constraints>.`
- Cursor or Claude Code: `/using-superpowers <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/superpowers/skills/using-superpowers`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/superpowers/skills/using-superpowers`.
- Package source: `~/.codex/.tmp/plugins/plugins/superpowers`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-5fe20749fc0e`.
- Skill content SHA-256: `3ed59ec4ba150b5e4596be67426a424a38f2eda6bb5b66a21a7d4ee25b25d92a`.
- Support bundle: `d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-5fe20749fc0e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
