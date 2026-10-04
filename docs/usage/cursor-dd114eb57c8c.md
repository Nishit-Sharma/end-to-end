# benchmark-sandbox

Run vercel-plugin eval scenarios in Vercel Sandboxes instead of local WezTerm panels. Provisions ephemeral microVMs with Claude Code + plugin pre-installed, runs benchmark prompts, extracts hook artifacts, and produces coverage reports.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/.claude/skills/benchmark-sandbox/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $benchmark-sandbox for <your task and constraints>.`
- Cursor or Claude Code: `/benchmark-sandbox <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/.claude/skills/benchmark-sandbox`.
- Resolved source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/.claude/skills/benchmark-sandbox`.
- Package source: `~/.cursor/plugins/cache/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-dd114eb57c8c`.
- Skill content SHA-256: `2da9686520327395ad92aa6aa7b36858d226232a046e8f6ceb0c46b2a9772484`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-dd114eb57c8c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
