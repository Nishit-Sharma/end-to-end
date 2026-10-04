# microfrontends

Guide for building, configuring, and deploying microfrontends on Vercel. Use this skill when the user mentions microfrontends, multi-zones, splitting an app across teams, independent deployments, cross-app routing, incremental migration, composing multiple frontends under one domain, microfrontends.json, @vercel/microfrontends, the microfrontends local proxy, or path-based routing between Vercel projects. Also use when the user asks about shared layouts across projects, navigation between microfrontends, fallback environments, asset prefixes, or feature flag controlled routing.

Read the [complete installed instructions](../../bundles/198f41c6eaa462dbb16c4483a859b9e6dae7ca9dfb174ee605fe762f25805e91/skills/microfrontends/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $microfrontends for <your task and constraints>.`
- Cursor or Claude Code: `/microfrontends <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874/skills/microfrontends`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874/skills/microfrontends`.
- Package source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `cursor-b418e2530ce7`.
- Skill content SHA-256: `4367b524c4042d59dee054444e65ce305f04280e3bbeb469d4f808cf986166a5`.
- Support bundle: `198f41c6eaa462dbb16c4483a859b9e6dae7ca9dfb174ee605fe762f25805e91`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-b418e2530ce7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


