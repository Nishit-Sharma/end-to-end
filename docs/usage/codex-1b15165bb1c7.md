# generate-status-report

Generate project status reports from Jira issues and publish to Confluence. When an agent needs to: (1) Create a status report for a project, (2) Summarize project progress or updates, (3) Generate weekly/daily reports from Jira, (4) Publish status summaries to Confluence, or (5) Analyze project blockers and completion. Queries Jira issues, categorizes by status/priority, and creates formatted reports for delivery managers and executives.

Read the [complete installed instructions](../../bundles/a6180467baba216221b16b09c3058b6dd23095a8d21abc7afa00c9eeb635ebf7/skills/generate-status-report/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $generate-status-report for <your task and constraints>.`
- Cursor or Claude Code: `/generate-status-report <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo/skills/generate-status-report`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo/skills/generate-status-report`.
- Package source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-1b15165bb1c7`.
- Skill content SHA-256: `fbf0cad8c2875c220bad54cf71ae7e21c6b231460eaadc52fb2a7f15b35c6517`.
- Support bundle: `a6180467baba216221b16b09c3058b6dd23095a8d21abc7afa00c9eeb635ebf7`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-1b15165bb1c7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
