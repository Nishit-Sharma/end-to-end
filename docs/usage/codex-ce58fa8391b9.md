# box-content-api

Build and troubleshoot Box integrations for uploads, folders, folder listings, downloads and previews, shared links, collaborations, search, metadata, event-driven automations, and Box AI retrieval flows. Use when Codex needs to add Box APIs or SDKs to an app, wire Box-backed document workflows, organize or share content, react to new files, or fetch Box content for search, summarization, extraction, or question-answering.

Read the [complete installed instructions](../../bundles/ea0d71ece2c280f949e79a182c2279cfe2a0222fbd43f1bfc714f36ff2e867ae/skills/box/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $box-content-api for <your task and constraints>.`
- Cursor or Claude Code: `/box-content-api <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/box/skills/box`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/box/skills/box`.
- Package source: `~/.codex/.tmp/plugins/plugins/box`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-ce58fa8391b9`.
- Skill content SHA-256: `adbfb69064be7bbad895e2484edea604e752e1c90b07fb2ef639340d60ce518e`.
- Support bundle: `ea0d71ece2c280f949e79a182c2279cfe2a0222fbd43f1bfc714f36ff2e867ae`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-ce58fa8391b9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
