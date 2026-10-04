# next-partial-prefetching-adoption

Turn on Partial Prefetching in a Next.js app and work through the insights it surfaces. Use when the user wants to enable or adopt Partial Prefetching, flip the `partialPrefetching` flag, opt routes in with `export const prefetch = 'partial'`, audit `Link prefetch={true}` behavior, preserve existing prefetched UI with `instant()` tests, or resolve the instant-link-prefetch-partial and instant-shell-url-data insights.

Read the [complete installed instructions](../../bundles/c81058d11c901079b53a677be94df1346177eb448642e03fc695ffe1e227299a/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $next-partial-prefetching-adoption for <your task and constraints>.`
- Cursor or Claude Code: `/next-partial-prefetching-adoption <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/next-partial-prefetching-adoption`.
- Resolved source: `~/.agents/skills/next-partial-prefetching-adoption`.
- Package source: `~/.agents/skills/next-partial-prefetching-adoption`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-762b4a2ee9ba`.
- Skill content SHA-256: `c81058d11c901079b53a677be94df1346177eb448642e03fc695ffe1e227299a`.
- Support bundle: `c81058d11c901079b53a677be94df1346177eb448642e03fc695ffe1e227299a`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-762b4a2ee9ba
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
