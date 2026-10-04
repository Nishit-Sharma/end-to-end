# dispatching-parallel-agents

Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies

Read the [complete installed instructions](../../bundles/d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403/skills/dispatching-parallel-agents/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $dispatching-parallel-agents for <your task and constraints>.`
- Cursor or Claude Code: `/dispatching-parallel-agents <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/plugins/cache/openai-curated/superpowers/11c74d6b/skills/dispatching-parallel-agents`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/superpowers/11c74d6b/skills/dispatching-parallel-agents`.
- Package source: `~/.codex/plugins/cache/openai-curated/superpowers/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-a3fcfcf156bd`.
- Skill content SHA-256: `f26be09bd04fcf343419ea51b43d46e0acf606467566f06b4ab7eeb38d9fd5fd`.
- Support bundle: `d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-a3fcfcf156bd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


