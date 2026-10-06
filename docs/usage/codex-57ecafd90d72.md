# teams-planner-task-management

Review and manage Microsoft Planner tasks from Teams workflows. Use when the user wants to inspect plans or buckets, create tasks from follow-ups, update task fields, or safely delete a Planner task.

Read the [complete installed instructions](../../bundles/34dc91417b870e0954d5cd774f62c51a9c5bd39fff9174f24f0388efcd0d3a81/skills/teams-planner-task-management/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $teams-planner-task-management for <your task and constraints>.`
- Cursor or Claude Code: `/teams-planner-task-management <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/teams/skills/teams-planner-task-management`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/teams/skills/teams-planner-task-management`.
- Package source: `~/.codex/.tmp/plugins/plugins/teams`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-57ecafd90d72`.
- Skill content SHA-256: `508bd421f2a6f2cce56761a0a7d7443f99dbd3abdce64e60a5aedbcce583df59`.
- Support bundle: `34dc91417b870e0954d5cd774f62c51a9c5bd39fff9174f24f0388efcd0d3a81`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-57ecafd90d72
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
