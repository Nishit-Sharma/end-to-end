# cdn-caching

Debug Vercel CDN caching — cache hit rate, stale content, revalidation behavior, ISR + PPR, per-request cache reasons (cacheReason), and costs.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/skills/cdn-caching/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $cdn-caching for <your task and constraints>.`
- Cursor or Claude Code: `/cdn-caching <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/plugins/cache/vercel/vercel-plugin/4f867228f69a/skills/cdn-caching`.
- Resolved source: `~/.claude/plugins/cache/vercel/vercel-plugin/4f867228f69a/skills/cdn-caching`.
- Package source: `~/.claude/plugins/cache/vercel/vercel-plugin/4f867228f69a`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `claude-9d9b929804fc`.
- Skill content SHA-256: `3544a3065a6facb65889ef71e3ea32af171dd2f019efe96eb21d97f91de4dd9e`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-9d9b929804fc
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
