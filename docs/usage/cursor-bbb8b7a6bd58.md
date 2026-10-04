# planetscale-schema-recommendations-agent-loop

Safely triage PlanetScale schema recommendations and turn them into reviewed branches, migrations, issues, or pull requests without applying production changes.

Read the [complete installed instructions](../../bundles/30bcde364a7370b8da568a0489e50d2136155a43ca1b995b7231558e837ae978/skills/planetscale-schema-recommendations-agent-loop/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $planetscale-schema-recommendations-agent-loop for <your task and constraints>.`
- Cursor or Claude Code: `/planetscale-schema-recommendations-agent-loop <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1/skills/planetscale-schema-recommendations-agent-loop`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1/skills/planetscale-schema-recommendations-agent-loop`.
- Package source: `~/.cursor/plugins/cache/cursor-public/planetscale/release_v1.3.1`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-bbb8b7a6bd58`.
- Skill content SHA-256: `baad9fa34b33cfa4ec8d4b181cee20acea403a097c2e22cfb3f1702b04af31aa`.
- Support bundle: `30bcde364a7370b8da568a0489e50d2136155a43ca1b995b7231558e837ae978`.
- Notices: `LICENSE`, `database-skills/LICENSE`, `skills/LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-bbb8b7a6bd58
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


