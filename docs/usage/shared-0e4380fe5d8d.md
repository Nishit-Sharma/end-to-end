# wizard

Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or running a one-off migration or cutover. Don't invoke this for steps the agent can perform itself.

Read the [complete installed instructions](../../bundles/85801960e29cda35175f23a857f8c9bea227d8ca52eb06d1ed01c8c9d04bc8b8/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $wizard for <your task and constraints>.`
- Cursor or Claude Code: `/wizard <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/wizard`.
- Resolved source: `~/.agents/skills/wizard`.
- Package source: `~/.agents/skills/wizard`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-0e4380fe5d8d`.
- Skill content SHA-256: `85801960e29cda35175f23a857f8c9bea227d8ca52eb06d1ed01c8c9d04bc8b8`.
- Support bundle: `85801960e29cda35175f23a857f8c9bea227d8ca52eb06d1ed01c8c9d04bc8b8`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-0e4380fe5d8d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
