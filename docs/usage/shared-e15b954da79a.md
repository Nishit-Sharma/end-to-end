# address-pr-comments

Address review comments (including Copilot comments) on the active pull request. Use when: responding to PR feedback, fixing review comments, resolving PR threads, implementing requested changes from reviewers, addressing code review, fixing PR issues.

Read the [complete installed instructions](../../bundles/1b6abeb2c78a6bf124e8ee89a6605ec8476c75c1f61be7d8cc7bdafb94858eca/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $address-pr-comments for <your task and constraints>.`
- Cursor or Claude Code: `/address-pr-comments <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/address-pr-comments`.
- Resolved source: `~/.cursor/extensions/github.vscode-pull-request-github-0.156.0-universal/src/lm/skills/address-pr-comments`.
- Package source: `~/.cursor/extensions/github.vscode-pull-request-github-0.156.0-universal/src/lm/skills/address-pr-comments`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-e15b954da79a`.
- Skill content SHA-256: `1b6abeb2c78a6bf124e8ee89a6605ec8476c75c1f61be7d8cc7bdafb94858eca`.
- Support bundle: `1b6abeb2c78a6bf124e8ee89a6605ec8476c75c1f61be7d8cc7bdafb94858eca`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-e15b954da79a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
