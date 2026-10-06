# capture-tasks-from-meeting-notes

Analyze meeting notes to find action items and create Jira tasks for assigned work. When an agent needs to: (1) Create Jira tasks or tickets from meeting notes, (2) Extract or find action items from notes or Confluence pages, (3) Parse meeting notes for assigned tasks, or (4) Analyze notes and generate tasks for team members. Identifies assignees, looks up account IDs, and creates tasks with proper context.

Read the [complete installed instructions](../../bundles/a6180467baba216221b16b09c3058b6dd23095a8d21abc7afa00c9eeb635ebf7/skills/capture-tasks-from-meeting-notes/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $capture-tasks-from-meeting-notes for <your task and constraints>.`
- Cursor or Claude Code: `/capture-tasks-from-meeting-notes <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo/skills/capture-tasks-from-meeting-notes`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo/skills/capture-tasks-from-meeting-notes`.
- Package source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-d57971fd3ecc`.
- Skill content SHA-256: `d332e6665ad986aa17d4a57bf02cd05c24f26a70e3ad881a7872f22f708898e6`.
- Support bundle: `a6180467baba216221b16b09c3058b6dd23095a8d21abc7afa00c9eeb635ebf7`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-d57971fd3ecc
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
