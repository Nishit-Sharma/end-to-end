# skill-creator

Create or update a Codex skill with appropriately scoped instructions and any needed supporting resources.

Read the [complete installed instructions](../../bundles/271ad71dea591f093700c6f8c093fde992cfae9845ad08e16bea01e6c43b2cc9/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $skill-creator for <your task and constraints>.`
- Cursor or Claude Code: `/skill-creator <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/skills/.system/skill-creator`.
- Resolved source: `~/.codex/skills/.system/skill-creator`.
- Package source: `~/.codex/skills/.system/skill-creator`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-42d2aeacfa97`.
- Skill content SHA-256: `271ad71dea591f093700c6f8c093fde992cfae9845ad08e16bea01e6c43b2cc9`.
- Support bundle: `271ad71dea591f093700c6f8c093fde992cfae9845ad08e16bea01e6c43b2cc9`.
- Notices: `license.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-42d2aeacfa97
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.
