# plugin-audit

Audit vercel-plugin performance on real-world projects. Extracts tool calls from Claude Code conversation logs, tests hook matching against actual inputs, identifies pattern coverage gaps, and checks plugin cache staleness. Use when asked to audit, test, or investigate plugin skill injection on a real project.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/.claude/skills/plugin-audit/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $plugin-audit for <your task and constraints>.`
- Cursor or Claude Code: `/plugin-audit <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/.claude/skills/plugin-audit`.
- Resolved source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/.claude/skills/plugin-audit`.
- Package source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-4c05d7de7804`.
- Skill content SHA-256: `862b6c4cfaf094dd5bcabc77f5262285cf31976c16ccb6061fdea6fd76d53cdc`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-4c05d7de7804
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
