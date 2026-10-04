# summarize-github-issue-pr-notification

Summarizes the content of a GitHub issue, pull request (PR), or notification, providing a concise overview of the main points and key details. ALWAYS use the skill when asked to summarize an issue, PR, or notification.

Read the [complete installed instructions](../../bundles/d9f3eebf68752bb3036a74588e1f004f3f0153d07895326a4581d08177c7cb37/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $summarize-github-issue-pr-notification for <your task and constraints>.`
- Cursor or Claude Code: `/summarize-github-issue-pr-notification <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/summarize-github-issue-pr-notification`.
- Resolved source: `~/.cursor/extensions/github.vscode-pull-request-github-0.156.0-universal/src/lm/skills/summarize-github-issue-pr-notification`.
- Package source: `~/.cursor/extensions/github.vscode-pull-request-github-0.156.0-universal/src/lm/skills/summarize-github-issue-pr-notification`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-29d1ba56c9cf`.
- Skill content SHA-256: `d9f3eebf68752bb3036a74588e1f004f3f0153d07895326a4581d08177c7cb37`.
- Support bundle: `d9f3eebf68752bb3036a74588e1f004f3f0153d07895326a4581d08177c7cb37`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-29d1ba56c9cf
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
