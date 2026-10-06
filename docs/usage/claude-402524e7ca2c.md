# dashboard-expert

Full CRUD and analysis for Mixpanel dashboards. Use when the user asks to build, create, analyze, read, understand, explain, modify, update, enhance, or manage dashboards, or asks about dashboard layout, text cards, or report arrangement. Covers dashboard analysis (read + understand existing), creation (new builds), modification (update existing), and explanation (data-driven annotation).

Read the [complete installed instructions](../../bundles/b5d23c65524591005fc628991c38ee6c11c51006460c5ac492c6f37549188304/skills/dashboard-expert/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $dashboard-expert for <your task and constraints>.`
- Cursor or Claude Code: `/dashboard-expert <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/dashboard-expert`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless/skills/dashboard-expert`.
- Package source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-402524e7ca2c`.
- Skill content SHA-256: `2fe4ac63ceca485d8bfd35f427d1da690670fba78383a2b2f90b23a5d5e13a6a`.
- Support bundle: `b5d23c65524591005fc628991c38ee6c11c51006460c5ac492c6f37549188304`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-402524e7ca2c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
