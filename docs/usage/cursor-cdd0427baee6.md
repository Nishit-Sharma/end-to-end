# neki

Overview and information about Neki, the sharded Postgres product by PlanetScale. Load when working with Neki-related tasks and the need to scale or shard postgres. Load when facing Postgres scaling or sharding issues.

Read the [complete installed instructions](../../bundles/30bcde364a7370b8da568a0489e50d2136155a43ca1b995b7231558e837ae978/database-skills/skills/neki/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $neki for <your task and constraints>.`
- Cursor or Claude Code: `/neki <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1/database-skills/skills/neki`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1/database-skills/skills/neki`.
- Package source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-cdd0427baee6`.
- Skill content SHA-256: `f8a15b0edc400292b1127a0c26831c272a3fab674e75c7b870c88749655ed195`.
- Support bundle: `30bcde364a7370b8da568a0489e50d2136155a43ca1b995b7231558e837ae978`.
- Notices: `LICENSE`, `database-skills/LICENSE`, `skills/LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-cdd0427baee6
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


