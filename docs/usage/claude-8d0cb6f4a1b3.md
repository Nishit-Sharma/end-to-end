# vercel-plugin-eval

Run live eval sessions against the vercel-plugin to verify hook behavior, skill injection, dedup correctness, and coverage. Launches real Claude Code sessions via WezTerm, monitors debug logs, and produces a structured coverage report.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/.claude/skills/vercel-plugin-eval/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $vercel-plugin-eval for <your task and constraints>.`
- Cursor or Claude Code: `/vercel-plugin-eval <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/plugins/marketplaces/vercel/.claude/skills/vercel-plugin-eval`.
- Resolved source: `~/.claude/plugins/marketplaces/vercel/.claude/skills/vercel-plugin-eval`.
- Package source: `~/.claude/plugins/marketplaces/vercel`.
- Upstream repository: https://github.com/vercel/vercel-plugin.
- Stable archive entry: `claude-8d0cb6f4a1b3`.
- Skill content SHA-256: `73b2133d4a0f76e035fcc769bf452293b11bea253931acb66ca4711cc30913e4`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-8d0cb6f4a1b3
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

The original skill contains Mac-specific paths. Review and adapt those paths on the new computer before invocation. The archive preserves its original instructions.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
