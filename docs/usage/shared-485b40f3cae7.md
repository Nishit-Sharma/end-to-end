# run-pre-commit-checks

Run the mandatory pre-commit checks before committing code. Includes lint, type checking, and unit tests. MUST be run before every commit.

Read the [complete installed instructions](../../bundles/e538a4ed1075269c37cc7926152bedb55cff8b82d6e83988fe5bad48363aaa3d/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $run-pre-commit-checks for <your task and constraints>.`
- Cursor or Claude Code: `/run-pre-commit-checks <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/run-pre-commit-checks`.
- Resolved source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/run-pre-commit-checks`.
- Package source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/run-pre-commit-checks`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-485b40f3cae7`.
- Skill content SHA-256: `e538a4ed1075269c37cc7926152bedb55cff8b82d6e83988fe5bad48363aaa3d`.
- Support bundle: `e538a4ed1075269c37cc7926152bedb55cff8b82d6e83988fe5bad48363aaa3d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-485b40f3cae7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
