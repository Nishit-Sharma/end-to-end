# sharepoint

Inspect Microsoft SharePoint context, discover the right site or library, and prepare safe changes. Use when the user wants site, page, or file review, ownership and status extraction, or change planning before editing content, navigation, or information architecture.

Read the [complete installed instructions](../../bundles/a90f77d92f6eca20bac2e8e72d9c58510da0ca49c6309fe1f3842ad5dc105071/skills/sharepoint/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sharepoint for <your task and constraints>.`
- Cursor or Claude Code: `/sharepoint <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/sharepoint`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/sharepoint/skills/sharepoint`.
- Package source: `~/.codex/.tmp/plugins/plugins/sharepoint`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-5ef462b0bb26`.
- Skill content SHA-256: `9c11688aed18a752bfb7bfd6cb094432a20c81af29df978116a6dfdd6675ce00`.
- Support bundle: `a90f77d92f6eca20bac2e8e72d9c58510da0ca49c6309fe1f3842ad5dc105071`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-5ef462b0bb26
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
