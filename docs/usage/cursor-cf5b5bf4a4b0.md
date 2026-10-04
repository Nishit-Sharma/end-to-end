# create-hook

Create Cursor hooks. Use when you want to create a hook, write hooks.json, add hook scripts, or automate behavior around agent events.

Read the [complete installed instructions](../../bundles/edcd844ec2023766e951475172645bedcdbe3b98c0a92387025ea1dd4631fa23/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $create-hook for <your task and constraints>.`
- Cursor or Claude Code: `/create-hook <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/skills-cursor/create-hook`.
- Resolved source: `~/.cursor/skills-cursor/create-hook`.
- Package source: `~/.cursor/skills-cursor/create-hook`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-cf5b5bf4a4b0`.
- Skill content SHA-256: `edcd844ec2023766e951475172645bedcdbe3b98c0a92387025ea1dd4631fa23`.
- Support bundle: `edcd844ec2023766e951475172645bedcdbe3b98c0a92387025ea1dd4631fa23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-cf5b5bf4a4b0
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
