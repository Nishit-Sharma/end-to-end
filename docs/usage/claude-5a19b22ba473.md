# next-partial-prefetching-adoption

Turn on Partial Prefetching in a Next.js app and work through the insights it surfaces. Use when the user wants to enable or adopt Partial Prefetching, flip the `partialPrefetching` flag, opt routes in with `export const prefetch = 'partial'`, audit `Link prefetch={true}` behavior, preserve existing prefetched UI with `instant()` tests, or resolve the instant-link-prefetch-partial and instant-shell-url-data insights.

Read the [complete installed instructions](../../bundles/f6c2ed779705355947e83a46ece159cc017473c132eb54efadb498f88644a692/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $next-partial-prefetching-adoption for <your task and constraints>.`
- Cursor or Claude Code: `/next-partial-prefetching-adoption <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/next-partial-prefetching-adoption`.
- Resolved source: `~/.agents/skills/next-partial-prefetching-adoption`.
- Package source: `~/.agents/skills/next-partial-prefetching-adoption`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-5a19b22ba473`.
- Skill content SHA-256: `f6c2ed779705355947e83a46ece159cc017473c132eb54efadb498f88644a692`.
- Support bundle: `f6c2ed779705355947e83a46ece159cc017473c132eb54efadb498f88644a692`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-5a19b22ba473
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
