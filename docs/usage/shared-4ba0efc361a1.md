# writing-plans

Use when you have a spec or requirements for a multi-step task, before touching code

Read the [complete installed instructions](../../bundles/d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403/skills/writing-plans/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $writing-plans for <your task and constraints>.`
- Cursor or Claude Code: `/writing-plans <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/writing-plans`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/superpowers/11c74d6b/skills/writing-plans`.
- Package source: `~/.codex/plugins/cache/openai-curated/superpowers/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-4ba0efc361a1`.
- Skill content SHA-256: `3792a0431fd304f74b18c96046e94c817c3c295fbd5934923eff66be81ae23ef`.
- Support bundle: `d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-4ba0efc361a1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


