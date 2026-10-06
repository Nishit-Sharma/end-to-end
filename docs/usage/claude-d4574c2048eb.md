# ce-noslop

Rewrite, check, or draft prose so it carries no AI writing tells, reads plainly on the first read, and keeps every source fact. Use when asked to make writing plainer or free of those tells, to check writing for them, or when drafting from supplied content. Use ce-promote for channel-specific marketing copy.

Read the [complete installed instructions](../../bundles/93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769/skills/ce-noslop/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ce-noslop for <your task and constraints>.`
- Cursor or Claude Code: `/ce-noslop <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/ce-noslop`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769/skills/ce-noslop`.
- Package source: `~/.local/share/personal-ai-skills/bundles/93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-d4574c2048eb`.
- Skill content SHA-256: `2a0513ae7642405f0c0fcbd8b50ee5ef6645db718c64b7f4d059f426a0e44abe`.
- Support bundle: `93b94dddd19f6aa684336c7ac44c916888e276a8de7529ab1858e4d529f45769`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-d4574c2048eb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
