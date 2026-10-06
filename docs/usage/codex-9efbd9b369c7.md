# threat-model

Use when Codex is already in the threat-modeling phase of a security scan, the user explicitly invokes $threat-model, or the user explicitly asks to create, update, or persist a repository threat model. Do not use as the primary trigger for full PR, commit, branch, patch, or repository scans.

Read the [complete installed instructions](../../bundles/bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692/skills/threat-model/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $threat-model for <your task and constraints>.`
- Cursor or Claude Code: `/threat-model <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/codex-security/skills/threat-model`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/codex-security/skills/threat-model`.
- Package source: `~/.codex/.tmp/plugins/plugins/codex-security`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-9efbd9b369c7`.
- Skill content SHA-256: `9d2899fd5e90fec2a69a8d562e3f7e34d77771e753c2471b8dea837540aadcca`.
- Support bundle: `bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-9efbd9b369c7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
