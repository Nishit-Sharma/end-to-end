# origin

Install, sign in, update, or repair the origin CLI for repos hosted on Cursor (origin.cursor.com). Use when the CLI is missing or outdated, git push/pull fails to authenticate against origin.cursor.com, or the user asks to set up, clone, or configure Cursor-hosted repos. - cloud

Read the [complete installed instructions](../../bundles/2c2d9b8cf0e2adfbb4c4dbaf9593d8cb193d261655e17c428e8834d65daa1caf/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $origin for <your task and constraints>.`
- Cursor or Claude Code: `/origin <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/skills-cursor/origin`.
- Resolved source: `~/.cursor/skills-cursor/origin`.
- Package source: `~/.cursor/skills-cursor/origin`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-7f0be3d4913b`.
- Skill content SHA-256: `2c2d9b8cf0e2adfbb4c4dbaf9593d8cb193d261655e17c428e8834d65daa1caf`.
- Support bundle: `2c2d9b8cf0e2adfbb4c4dbaf9593d8cb193d261655e17c428e8834d65daa1caf`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-7f0be3d4913b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
