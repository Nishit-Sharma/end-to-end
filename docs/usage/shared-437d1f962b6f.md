# cli-creator

Build a composable CLI for Codex from API docs, an OpenAPI spec, existing curl examples, an SDK, a web app, an admin tool, or a local script. Use when the user wants Codex to create a command-line tool that can run from any repo, expose composable read/write commands, return stable JSON, manage auth, and pair with a companion skill.

Read the [complete installed instructions](../../bundles/9b435a8c6e3e873cc0fc956928fca8d82227aecb13e1aa4cc51196a4abf19b3d/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $cli-creator for <your task and constraints>.`
- Cursor or Claude Code: `/cli-creator <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/cli-creator`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/cli-creator`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/cli-creator`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-437d1f962b6f`.
- Skill content SHA-256: `9b435a8c6e3e873cc0fc956928fca8d82227aecb13e1aa4cc51196a4abf19b3d`.
- Support bundle: `9b435a8c6e3e873cc0fc956928fca8d82227aecb13e1aa4cc51196a4abf19b3d`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-437d1f962b6f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


