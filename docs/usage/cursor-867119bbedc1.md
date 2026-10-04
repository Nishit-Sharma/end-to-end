# plugin-audit

Audit vercel-plugin performance on real-world projects. Extracts tool calls from Claude Code conversation logs, tests hook matching against actual inputs, identifies pattern coverage gaps, and checks plugin cache staleness. Use when asked to audit, test, or investigate plugin skill injection on a real project.

Read the [complete installed instructions](../../bundles/198f41c6eaa462dbb16c4483a859b9e6dae7ca9dfb174ee605fe762f25805e91/.claude/skills/plugin-audit/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $plugin-audit for <your task and constraints>.`
- Cursor or Claude Code: `/plugin-audit <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874/.claude/skills/plugin-audit`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874/.claude/skills/plugin-audit`.
- Package source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `cursor-867119bbedc1`.
- Skill content SHA-256: `862b6c4cfaf094dd5bcabc77f5262285cf31976c16ccb6061fdea6fd76d53cdc`.
- Support bundle: `198f41c6eaa462dbb16c4483a859b9e6dae7ca9dfb174ee605fe762f25805e91`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-867119bbedc1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


