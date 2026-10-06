# sharepoint-shared-doc-maintenance

Maintain shared SharePoint strategy, roadmap, planning, or status documents from changing source documents. Use when the user wants cross-document synthesis, source-of-truth propagation, or targeted updates to a maintained shared document.

Read the [complete installed instructions](../../bundles/a90f77d92f6eca20bac2e8e72d9c58510da0ca49c6309fe1f3842ad5dc105071/skills/sharepoint-shared-doc-maintenance/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sharepoint-shared-doc-maintenance for <your task and constraints>.`
- Cursor or Claude Code: `/sharepoint-shared-doc-maintenance <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/sharepoint-shared-doc-maintenance`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/sharepoint/skills/sharepoint-shared-doc-maintenance`.
- Package source: `~/.codex/.tmp/plugins/plugins/sharepoint`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-0dde0df8f13e`.
- Skill content SHA-256: `f602777e2179dcaf213037ea4dd74a9ce6181d0561cb76a38d847f817dd25357`.
- Support bundle: `a90f77d92f6eca20bac2e8e72d9c58510da0ca49c6309fe1f3842ad5dc105071`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-0dde0df8f13e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
