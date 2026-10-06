# manage-schedules

Review a ChatGPT Space page and its schedules, recommend useful recurring work, and create, update, or remove scheduled automations.

Read the [complete installed instructions](../../bundles/002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3/skills/manage-schedules/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $manage-schedules for <your task and constraints>.`
- Cursor or Claude Code: `/manage-schedules <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/manage-schedules`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3/skills/manage-schedules`.
- Package source: `~/.local/share/personal-ai-skills/bundles/002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-68cafc70ef5e`.
- Skill content SHA-256: `c8fef2ece157024429e08de2a5eace04805b8883afed07097eb366a48e6e651f`.
- Support bundle: `002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-68cafc70ef5e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
