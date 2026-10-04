# supabase

Use when doing ANY task involving Supabase. Triggers: Supabase products (Database, Auth, Edge Functions, Realtime, Storage, Vectors, Cron, Queues); client libraries and SSR integrations (supabase-js, @supabase/ssr) in Next.js, React, SvelteKit, Astro, Remix; auth issues (login, logout, sessions, JWT, cookies, getSession, getUser, getClaims, RLS); Supabase CLI or MCP server; schema changes, migrations, security audits, Postgres extensions (pg_graphql, pg_cron, pg_vector).

Read the [complete installed instructions](../../bundles/792bdcb13b2b1f6d568dfe062f5dc19380355120d1083cf97164488b37571db2/skills/supabase/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $supabase for <your task and constraints>.`
- Cursor or Claude Code: `/supabase <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/supabase`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/supabase/skills/supabase`.
- Package source: `~/.codex/.tmp/plugins/plugins/supabase`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-95bf00904f0a`.
- Skill content SHA-256: `5d512c1ba1736611b69bb400d0eafc1e4ddbb1041bab8a6881851651322ce118`.
- Support bundle: `792bdcb13b2b1f6d568dfe062f5dc19380355120d1083cf97164488b37571db2`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-95bf00904f0a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


