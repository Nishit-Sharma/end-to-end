# burn

Run every installed project-improvement reviewer and feature ideator against a codebase, then return verified findings and concrete change proposals.

Read the [complete installed instructions](../../bundles/c72888619892504b302c8534e05165df95662419ee9f7389a009425fc5b108e3/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $burn for <your task and constraints>.`
- Cursor or Claude Code: `/burn <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/burn`.
- Resolved source: `~/.codex/skills/burn`.
- Package source: `~/.codex/skills/burn`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-e0356ed4af06`.
- Skill content SHA-256: `c72888619892504b302c8534e05165df95662419ee9f7389a009425fc5b108e3`.
- Support bundle: `c72888619892504b302c8534e05165df95662419ee9f7389a009425fc5b108e3`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-e0356ed4af06
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
