# subtext-sightmap

Connect a project's .sightmap/ corpus to Subtext session review — maintain it with the bundled sightmap skills and upload its definitions into review tools so snapshots come back with semantic component names.

Read the [complete installed instructions](../../bundles/38ee93813121e7d0524a023c6c5ed7e11b0eed184fd25ca2bc6eb55eeb5a9273/skills/subtext-sightmap/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $subtext-sightmap for <your task and constraints>.`
- Cursor or Claude Code: `/subtext-sightmap <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028/skills/subtext-sightmap`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028/skills/subtext-sightmap`.
- Package source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028`.
- Upstream repository: https://github.com/fullstorydev/subtext.
- Stable archive entry: `cursor-2fb9d8f4031d`.
- Skill content SHA-256: `501d2782890b7a2d32e90c0a61ba0d5091f82ad56dd7479ed0b0061d2032f96d`.
- Support bundle: `38ee93813121e7d0524a023c6c5ed7e11b0eed184fd25ca2bc6eb55eeb5a9273`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-2fb9d8f4031d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
