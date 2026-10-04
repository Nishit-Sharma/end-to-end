# rename-chat

Rename the current chat to match its focus. Use only when the user invokes /rename-chat. Optional text after the command steers the title. - local

Read the [complete installed instructions](../../bundles/72490aea6868f50ed6a619dbc597a78d9f95f5b3b76c54161f380bc42bce6b84/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $rename-chat for <your task and constraints>.`
- Cursor or Claude Code: `/rename-chat <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/rename-chat`.
- Resolved source: `~/.cursor/skills-cursor/rename-chat`.
- Package source: `~/.cursor/skills-cursor/rename-chat`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-3b97b7ba1f28`.
- Skill content SHA-256: `72490aea6868f50ed6a619dbc597a78d9f95f5b3b76c54161f380bc42bce6b84`.
- Support bundle: `72490aea6868f50ed6a619dbc597a78d9f95f5b3b76c54161f380bc42bce6b84`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-3b97b7ba1f28
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
