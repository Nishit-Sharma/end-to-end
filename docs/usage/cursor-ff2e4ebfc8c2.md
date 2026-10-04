# planetscale-safe-orchestrator

Master skill that runs the full PlanetScale safe best-practices assessment — inventory, engine review, Insights, Traffic Control, webhooks, schema recommendations, codebase instrumentation, and agent operating model — then produces a unified recommendations report. Never applies changes without explicit approval. Use when the user asks to run the full assessment, all skills, or PlanetScale best-practices review.

Read the [complete installed instructions](../../bundles/30bcde364a7370b8da568a0489e50d2136155a43ca1b995b7231558e837ae978/skills/planetscale-safe-orchestrator/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $planetscale-safe-orchestrator for <your task and constraints>.`
- Cursor or Claude Code: `/planetscale-safe-orchestrator <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1/skills/planetscale-safe-orchestrator`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1/skills/planetscale-safe-orchestrator`.
- Package source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-ff2e4ebfc8c2`.
- Skill content SHA-256: `0f03fd9efa421512a96555fc4cd9b287bef0f1470eaff54195dc6eb7ffe0113e`.
- Support bundle: `30bcde364a7370b8da568a0489e50d2136155a43ca1b995b7231558e837ae978`.
- Notices: `LICENSE`, `database-skills/LICENSE`, `skills/LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-ff2e4ebfc8c2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


