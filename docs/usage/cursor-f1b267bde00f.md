# context-parse

Convert local document bytes into clean Markdown with Context.dev. Use when the user asks to parse, read, OCR, summarize, or extract text from an attached PDF, Office document, spreadsheet, image, source file, HTML file, or other supported local file.

Read the [complete installed instructions](../../bundles/37c632097bd532d3880c95045f201103fae6801a0ece877f8a066cfdb7fc3302/skills/context-parse/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $context-parse for <your task and constraints>.`
- Cursor or Claude Code: `/context-parse <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e/skills/context-parse`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e/skills/context-parse`.
- Package source: `~/.cursor/plugins/cache/cursor-public/context-dev/2e294f97892bd24ea2dbcd41fbfc7434c993ec3e`.
- Upstream repository: https://github.com/context-dot-dev/cursor-plugin.
- Stable archive entry: `cursor-f1b267bde00f`.
- Skill content SHA-256: `9267dbe072e7fa1b48540725c4f804c61188a28435aeb844342e02e9cc58f276`.
- Support bundle: `37c632097bd532d3880c95045f201103fae6801a0ece877f8a066cfdb7fc3302`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-f1b267bde00f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


