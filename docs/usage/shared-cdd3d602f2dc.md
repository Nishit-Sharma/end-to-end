# investigate

Systematic debugging with root cause investigation. Four phases: investigate, analyze, hypothesize, implement. Iron Law: no fixes without root cause. Use when asked to "debug this", "fix this bug", "why is this broken", "investigate this error", or "root cause analysis". Proactively invoke this skill (do NOT debug directly) when the user reports errors, 500 errors, stack traces, unexpected behavior, "it was working yesterday", or is troubleshooting why something stopped working. (gstack) - debug this - fix this bug - why is this broken - root cause analysis - investigate this error

Read the [complete installed instructions](../../bundles/39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c/.gbrain/skills/gstack-investigate/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $investigate for <your task and constraints>.`
- Cursor or Claude Code: `/investigate <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/investigate__gstack-harness__.gbrain`.
- Resolved source: `~/.agents/skills/gstack/.gbrain/skills/gstack-investigate`.
- Package source: `~/.agents/skills/gstack`.
- Upstream repository: https://github.com/garrytan/gstack.
- Stable archive entry: `shared-cdd3d602f2dc`.
- Skill content SHA-256: `7d612e2d7b7069d2ccf89e6100850ae6e94e185a5bc56624b4694970601c4cc0`.
- Support bundle: `39b0efa81c01d7810e3b2b3d7f2778806f347392cfdf2b13789748f4a552bf1c`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-cdd3d602f2dc
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
