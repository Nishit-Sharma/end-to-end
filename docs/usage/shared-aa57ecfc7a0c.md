# full-output-enforcement

Overrides default LLM truncation behavior. Enforces complete code generation, bans placeholder patterns, and handles token-limit splits cleanly. Apply to any task requiring exhaustive, unabridged output.

Read the [complete installed instructions](../../bundles/66a7617509f17cd83dfdd2a5000dffb92d07a2c83dd6c29d3ae0df4f221a1fb3/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $full-output-enforcement for <your task and constraints>.`
- Cursor or Claude Code: `/full-output-enforcement <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/full-output-enforcement`.
- Resolved source: `~/.agents/skills/full-output-enforcement`.
- Package source: `~/.agents/skills/full-output-enforcement`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-aa57ecfc7a0c`.
- Skill content SHA-256: `66a7617509f17cd83dfdd2a5000dffb92d07a2c83dd6c29d3ae0df4f221a1fb3`.
- Support bundle: `66a7617509f17cd83dfdd2a5000dffb92d07a2c83dd6c29d3ae0df4f221a1fb3`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-aa57ecfc7a0c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
