# subtext-review

Review a completed Subtext session and produce a structured summary. Use when you have a session URL and want to understand what happened — verify a flow, walk through a dev / staging / preview session, or summarize a captured session. Optionally emits reproduction steps on request.

Read the [complete installed instructions](../../bundles/38ee93813121e7d0524a023c6c5ed7e11b0eed184fd25ca2bc6eb55eeb5a9273/skills/subtext-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $subtext-review for <your task and constraints>.`
- Cursor or Claude Code: `/subtext-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/subtext/skills/subtext-review`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028/skills/subtext-review`.
- Package source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028`.
- Upstream repository: https://github.com/fullstorydev/subtext.
- Stable archive entry: `cursor-4739baf7152d`.
- Skill content SHA-256: `31c51264ba4d33b544b378f0efd878945ee31e3db7fdcdd3473224dbce2039dd`.
- Support bundle: `38ee93813121e7d0524a023c6c5ed7e11b0eed184fd25ca2bc6eb55eeb5a9273`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-4739baf7152d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
