# dispatching-parallel-agents

Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies

Read the [complete installed instructions](../../bundles/d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403/skills/dispatching-parallel-agents/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $dispatching-parallel-agents for <your task and constraints>.`
- Cursor or Claude Code: `/dispatching-parallel-agents <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/superpowers/skills/dispatching-parallel-agents`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/superpowers/skills/dispatching-parallel-agents`.
- Package source: `~/.codex/.tmp/plugins/plugins/superpowers`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-1cdc2b5a7dd0`.
- Skill content SHA-256: `f26be09bd04fcf343419ea51b43d46e0acf606467566f06b4ab7eeb38d9fd5fd`.
- Support bundle: `d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-1cdc2b5a7dd0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
