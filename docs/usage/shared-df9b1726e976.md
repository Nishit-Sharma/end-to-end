# biome-anti-slop

Install and configure vendored Biome anti-slop GritQL rules in a local TypeScript or JavaScript repository. Use when a user asks to add, configure, update, or migrate Biome anti-slop lint rules.

Read the [complete installed instructions](../../bundles/c789ad43587179719c7f9279ea68c76ff0d6c6e562d85c1ba71e050ff0e34314/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $biome-anti-slop for <your task and constraints>.`
- Cursor or Claude Code: `/biome-anti-slop <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/biome-anti-slop`.
- Resolved source: `~/.agents/skills/biome-anti-slop`.
- Package source: `~/.agents/skills/biome-anti-slop`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-df9b1726e976`.
- Skill content SHA-256: `c789ad43587179719c7f9279ea68c76ff0d6c6e562d85c1ba71e050ff0e34314`.
- Support bundle: `c789ad43587179719c7f9279ea68c76ff0d6c6e562d85c1ba71e050ff0e34314`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-df9b1726e976
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
