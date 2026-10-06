# knowledge-update

Corrects outdated LLM knowledge about the Vercel platform and introduces new products. Injected at session start.

Read the [complete installed instructions](../../bundles/7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23/skills/knowledge-update/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $knowledge-update for <your task and constraints>.`
- Cursor or Claude Code: `/knowledge-update <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/knowledge-update`.
- Resolved source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97/skills/knowledge-update`.
- Package source: `~/.cursor/plugins/marketplaces/github.com/vercel/vercel-plugin/4f867228f69a48c4781ccf1bc5d2741af435cc97`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-01c92db9f8a6`.
- Skill content SHA-256: `6a2c5f0f92b2f2b270d26d7590f64c49a9d3919ecfd01d53dff06d0997638c10`.
- Support bundle: `7420cb665669082613e780a11eb73cb4a2d43a42abf1f9bb8962dc24fc4d5e23`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-01c92db9f8a6
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
