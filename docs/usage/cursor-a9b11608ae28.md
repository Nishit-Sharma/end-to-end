# loop

Run a prompt or skill in this session on a recurring or variable interval (e.g. /loop 5m /foo).

Read the [complete installed instructions](../../bundles/f1b39204c72071fd26c198a729e64d12d6dbc89f139133a15c59d5a3d8424da0/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $loop for <your task and constraints>.`
- Cursor or Claude Code: `/loop <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/skills-cursor/loop`.
- Resolved source: `~/.cursor/skills-cursor/loop`.
- Package source: `~/.cursor/skills-cursor/loop`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-a9b11608ae28`.
- Skill content SHA-256: `f1b39204c72071fd26c198a729e64d12d6dbc89f139133a15c59d5a3d8424da0`.
- Support bundle: `f1b39204c72071fd26c198a729e64d12d6dbc89f139133a15c59d5a3d8424da0`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-a9b11608ae28
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
