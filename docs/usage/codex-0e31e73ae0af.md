# triage-issue

Intelligently triage bug reports and error messages by searching for duplicates in Jira and offering to create new issues or add comments to existing ones. When an agent needs to: (1) Triage a bug report or error message, (2) Check if an issue is a duplicate, (3) Find similar past issues, (4) Create a new bug ticket with proper context, or (5) Add information to an existing ticket. Searches Jira for similar issues, identifies duplicates, checks fix history, and helps create well-structured bug reports.

Read the [complete installed instructions](../../bundles/a6180467baba216221b16b09c3058b6dd23095a8d21abc7afa00c9eeb635ebf7/skills/triage-issue/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $triage-issue for <your task and constraints>.`
- Cursor or Claude Code: `/triage-issue <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo/skills/triage-issue`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo/skills/triage-issue`.
- Package source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-0e31e73ae0af`.
- Skill content SHA-256: `e4b024b01fc8795e324b420841d6ffe3d93bd0593011be1e9b4d51288fc1fe9b`.
- Support bundle: `a6180467baba216221b16b09c3058b6dd23095a8d21abc7afa00c9eeb635ebf7`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-0e31e73ae0af
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
