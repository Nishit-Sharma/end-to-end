# sightmap-authoring

Use when building or maintaining a sightmap corpus — defining components, authoring .sightmap/ YAML, seeding from a live site or the codebase, running snapshot/coverage/validate/lint, or diagnosing coverage gaps. Activate whenever a .sightmap/ directory is present in the project.

Read the [complete installed instructions](../../bundles/38ee93813121e7d0524a023c6c5ed7e11b0eed184fd25ca2bc6eb55eeb5a9273/skills/sightmap-authoring/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sightmap-authoring for <your task and constraints>.`
- Cursor or Claude Code: `/sightmap-authoring <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028/skills/sightmap-authoring`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028/skills/sightmap-authoring`.
- Package source: `~/.cursor/plugins/cache/cursor-public/subtext/b2ee0153add6e8fd786cf7ab55c30bb323da0028`.
- Upstream repository: https://github.com/fullstorydev/subtext.
- Stable archive entry: `cursor-3a045e4e91a3`.
- Skill content SHA-256: `26a9c4f25c150151ec10c90d68f895b3dd738ce636c562af02e1e7909bcf3af6`.
- Support bundle: `38ee93813121e7d0524a023c6c5ed7e11b0eed184fd25ca2bc6eb55eeb5a9273`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-3a045e4e91a3
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
