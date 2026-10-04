# verification

Full-story verification — infers what the user is building, then verifies the complete flow end-to-end: browser → API → data → response. Triggers on dev server start and 'why isn't this working' signals.

Read the [complete installed instructions](../../bundles/da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295/skills/verification/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $verification for <your task and constraints>.`
- Cursor or Claude Code: `/verification <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/verification__codex-cache__openai-curated__vercel__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/vercel/11c74d6b/skills/verification`.
- Package source: `~/.codex/plugins/cache/openai-curated/vercel/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-92a45cefdcf3`.
- Skill content SHA-256: `38f931b09c0e5cfa5f7120f0115876fff88af6537b2b951113f2deee620f6c82`.
- Support bundle: `da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-92a45cefdcf3
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
