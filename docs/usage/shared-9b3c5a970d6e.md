# vercel-firewall

Vercel Firewall expert guidance — automatic DDoS mitigation, the Vercel WAF (custom rules, IP blocking, managed rulesets, rate limiting), Attack Mode, system bypass, bot management, and the `vercel firewall` CLI. Use when configuring platform-level security, responding to attacks, or staging firewall rules.

Read the [complete installed instructions](../../bundles/198f41c6eaa462dbb16c4483a859b9e6dae7ca9dfb174ee605fe762f25805e91/skills/vercel-firewall/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $vercel-firewall for <your task and constraints>.`
- Cursor or Claude Code: `/vercel-firewall <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/vercel-firewall__cursor-plugin__cache__cursor-public__vercel__11c32588786a9d49791372657433b88d49561874`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874/skills/vercel-firewall`.
- Package source: `~/.cursor/plugins/cache/cursor-public/vercel/11c32588786a9d49791372657433b88d49561874`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `shared-9b3c5a970d6e`.
- Skill content SHA-256: `14fcb4992b7f4ff4431e7b495d9c0b4028a393c940451d20e2a9c0337b7d853f`.
- Support bundle: `198f41c6eaa462dbb16c4483a859b9e6dae7ca9dfb174ee605fe762f25805e91`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-9b3c5a970d6e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


