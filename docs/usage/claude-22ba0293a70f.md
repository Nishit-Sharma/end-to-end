# cross-platform-paths

Critical patterns for cross-platform path handling in this VS Code extension. Windows vs POSIX path bugs are the #1 source of issues. Use this skill when reviewing or writing path-related code.

Read the [complete installed instructions](../../bundles/cf25fd9a475fdd6a7df44d40ced2000b9f2c38a5c68824a06f50d1df21eaceff/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $cross-platform-paths for <your task and constraints>.`
- Cursor or Claude Code: `/cross-platform-paths <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/cross-platform-paths`.
- Resolved source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/cross-platform-paths`.
- Package source: `~/.cursor/extensions/ms-python.vscode-python-envs-1.38.0-universal/.github/skills/cross-platform-paths`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-22ba0293a70f`.
- Skill content SHA-256: `cf25fd9a475fdd6a7df44d40ced2000b9f2c38a5c68824a06f50d1df21eaceff`.
- Support bundle: `cf25fd9a475fdd6a7df44d40ced2000b9f2c38a5c68824a06f50d1df21eaceff`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-22ba0293a70f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

The original skill contains Mac-specific paths. Review and adapt those paths on the new computer before invocation. The archive preserves its original instructions.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
