# replay-qa-api

Use when calling Replay QA's REST API directly from Codex. Covers bearer-token setup, Replay recording prerequisites, project creation from Replay recordings or target URLs, polling, bug retrieval, journeys, test runs, explorations, and fix workflow discipline.

Read the [complete installed instructions](../../bundles/aa1aa68552799e5e13c2d093063241b51abb18ddda9bfd6f06f75e17e98bb70e/skills/replay-qa-api/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $replay-qa-api for <your task and constraints>.`
- Cursor or Claude Code: `/replay-qa-api <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/replay-qa-api`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/replayio/skills/replay-qa-api`.
- Package source: `~/.codex/.tmp/plugins/plugins/replayio`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-3a3d28437fbd`.
- Skill content SHA-256: `746e46f51f59e1252851393ffe82f87efd198d86dc36fb225bdc9bba20880431`.
- Support bundle: `aa1aa68552799e5e13c2d093063241b51abb18ddda9bfd6f06f75e17e98bb70e`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-3a3d28437fbd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
