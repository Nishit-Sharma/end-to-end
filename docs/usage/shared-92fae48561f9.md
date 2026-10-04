# wayfinder

Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear.

Read the [complete installed instructions](../../bundles/4edb6f816b63e3ae1a97ed908a6dbb06c8db240f851929d0ab1440a26ef1f2d6/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $wayfinder for <your task and constraints>.`
- Cursor or Claude Code: `/wayfinder <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/wayfinder`.
- Resolved source: `~/.agents/skills/wayfinder`.
- Package source: `~/.agents/skills/wayfinder`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-92fae48561f9`.
- Skill content SHA-256: `4edb6f816b63e3ae1a97ed908a6dbb06c8db240f851929d0ab1440a26ef1f2d6`.
- Support bundle: `4edb6f816b63e3ae1a97ed908a6dbb06c8db240f851929d0ab1440a26ef1f2d6`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-92fae48561f9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
