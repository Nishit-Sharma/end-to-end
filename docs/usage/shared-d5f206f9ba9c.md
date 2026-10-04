# executing-plans

Use when you have a written implementation plan to execute in a separate session with review checkpoints

Read the [complete installed instructions](../../bundles/d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403/skills/executing-plans/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $executing-plans for <your task and constraints>.`
- Cursor or Claude Code: `/executing-plans <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/executing-plans__codex-cache__openai-curated__superpowers__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/superpowers/11c74d6b/skills/executing-plans`.
- Package source: `~/.codex/plugins/cache/openai-curated/superpowers/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-d5f206f9ba9c`.
- Skill content SHA-256: `1f09151ee892ca847dc5d6141ada231457d5d6b0f62ef07d06ba241a6eecf154`.
- Support bundle: `d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-d5f206f9ba9c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


