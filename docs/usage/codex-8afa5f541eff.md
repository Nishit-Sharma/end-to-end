# fix-finding

Use when the user explicitly asks to fix and verify a validated or plausible security finding. Do not use as the primary trigger for full PR, commit, branch, patch, or repository scans.

Read the [complete installed instructions](../../bundles/bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692/skills/fix-finding/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $fix-finding for <your task and constraints>.`
- Cursor or Claude Code: `/fix-finding <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/codex-security/skills/fix-finding`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/codex-security/skills/fix-finding`.
- Package source: `~/.codex/.tmp/plugins/plugins/codex-security`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-8afa5f541eff`.
- Skill content SHA-256: `4e09a2ae4d222da2ccbed22f9c40ce384c58df23cafec47fae5779bcef0d5005`.
- Support bundle: `bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-8afa5f541eff
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
