# benchmark-e2e

End-to-end benchmark suite for vercel-plugin. Runs realistic projects through skill injection, launches dev servers, verifies everything works, analyzes conversation logs, and produces an improvement report for overnight self-improvement loops.

Read the [complete installed instructions](../../bundles/bb76de8f18ec04154d93708bb51882df3b77c3f2f6bb90495cb0a5e4082651ba/.claude/skills/benchmark-e2e/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $benchmark-e2e for <your task and constraints>.`
- Cursor or Claude Code: `/benchmark-e2e <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/benchmark-e2e`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7/.claude/skills/benchmark-e2e`.
- Package source: `~/.cursor/plugins/cache/cursor-public/vercel/3b472643cbb1a42479d99b0c9a1d27b8bc84aaa7`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `claude-2cd6c47c3591`.
- Skill content SHA-256: `8fd480a5d89100a808b6d4fa93a5e4f55af18e38423fe9735ad92eaacc7f6128`.
- Support bundle: `bb76de8f18ec04154d93708bb51882df3b77c3f2f6bb90495cb0a5e4082651ba`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-2cd6c47c3591
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
