# sandbox-next

Build or maintain Cloudflare Sandbox apps on @cloudflare/sandbox@next (SDK 1.0 preview). Use sandbox-migrate-to-next when porting a stable app.

Read the [complete installed instructions](../../bundles/7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd/skills/sandbox-next/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sandbox-next for <your task and constraints>.`
- Cursor or Claude Code: `/sandbox-next <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff/skills/sandbox-next`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff/skills/sandbox-next`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff`.
- Upstream repository: https://github.com/cloudflare/skills.
- Stable archive entry: `cursor-c73d62c40d82`.
- Skill content SHA-256: `0430214ecc65f355b2ee0e20083a1fb5d6dad7e40332fa23dc411db9d3c7440f`.
- Support bundle: `7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-c73d62c40d82
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


