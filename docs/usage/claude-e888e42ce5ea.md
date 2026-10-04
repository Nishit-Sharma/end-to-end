# design-taste-frontend

Anti-slop frontend skill for landing pages, portfolios, and redesigns. The agent reads the brief, infers the right design direction, and ships interfaces that do not look templated. Real design systems when applicable, audit-first on redesigns, strict pre-flight check.

Read the [complete installed instructions](../../bundles/36f6910ab6c263cea8e3cfa6ef12bc92b03e99f1a42cb9cb9ab2720d98108fc0/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $design-taste-frontend for <your task and constraints>.`
- Cursor or Claude Code: `/design-taste-frontend <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/design-taste-frontend`.
- Resolved source: `~/.agents/skills/design-taste-frontend`.
- Package source: `~/.agents/skills/design-taste-frontend`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-e888e42ce5ea`.
- Skill content SHA-256: `36f6910ab6c263cea8e3cfa6ef12bc92b03e99f1a42cb9cb9ab2720d98108fc0`.
- Support bundle: `36f6910ab6c263cea8e3cfa6ef12bc92b03e99f1a42cb9cb9ab2720d98108fc0`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-e888e42ce5ea
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
