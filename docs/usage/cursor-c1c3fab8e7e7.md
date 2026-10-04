# agents-sdk

Build, debug, or review Cloudflare Agents SDK applications using the agents package.

Read the [complete installed instructions](../../bundles/7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd/skills/agents-sdk/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $agents-sdk for <your task and constraints>.`
- Cursor or Claude Code: `/agents-sdk <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/cloudflare/skills/agents-sdk`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff/skills/agents-sdk`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff`.
- Upstream repository: https://github.com/cloudflare/skills.
- Stable archive entry: `cursor-c1c3fab8e7e7`.
- Skill content SHA-256: `39d016ba25d4bb10b0f84f3e21fe8fbe191a4b79865c0a7ed9df335d56183a53`.
- Support bundle: `7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-c1c3fab8e7e7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


