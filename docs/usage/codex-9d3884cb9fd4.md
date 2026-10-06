# gmail-inbox-triage

Triage a Gmail inbox into actionable buckets such as urgent, needs reply soon, waiting, and FYI using connected Gmail data. Use when the user asks to triage the inbox, rank what needs attention, find what still needs a reply, or separate important mail from noise.

Read the [complete installed instructions](../../bundles/d3e4493458e3d3856b6d43bf6f27561a01b6c0153bfe853d322a4e2cc850693c/skills/gmail-inbox-triage/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $gmail-inbox-triage for <your task and constraints>.`
- Cursor or Claude Code: `/gmail-inbox-triage <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/gmail/skills/gmail-inbox-triage`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/gmail/skills/gmail-inbox-triage`.
- Package source: `~/.codex/.tmp/plugins/plugins/gmail`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-9d3884cb9fd4`.
- Skill content SHA-256: `32afece12d035a33f800da7212462801e30282cd6025b9b7f529ca42e4b055bd`.
- Support bundle: `d3e4493458e3d3856b6d43bf6f27561a01b6c0153bfe853d322a4e2cc850693c`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-9d3884cb9fd4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
