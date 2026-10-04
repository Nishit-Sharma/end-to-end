# writing-skills

Use when creating new skills, editing existing skills, or verifying skills work before deployment

Read the [complete installed instructions](../../bundles/d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403/skills/writing-skills/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $writing-skills for <your task and constraints>.`
- Cursor or Claude Code: `/writing-skills <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/writing-skills__codex-cache__openai-curated__superpowers__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/superpowers/11c74d6b/skills/writing-skills`.
- Package source: `~/.codex/plugins/cache/openai-curated/superpowers/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-9b960bb80c91`.
- Skill content SHA-256: `809337a95766be765e182f1c56dc43e81ebdda1f5f495c914d712b7ca3e7ff10`.
- Support bundle: `d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-9b960bb80c91
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
