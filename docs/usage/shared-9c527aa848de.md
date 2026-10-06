# vercel-cli

Vercel CLI expert guidance. Use when deploying, managing environment variables, linking projects, viewing logs, querying metrics, managing domains, managing feature flags with vercel flags, or interacting with the Vercel platform from the command line.

Read the [complete installed instructions](../../bundles/bb76de8f18ec04154d93708bb51882df3b77c3f2f6bb90495cb0a5e4082651ba/skills/vercel-cli/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $vercel-cli for <your task and constraints>.`
- Cursor or Claude Code: `/vercel-cli <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/vercel-cli__cursor-plugin__cache__cursor-public__vercel__11c32588786a9d49791372657433b88d49561874`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7/skills/vercel-cli`.
- Package source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `shared-9c527aa848de`.
- Skill content SHA-256: `4452e2731a289815fd570419ca8df0a45164e5752c999e8c4e5aa5a441919c70`.
- Support bundle: `bb76de8f18ec04154d93708bb51882df3b77c3f2f6bb90495cb0a5e4082651ba`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-9c527aa848de
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
