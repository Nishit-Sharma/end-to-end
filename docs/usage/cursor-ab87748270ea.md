# cloudflare-one

Design, configure, troubleshoot, or review Cloudflare One Zero Trust and SASE deployments. Use cloudflare-one-migrations for migration planning from other vendors.

Read the [complete installed instructions](../../bundles/7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd/skills/cloudflare-one/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $cloudflare-one for <your task and constraints>.`
- Cursor or Claude Code: `/cloudflare-one <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/cloudflare/skills/cloudflare-one`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff/skills/cloudflare-one`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cloudflare/41e0d19858946d18af9ee2c2feebbe2e11d829ff`.
- Upstream repository: https://github.com/cloudflare/skills.
- Stable archive entry: `cursor-ab87748270ea`.
- Skill content SHA-256: `a40f837f3d889d8708000f05289224adfe547b58851e46a22eedf3e7642fdb1d`.
- Support bundle: `7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-ab87748270ea
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
