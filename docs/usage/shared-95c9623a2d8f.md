# ui-skills

Opinionated constraints for building better interfaces with agents.

Read the [complete installed instructions](../../bundles/ad3eef895207b070c8e726ad6ed9182730ed7243bd47c6c1290491054f6e1efa/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ui-skills for <your task and constraints>.`
- Cursor or Claude Code: `/ui-skills <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/ui-skills`.
- Resolved source: `~/.agents/skills/ui-skills`.
- Package source: `~/.agents/skills/ui-skills`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-95c9623a2d8f`.
- Skill content SHA-256: `ad3eef895207b070c8e726ad6ed9182730ed7243bd47c6c1290491054f6e1efa`.
- Support bundle: `ad3eef895207b070c8e726ad6ed9182730ed7243bd47c6c1290491054f6e1efa`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-95c9623a2d8f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
