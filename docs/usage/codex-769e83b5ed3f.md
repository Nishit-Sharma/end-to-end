# systematic-debugging

Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes

Read the [complete installed instructions](../../bundles/d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403/skills/systematic-debugging/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $systematic-debugging for <your task and constraints>.`
- Cursor or Claude Code: `/systematic-debugging <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/superpowers/skills/systematic-debugging`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/superpowers/skills/systematic-debugging`.
- Package source: `~/.codex/.tmp/plugins/plugins/superpowers`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-769e83b5ed3f`.
- Skill content SHA-256: `6ac997be6015d9bf9bed9dfd8886880380638a54eac3a699ebcf15ee7c8ef16b`.
- Support bundle: `d0dffba087db830a4ff140389db11a814705be0c3ce611f0fea89b9470f60403`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-769e83b5ed3f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
