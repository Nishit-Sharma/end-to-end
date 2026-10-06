# automate

Use this skill to create Cursor Automations.

Read the [complete installed instructions](../../bundles/cec4b753f52c82c5e8a3a04dd12f5c54e613c94620f0ab409fb26b972164121f/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $automate for <your task and constraints>.`
- Cursor or Claude Code: `/automate <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/automate`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/cec4b753f52c82c5e8a3a04dd12f5c54e613c94620f0ab409fb26b972164121f`.
- Package source: `~/.local/share/personal-ai-skills/bundles/cec4b753f52c82c5e8a3a04dd12f5c54e613c94620f0ab409fb26b972164121f`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-57b99b780afd`.
- Skill content SHA-256: `cec4b753f52c82c5e8a3a04dd12f5c54e613c94620f0ab409fb26b972164121f`.
- Support bundle: `cec4b753f52c82c5e8a3a04dd12f5c54e613c94620f0ab409fb26b972164121f`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-57b99b780afd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
