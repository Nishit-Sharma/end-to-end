# omniverse-usd-performance-tuning

Top-level workflow skill for USD performance diagnosis and optimization. Use for slow loading, high memory, low FPS, or 'optimize my scene' requests; delegates auth/runtime setup to Phase 0 owners.

Read the [complete installed instructions](../../bundles/0320b1339c074fa2bb0177a7b7c8a9b816c7764975f2540489395145588c3aff/skills/omniverse-usd-performance-tuning/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $omniverse-usd-performance-tuning for <your task and constraints>.`
- Cursor or Claude Code: `/omniverse-usd-performance-tuning <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/omniverse-usd-performance-tuning`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/nvidia/skills/omniverse-usd-performance-tuning`.
- Package source: `~/.codex/.tmp/plugins/plugins/nvidia`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-9f384dcb8066`.
- Skill content SHA-256: `a20cae36ce04cf599167390513416a82e8a8565864fdf0df0485f1cacd147ca3`.
- Support bundle: `0320b1339c074fa2bb0177a7b7c8a9b816c7764975f2540489395145588c3aff`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-9f384dcb8066
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
