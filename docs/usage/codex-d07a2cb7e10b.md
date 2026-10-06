# investigation-mode

Orchestrated debugging coordinator. Triggers on frustration signals (stuck, hung, broken, waiting) and systematically triages: runtime logs → workflow status → browser verify → deploy/env. Reports findings at every step.

Read the [complete installed instructions](../../bundles/da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295/skills/investigation-mode/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $investigation-mode for <your task and constraints>.`
- Cursor or Claude Code: `/investigation-mode <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/vercel/skills/investigation-mode`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/vercel/skills/investigation-mode`.
- Package source: `~/.codex/.tmp/plugins/plugins/vercel`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-d07a2cb7e10b`.
- Skill content SHA-256: `fd5ea2c9f3b874ef544dab595334b41c2e4e53b898f032b60b514411d5aabcb8`.
- Support bundle: `da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-d07a2cb7e10b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
