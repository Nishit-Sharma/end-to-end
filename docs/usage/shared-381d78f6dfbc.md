# prototype

Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like.

Read the [complete installed instructions](../../bundles/f543236e66c2e67b76728e6d2fd38324452844e4822ca7332e8bd9df30efb7e5/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $prototype for <your task and constraints>.`
- Cursor or Claude Code: `/prototype <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/prototype`.
- Resolved source: `~/.agents/skills/prototype`.
- Package source: `~/.agents/skills/prototype`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-381d78f6dfbc`.
- Skill content SHA-256: `f543236e66c2e67b76728e6d2fd38324452844e4822ca7332e8bd9df30efb7e5`.
- Support bundle: `f543236e66c2e67b76728e6d2fd38324452844e4822ca7332e8bd9df30efb7e5`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-381d78f6dfbc
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
