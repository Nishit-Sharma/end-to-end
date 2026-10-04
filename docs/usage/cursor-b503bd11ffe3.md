# nextjs-on-cloudflare

Build, migrate, and deploy Next.js apps on Cloudflare Workers with vinext. Use when starting a Next.js project on Cloudflare, moving an existing app to Workers, choosing between vinext and OpenNext, or setting up vinext for Workers. For setup, migration, or deployment, install vinext's upstream skills with `npx skills add cloudflare/vinext` if missing, then read and follow the applicable skill and docs.

Read the [complete installed instructions](../../bundles/7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd/skills/nextjs-on-cloudflare/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $nextjs-on-cloudflare for <your task and constraints>.`
- Cursor or Claude Code: `/nextjs-on-cloudflare <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff/skills/nextjs-on-cloudflare`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff/skills/nextjs-on-cloudflare`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff`.
- Upstream repository: https://github.com/cloudflare/skills.
- Stable archive entry: `cursor-b503bd11ffe3`.
- Skill content SHA-256: `69ae59bac1a9919abc9b0be53ed9bb58856780daa1defb7acbd41131eab5bd13`.
- Support bundle: `7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-b503bd11ffe3
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


