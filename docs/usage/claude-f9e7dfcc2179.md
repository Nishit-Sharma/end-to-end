# unslop

Cut AI tells from any writing. Must always apply.

Read the [complete installed instructions](../../bundles/90275f9422d645b0ae7faf123ba9e3ceaa2cf323dff91e5123ab13334480cf52/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $unslop for <your task and constraints>.`
- Cursor or Claude Code: `/unslop <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/unslop`.
- Resolved source: `~/.agents/skills/unslop`.
- Package source: `~/.agents/skills/unslop`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-f9e7dfcc2179`.
- Skill content SHA-256: `90275f9422d645b0ae7faf123ba9e3ceaa2cf323dff91e5123ab13334480cf52`.
- Support bundle: `90275f9422d645b0ae7faf123ba9e3ceaa2cf323dff91e5123ab13334480cf52`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-f9e7dfcc2179
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
