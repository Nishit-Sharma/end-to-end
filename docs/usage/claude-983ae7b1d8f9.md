# next-cache-components-adoption

Turn on Cache Components in a Next.js app and resolve the blocking routes it surfaces. Use when the user wants to enable, adopt, or migrate to Cache Components, flip the `cacheComponents` flag, work through a flood of blocking-prerender / instant validation errors, run the `cache-components-instant-false` codemod, or decide between opting routes out with `export const instant = false` and fixing them in place.

Read the [complete installed instructions](../../bundles/2c39354206ee054a9e3be1f5e44f5d1f561b46236b9bdfd5da47c003bcb99f99/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $next-cache-components-adoption for <your task and constraints>.`
- Cursor or Claude Code: `/next-cache-components-adoption <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/next-cache-components-adoption`.
- Resolved source: `~/.codex/skills/next-cache-components-adoption`.
- Package source: `~/.codex/skills/next-cache-components-adoption`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-983ae7b1d8f9`.
- Skill content SHA-256: `2c39354206ee054a9e3be1f5e44f5d1f561b46236b9bdfd5da47c003bcb99f99`.
- Support bundle: `2c39354206ee054a9e3be1f5e44f5d1f561b46236b9bdfd5da47c003bcb99f99`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-983ae7b1d8f9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
