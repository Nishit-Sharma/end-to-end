# context-monitor

Create and manage recurring website-change monitors with Context.dev. Use when the user wants ongoing tracking, scheduled checks, alerts, change history, monitor runs, or asks to watch a page or site for future changes rather than inspect it once.

Read the [complete installed instructions](../../bundles/37c632097bd532d3880c95045f201103fae6801a0ece877f8a066cfdb7fc3302/skills/context-monitor/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $context-monitor for <your task and constraints>.`
- Cursor or Claude Code: `/context-monitor <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/context-monitor`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e/skills/context-monitor`.
- Package source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e`.
- Upstream repository: https://github.com/context-dot-dev/cursor-plugin.
- Stable archive entry: `shared-6c97a3568d8c`.
- Skill content SHA-256: `2dffb44590892dfa230e99b811764de9949b1e897adede5922bfbc809d0712d5`.
- Support bundle: `37c632097bd532d3880c95045f201103fae6801a0ece877f8a066cfdb7fc3302`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-6c97a3568d8c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


