# vercel-sandbox

Vercel Sandbox guidance — ephemeral Firecracker microVMs for running untrusted code safely. Supports AI agents, code generation, and experimentation. Use when executing user-generated or AI-generated code in isolation.

Read the [complete installed instructions](../../bundles/da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295/skills/vercel-sandbox/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $vercel-sandbox for <your task and constraints>.`
- Cursor or Claude Code: `/vercel-sandbox <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/vercel/skills/vercel-sandbox`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/vercel/skills/vercel-sandbox`.
- Package source: `~/.codex/.tmp/plugins/plugins/vercel`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-d5aa3bf1b34f`.
- Skill content SHA-256: `b162603cde65e24d776cc948ea7dda92f1bd5e35c193e9eeff5250ea1271e3ac`.
- Support bundle: `da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-d5aa3bf1b34f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
