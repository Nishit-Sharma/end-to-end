# run-e2e-tests

Run E2E tests to verify complete user workflows like environment discovery, creation, and selection. Use this before releases or after major changes.

Read the [complete installed instructions](../../bundles/d0b1aa406588aff48e23f10333c462295947a69b95a82036091358703e5bf48e/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $run-e2e-tests for <your task and constraints>.`
- Cursor or Claude Code: `/run-e2e-tests <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/run-e2e-tests`.
- Resolved source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/run-e2e-tests`.
- Package source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/run-e2e-tests`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-b76ee2de632c`.
- Skill content SHA-256: `d0b1aa406588aff48e23f10333c462295947a69b95a82036091358703e5bf48e`.
- Support bundle: `d0b1aa406588aff48e23f10333c462295947a69b95a82036091358703e5bf48e`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-b76ee2de632c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
