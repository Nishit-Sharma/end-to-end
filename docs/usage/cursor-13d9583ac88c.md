# benchmark-sandbox

Run vercel-plugin eval scenarios in Vercel Sandboxes instead of local WezTerm panels. Provisions ephemeral microVMs with Claude Code + plugin pre-installed, runs benchmark prompts, extracts hook artifacts, and produces coverage reports.

Read the [complete installed instructions](../../bundles/bb76de8f18ec04154d93708bb51882df3b77c3f2f6bb90495cb0a5e4082651ba/.claude/skills/benchmark-sandbox/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $benchmark-sandbox for <your task and constraints>.`
- Cursor or Claude Code: `/benchmark-sandbox <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7/.claude/skills/benchmark-sandbox`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7/.claude/skills/benchmark-sandbox`.
- Package source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `cursor-13d9583ac88c`.
- Skill content SHA-256: `96822fb5f68e101c6351ec21e5d96f4d1f8127e8e04d56de3bcaaca1cb33860f`.
- Support bundle: `bb76de8f18ec04154d93708bb51882df3b77c3f2f6bb90495cb0a5e4082651ba`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-13d9583ac88c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
