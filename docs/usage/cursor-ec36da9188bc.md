# access-protected-vercel-deployment

Access and test Vercel deployments protected by Vercel Authentication, SSO, or Deployment Protection. Use when curl, agent-browser, Playwright, or another automated request reaches a Vercel login or protection page; when a protected preview or production URL returns 401 or 403; when TRUSTED_SOURCES_ENVIRONMENT_MISMATCH appears; or when choosing between `vercel curl` and the `x-vercel-trusted-oidc-idp-token` header.

Read the [complete installed instructions](../../bundles/198f41c6eaa462dbb16c4483a859b9e6dae7ca9dfb174ee605fe762f25805e91/skills/access-protected-vercel-deployment/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $access-protected-vercel-deployment for <your task and constraints>.`
- Cursor or Claude Code: `/access-protected-vercel-deployment <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874/skills/access-protected-vercel-deployment`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874/skills/access-protected-vercel-deployment`.
- Package source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `cursor-ec36da9188bc`.
- Skill content SHA-256: `128ceefb9fa092007d7807b43ce80836f243fc824975411187c67d4a68b04ad9`.
- Support bundle: `198f41c6eaa462dbb16c4483a859b9e6dae7ca9dfb174ee605fe762f25805e91`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-ec36da9188bc
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


