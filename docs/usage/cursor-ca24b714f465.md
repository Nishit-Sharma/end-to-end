# planetscale-vitess-safety-review

Review a PlanetScale Vitess database for safe migrations, deploy requests, schema recommendations, Insights, webhooks, and operational safety.

Read the [complete installed instructions](../../bundles/30bcde364a7370b8da568a0489e50d2136155a43ca1b995b7231558e837ae978/skills/planetscale-vitess-safety-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $planetscale-vitess-safety-review for <your task and constraints>.`
- Cursor or Claude Code: `/planetscale-vitess-safety-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1/skills/planetscale-vitess-safety-review`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1/skills/planetscale-vitess-safety-review`.
- Package source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-ca24b714f465`.
- Skill content SHA-256: `0ba844e08adca429526f3fab11a57c9736506e7b7cc8cba3a0fca74eca3720cd`.
- Support bundle: `30bcde364a7370b8da568a0489e50d2136155a43ca1b995b7231558e837ae978`.
- Notices: `LICENSE`, `database-skills/LICENSE`, `skills/LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-ca24b714f465
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


