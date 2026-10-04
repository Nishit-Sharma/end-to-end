# context-batches

Run and manage large asynchronous Context.dev web jobs. Use when the user needs to scrape many URLs, crawl at scale, process up to 25,000 URLs in one job, avoid synchronous timeouts, inspect batch progress or results, or cancel or delete a previously submitted batch.

Read the [complete installed instructions](../../bundles/37c632097bd532d3880c95045f201103fae6801a0ece877f8a066cfdb7fc3302/skills/context-batches/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $context-batches for <your task and constraints>.`
- Cursor or Claude Code: `/context-batches <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/context-batches`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e/skills/context-batches`.
- Package source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e`.
- Upstream repository: https://github.com/context-dot-dev/cursor-plugin.
- Stable archive entry: `shared-c50ab91912d2`.
- Skill content SHA-256: `cc4b3a8bdbb73cfd4faa4a03501bf24c195502d9db7adbb4e84ef71d2fa0136a`.
- Support bundle: `37c632097bd532d3880c95045f201103fae6801a0ece877f8a066cfdb7fc3302`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-c50ab91912d2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


