# review-bugbot

Review code changes with Bugbot subagent.

Read the [complete installed instructions](../../bundles/917094204ab528662f1f3f663f7d6bb4602936d005df44e797d234e2b03efdcd/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $review-bugbot for <your task and constraints>.`
- Cursor or Claude Code: `/review-bugbot <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/skills-cursor/review-bugbot`.
- Resolved source: `~/.cursor/skills-cursor/review-bugbot`.
- Package source: `~/.cursor/skills-cursor/review-bugbot`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-5e3a65a15ac6`.
- Skill content SHA-256: `917094204ab528662f1f3f663f7d6bb4602936d005df44e797d234e2b03efdcd`.
- Support bundle: `917094204ab528662f1f3f663f7d6bb4602936d005df44e797d234e2b03efdcd`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-5e3a65a15ac6
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
