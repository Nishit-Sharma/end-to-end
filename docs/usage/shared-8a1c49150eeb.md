# retro

Conduct a retrospective on a coding session.

Read the [complete installed instructions](../../bundles/91186094fa2ee60d399ffc233c55e8ebbb43d3dd6895f8e0c1130df4f6a98cf4/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $retro for <your task and constraints>.`
- Cursor or Claude Code: `/retro <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/retro`.
- Resolved source: `~/.agents/skills/retro`.
- Package source: `~/.agents/skills/retro`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-8a1c49150eeb`.
- Skill content SHA-256: `91186094fa2ee60d399ffc233c55e8ebbb43d3dd6895f8e0c1130df4f6a98cf4`.
- Support bundle: `91186094fa2ee60d399ffc233c55e8ebbb43d3dd6895f8e0c1130df4f6a98cf4`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-8a1c49150eeb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
