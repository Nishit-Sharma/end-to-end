# prototype

Build multiple genuinely different versions of a UI piece you describe, rendered behind a visual picker so you can flip through them live and promote the one that feels right. Only runs when explicitly invoked; it does not trigger on its own.

Read the [complete installed instructions](../../bundles/785aeeeb9dde32915f36ed6935c019cdebe368167884248214e88ba4c87e512b/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $prototype for <your task and constraints>.`
- Cursor or Claude Code: `/prototype <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.claude/skills/prototype`.
- Resolved source: `~/.agents/skills/prototype`.
- Package source: `~/.agents/skills/prototype`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-c317ccac56ff`.
- Skill content SHA-256: `785aeeeb9dde32915f36ed6935c019cdebe368167884248214e88ba4c87e512b`.
- Support bundle: `785aeeeb9dde32915f36ed6935c019cdebe368167884248214e88ba4c87e512b`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-c317ccac56ff
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
