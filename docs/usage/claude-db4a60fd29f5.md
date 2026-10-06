# chunk

Use CircleCI Chunk for AI-assisted CI/CD work through either the Chunk web UI or the chunk-cli. Trigger this skill when users ask to set up Chunk, troubleshoot or fix failing builds with Chunk, configure Chunk environments, schedule/proactively run Chunk tasks, or use chunk-cli commands such as init, validate, build-prompt, auth, sandbox, task, and skill install.

Read the [complete installed instructions](../../bundles/be16434f8c7c3909632e8098495e9890099f38b6534ee7316feb089a6109cda9/skills/chunk/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $chunk for <your task and constraints>.`
- Cursor or Claude Code: `/chunk <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/chunk`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/circleci/skills/chunk`.
- Package source: `~/.codex/.tmp/plugins/plugins/circleci`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-db4a60fd29f5`.
- Skill content SHA-256: `6766970efdc07e60056a1ce93efc6753411686d7c41f2ab8ff245d7b5764125d`.
- Support bundle: `be16434f8c7c3909632e8098495e9890099f38b6534ee7316feb089a6109cda9`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-db4a60fd29f5
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
