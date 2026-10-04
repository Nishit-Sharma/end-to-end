# benchmark-e2e

End-to-end benchmark suite for vercel-plugin. Runs realistic projects through skill injection, launches dev servers, verifies everything works, analyzes conversation logs, and produces an improvement report for overnight self-improvement loops.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/.claude/skills/benchmark-e2e/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $benchmark-e2e for <your task and constraints>.`
- Cursor or Claude Code: `/benchmark-e2e <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/.claude/skills/benchmark-e2e`.
- Resolved source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/.claude/skills/benchmark-e2e`.
- Package source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-d817a3178d6a`.
- Skill content SHA-256: `8fd480a5d89100a808b6d4fa93a5e4f55af18e38423fe9735ad92eaacc7f6128`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-d817a3178d6a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
