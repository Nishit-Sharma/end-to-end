# next-upgrade

Upgrade Next.js to the latest version following official migration guides and codemods

Read the [complete installed instructions](../../bundles/198f41c6eaa462dbb16c4483a859b9e6dae7ca9dfb174ee605fe762f25805e91/skills/next-upgrade/upstream/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $next-upgrade for <your task and constraints>.`
- Cursor or Claude Code: `/next-upgrade <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874/skills/next-upgrade/upstream`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874/skills/next-upgrade/upstream`.
- Package source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `cursor-ad7a27ad0653`.
- Skill content SHA-256: `0e0aa6670d13d1f6370e05c6a8f5434e4916e233c619312a4a844ce499b30d1c`.
- Support bundle: `198f41c6eaa462dbb16c4483a859b9e6dae7ca9dfb174ee605fe762f25805e91`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-ad7a27ad0653
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


