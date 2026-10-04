# form-github-search-query

Forms a GitHub search query based on a natural language query and the type of search (issue or PR). This skill helps users create effective search queries to find relevant issues or pull requests on GitHub.

Read the [complete installed instructions](../../bundles/b9eeb6e98bb895898d3b7674714e7b309cc5bfe97240b235862a512f67d8441e/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $form-github-search-query for <your task and constraints>.`
- Cursor or Claude Code: `/form-github-search-query <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/form-github-search-query`.
- Resolved source: `~/.cursor/extensions/github.vscode-pull-request-github-0.156.0-universal/src/lm/skills/form-github-search-query`.
- Package source: `~/.cursor/extensions/github.vscode-pull-request-github-0.156.0-universal/src/lm/skills/form-github-search-query`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-4b78b6ca60a5`.
- Skill content SHA-256: `b9eeb6e98bb895898d3b7674714e7b309cc5bfe97240b235862a512f67d8441e`.
- Support bundle: `b9eeb6e98bb895898d3b7674714e7b309cc5bfe97240b235862a512f67d8441e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-4b78b6ca60a5
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
