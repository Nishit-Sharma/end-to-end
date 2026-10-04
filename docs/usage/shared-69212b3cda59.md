# update-cursor-settings

Modify Cursor/VSCode user settings in settings.json. Use when you want to change editor settings, preferences, configuration, themes, font size, tab size, format on save, auto save, keybindings, or any settings.json values. surfaces: - ide

Read the [complete installed instructions](../../bundles/515bdcdbb0264c037f59c6794166573633d2a83957c46720be14dfa521db1f29/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $update-cursor-settings for <your task and constraints>.`
- Cursor or Claude Code: `/update-cursor-settings <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/update-cursor-settings`.
- Resolved source: `~/.cursor/skills-cursor/update-cursor-settings`.
- Package source: `~/.cursor/skills-cursor/update-cursor-settings`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-69212b3cda59`.
- Skill content SHA-256: `515bdcdbb0264c037f59c6794166573633d2a83957c46720be14dfa521db1f29`.
- Support bundle: `515bdcdbb0264c037f59c6794166573633d2a83957c46720be14dfa521db1f29`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-69212b3cda59
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
