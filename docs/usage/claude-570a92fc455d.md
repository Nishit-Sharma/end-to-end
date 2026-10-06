# create-pull-request

Create a GitHub Pull Request from the current or specified branch. Use when: opening a PR, submitting code for review, creating a draft PR, publishing a branch as a pull request, proposing changes to a repository.

Read the [complete installed instructions](../../bundles/967aaaa0c78ba87132fb7036533aabfba3c976380abc468dc0ecf97ec2fc6c1f/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $create-pull-request for <your task and constraints>.`
- Cursor or Claude Code: `/create-pull-request <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/create-pull-request`.
- Resolved source: `~/.cursor/extensions/github.vscode-pull-request-github-0.156.0-universal/src/lm/skills/create-pull-request`.
- Package source: `~/.cursor/extensions/github.vscode-pull-request-github-0.156.0-universal/src/lm/skills/create-pull-request`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-570a92fc455d`.
- Skill content SHA-256: `967aaaa0c78ba87132fb7036533aabfba3c976380abc468dc0ecf97ec2fc6c1f`.
- Support bundle: `967aaaa0c78ba87132fb7036533aabfba3c976380abc468dc0ecf97ec2fc6c1f`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-570a92fc455d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
