# sandbox-stable

Build or maintain Cloudflare Sandbox apps on the stable @cloudflare/sandbox package. Use sandbox-next for preview apps and sandbox-migrate-to-next for stable-to-preview migrations.

Read the [complete installed instructions](../../bundles/7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd/skills/sandbox-stable/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sandbox-stable for <your task and constraints>.`
- Cursor or Claude Code: `/sandbox-stable <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/cloudflare/skills/sandbox-stable`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff/skills/sandbox-stable`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff`.
- Upstream repository: https://github.com/cloudflare/skills.
- Stable archive entry: `cursor-c6e07341f4fb`.
- Skill content SHA-256: `f911f077136bfe567b087c2d1f272ae57898ecba8299c1a5bc062ae8bbdd9bf7`.
- Support bundle: `7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-c6e07341f4fb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


