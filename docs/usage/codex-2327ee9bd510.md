# subagent-driven-development

Use when executing implementation plans with independent tasks in the current session

Read the [complete installed instructions](../../bundles/d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403/skills/subagent-driven-development/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $subagent-driven-development for <your task and constraints>.`
- Cursor or Claude Code: `/subagent-driven-development <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/superpowers/skills/subagent-driven-development`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/superpowers/skills/subagent-driven-development`.
- Package source: `~/.codex/.tmp/plugins/plugins/superpowers`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-2327ee9bd510`.
- Skill content SHA-256: `1a565b859ec7023c707896f7b2d8f555128b73d2a7a96904f734e0c509d2c34e`.
- Support bundle: `d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-2327ee9bd510
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
