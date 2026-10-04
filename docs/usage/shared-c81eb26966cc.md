# run-integration-tests

Run integration tests to verify that extension components work together correctly. Use this after modifying component interactions or event handling.

Read the [complete installed instructions](../../bundles/e912fc4e6235348f02289c2b2cd088801a18d7eb1506c9d07d3b751f1a965850/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $run-integration-tests for <your task and constraints>.`
- Cursor or Claude Code: `/run-integration-tests <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/run-integration-tests`.
- Resolved source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/run-integration-tests`.
- Package source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/run-integration-tests`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-c81eb26966cc`.
- Skill content SHA-256: `e912fc4e6235348f02289c2b2cd088801a18d7eb1506c9d07d3b751f1a965850`.
- Support bundle: `e912fc4e6235348f02289c2b2cd088801a18d7eb1506c9d07d3b751f1a965850`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-c81eb26966cc
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
