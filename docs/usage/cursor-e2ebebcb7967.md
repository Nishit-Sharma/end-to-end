# planetscale-autonomous-execution-mode

Execute approved PlanetScale changes end-to-end without per-step approval when the operator has explicitly acknowledged the risk. Defines the risk-acknowledgment contract, scoped autonomy levels, sensible execution ordering, continuous status reporting, halt conditions, and rollback discipline. Extremely safe, very enabling.

Read the [complete installed instructions](../../bundles/30bcde364a7370b8da568a0489e50d2136155a43ca1b995b7231558e837ae978/skills/planetscale-autonomous-execution-mode/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $planetscale-autonomous-execution-mode for <your task and constraints>.`
- Cursor or Claude Code: `/planetscale-autonomous-execution-mode <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/cursor/cursor-public/planetscale/skills/planetscale-autonomous-execution-mode`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1/skills/planetscale-autonomous-execution-mode`.
- Package source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-e2ebebcb7967`.
- Skill content SHA-256: `d96089c8d018a14faf13ce843d6a2f2584cb9d70aa6c3700e9836eef1976200f`.
- Support bundle: `30bcde364a7370b8da568a0489e50d2136155a43ca1b995b7231558e837ae978`.
- Notices: `LICENSE`, `database-skills/LICENSE`, `skills/LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-e2ebebcb7967
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


