# spec-to-backlog

Automatically convert Confluence specification documents into structured Jira backlogs with Epics and implementation tickets. When an agent needs to: (1) Create Jira tickets from a Confluence page, (2) Generate a backlog from a specification, (3) Break down a spec into implementation tasks, or (4) Convert requirements into Jira issues. Handles reading Confluence pages, analyzing specifications, creating Epics with proper structure, and generating detailed implementation tickets linked to the Epic.

Read the [complete installed instructions](../../bundles/a6180467baba216221b16b09c3058b6dd23095a8d21abc7afa00c9eeb635ebf7/skills/spec-to-backlog/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $spec-to-backlog for <your task and constraints>.`
- Cursor or Claude Code: `/spec-to-backlog <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo/skills/spec-to-backlog`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo/skills/spec-to-backlog`.
- Package source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-e41461f94fcb`.
- Skill content SHA-256: `e95a923e232ac832e5e1880c3815dec6b0dff58d8d5e5d6176b72cdf7ebc71db`.
- Support bundle: `a6180467baba216221b16b09c3058b6dd23095a8d21abc7afa00c9eeb635ebf7`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-e41461f94fcb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
