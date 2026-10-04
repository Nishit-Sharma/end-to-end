# google-docs

Prompt- and template-complete Google Docs creation and editing with explicit-instruction-authoritative structural preservation, including semantic roles, relationships, comparison dimensions, and instructed extensions; full-topology native-copy routing; source-grounded per-tab adaptation for past/example references; style-preserving hyperlink and table edits; canonical smart-chip-first authoring for dates and relevant supported people or Google resources; a file-backed advisory trusted read before existing-document writes; automatic protected-control awareness; direct connector APIs by default; DOCX-first import only when no supplied Google Doc template/reference constrains the output; and checked-in code mode only for exact native dropdown mutation. Use when Codex must create, edit, fill, adapt, redesign, or verify Google Docs without overriding explicit user/template instructions, adding unrequested document scope, or carrying stale reference facts into a new deliverable.

Read the [complete installed instructions](../../bundles/0c979fce0a9b4f68f9b1e77997f330a340f8a2635e7da080fa573e68deb02698/skills/google-docs/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $google-docs for <your task and constraints>.`
- Cursor or Claude Code: `/google-docs <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated-remote/google-drive/skills/google-docs`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/google-drive/0.1.16/skills/google-docs`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/google-drive/0.1.16`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-56a0886bc80d`.
- Skill content SHA-256: `700c9c8db140a969984bf73b4ef18cddbbe78326898fc665e5315a3a98694b01`.
- Support bundle: `0c979fce0a9b4f68f9b1e77997f330a340f8a2635e7da080fa573e68deb02698`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-56a0886bc80d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
