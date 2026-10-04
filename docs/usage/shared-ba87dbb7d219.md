# share

Save, back up, or share the current project on Cursor — creates a repo (a saved, versioned copy that isn't public) even for users who have never used git, handling all setup automatically. Use when the user asks to save, back up, publish, or share their project on Cursor, or how to not lose it. - cloud

Read the [complete installed instructions](../../bundles/26c77395cc0bbe684b93143996de44e8c2ae0af3dad1a595f88d3f241c6c7e5d/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $share for <your task and constraints>.`
- Cursor or Claude Code: `/share <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/share`.
- Resolved source: `~/.cursor/skills-cursor/share`.
- Package source: `~/.cursor/skills-cursor/share`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-ba87dbb7d219`.
- Skill content SHA-256: `26c77395cc0bbe684b93143996de44e8c2ae0af3dad1a595f88d3f241c6c7e5d`.
- Support bundle: `26c77395cc0bbe684b93143996de44e8c2ae0af3dad1a595f88d3f241c6c7e5d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-ba87dbb7d219
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
