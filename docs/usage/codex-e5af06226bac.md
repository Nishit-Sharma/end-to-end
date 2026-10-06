# fa-jobs-to-be-done

Use when the user asks for D&B Finance Analytics workflows such as customer onboarding, credit decisioning, credit limit validation, portfolio risk management, company reports, ownership trees, folder management, or alerts. Use only the D&B Finance Analytics MCP tools for these workflows.

Read the [complete installed instructions](../../bundles/9ebdda2b5b638cb89d9cdb7e244ad0242df2ec5126349dca878b1a8472c79940/skills/fa-jobs-to-be-done/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $fa-jobs-to-be-done for <your task and constraints>.`
- Cursor or Claude Code: `/fa-jobs-to-be-done <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/dnb-finance-analytics/skills/fa-jobs-to-be-done`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/dnb-finance-analytics/skills/fa-jobs-to-be-done`.
- Package source: `~/.codex/.tmp/plugins/plugins/dnb-finance-analytics`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-e5af06226bac`.
- Skill content SHA-256: `e79c6d14b3064c8d719a7c23c31f169e7545788bdc280a42be48d924456e49e5`.
- Support bundle: `9ebdda2b5b638cb89d9cdb7e244ad0242df2ec5126349dca878b1a8472c79940`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-e5af06226bac
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
