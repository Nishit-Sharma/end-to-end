# agent-browser-verify

Automated browser verification for dev servers. Triggers when a dev server starts to run a visual gut-check with agent-browser — verifies the page loads, checks for console errors, validates key UI elements, and reports pass/fail before continuing.

Read the [complete installed instructions](../../bundles/da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295/skills/agent-browser-verify/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $agent-browser-verify for <your task and constraints>.`
- Cursor or Claude Code: `/agent-browser-verify <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/agent-browser-verify__codex-cache__openai-curated__vercel__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/vercel/11c74d6b/skills/agent-browser-verify`.
- Package source: `~/.codex/plugins/cache/openai-curated/vercel/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-1d4a4a01e75f`.
- Skill content SHA-256: `0ddf33b2290c7f156ed15a6c562670cd69e5f17814ff7966c23cd19d12b327da`.
- Support bundle: `da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-1d4a4a01e75f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
