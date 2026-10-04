# new-repo

Create a Cursor-hosted repo for the current project and push it. Use when a project has no git remote yet and the user asks to create a repo on Cursor, push the project to Cursor, or set up a Cursor-hosted remote; installs and signs in the origin CLI when needed. - cloud

Read the [complete installed instructions](../../bundles/c2b89521e152b71c5af2cdd4019e8279d95e29669b5fd907647dfc544037d2cb/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $new-repo for <your task and constraints>.`
- Cursor or Claude Code: `/new-repo <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/skills-cursor/new-repo`.
- Resolved source: `~/.cursor/skills-cursor/new-repo`.
- Package source: `~/.cursor/skills-cursor/new-repo`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-a9ba3746e52f`.
- Skill content SHA-256: `c2b89521e152b71c5af2cdd4019e8279d95e29669b5fd907647dfc544037d2cb`.
- Support bundle: `c2b89521e152b71c5af2cdd4019e8279d95e29669b5fd907647dfc544037d2cb`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-a9ba3746e52f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
