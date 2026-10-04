# run-smoke-tests

Run smoke tests to verify extension functionality in a real VS Code environment. Use this when checking if basic features work after changes.

Read the [complete installed instructions](../../bundles/52615ab16bbfff096ecfc8c9b4f2e51f053c55a343a475f22cd44aff28ab4afe/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $run-smoke-tests for <your task and constraints>.`
- Cursor or Claude Code: `/run-smoke-tests <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/run-smoke-tests__cursor-extension__ms-python.vscode-python-envs-1.36.0-universal__.github`.
- Resolved source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/run-smoke-tests`.
- Package source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/run-smoke-tests`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-c331533c9af3`.
- Skill content SHA-256: `52615ab16bbfff096ecfc8c9b4f2e51f053c55a343a475f22cd44aff28ab4afe`.
- Support bundle: `52615ab16bbfff096ecfc8c9b4f2e51f053c55a343a475f22cd44aff28ab4afe`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-c331533c9af3
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
