# slack-channel-summarization

Summarize activity from one Slack channel and return a concise recap, post-ready update, or summary doc.

Read the [complete installed instructions](../../bundles/ab7f5db92323c129620055d0392ba34060b8c40b2841c4cade6d84c2807c07a4/skills/slack-channel-summarization/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $slack-channel-summarization for <your task and constraints>.`
- Cursor or Claude Code: `/slack-channel-summarization <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/slack-channel-summarization`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/slack/skills/slack-channel-summarization`.
- Package source: `~/.codex/.tmp/plugins/plugins/slack`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-ecf78a3bf45a`.
- Skill content SHA-256: `f872abf94094553da16ff5c815e12ff910048f2a8ec2f08a60951ecb0f15cefd`.
- Support bundle: `ab7f5db92323c129620055d0392ba34060b8c40b2841c4cade6d84c2807c07a4`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-ecf78a3bf45a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
