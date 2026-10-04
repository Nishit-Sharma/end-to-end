# suggest-fix-issue

Given the details of an issue, suggests a fix for the issue.

Read the [complete installed instructions](../../bundles/0bad9b72a7b871ca1fb1247dbce7954256f133397851095e788273abe038c007/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $suggest-fix-issue for <your task and constraints>.`
- Cursor or Claude Code: `/suggest-fix-issue <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/suggest-fix-issue`.
- Resolved source: `~/.cursor/extensions/github.vscode-pull-request-github-0.156.0-universal/src/lm/skills/suggest-fix-issue`.
- Package source: `~/.cursor/extensions/github.vscode-pull-request-github-0.156.0-universal/src/lm/skills/suggest-fix-issue`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-ece826fe6c58`.
- Skill content SHA-256: `0bad9b72a7b871ca1fb1247dbce7954256f133397851095e788273abe038c007`.
- Support bundle: `0bad9b72a7b871ca1fb1247dbce7954256f133397851095e788273abe038c007`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-ece826fe6c58
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
