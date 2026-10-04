# packaging-notarization

Prepare macOS packaging and notarization workflows. Use when archiving apps, validating bundles, or explaining distribution-only failures.

Read the [complete installed instructions](../../bundles/d3ef434ade49dd71c3ee1090cabf11ef33226cf0af0628fecb716862193b535d/skills/packaging-notarization/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $packaging-notarization for <your task and constraints>.`
- Cursor or Claude Code: `/packaging-notarization <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/packaging-notarization__codex-cache__openai-curated__build-macos-apps__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/build-macos-apps/11c74d6b/skills/packaging-notarization`.
- Package source: `~/.codex/plugins/cache/openai-curated/build-macos-apps/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-b99c07d0da71`.
- Skill content SHA-256: `2ee6cbb31e8a42793bf94b8c739bd8fb4e98e179350176d69d7ca843e3a717ce`.
- Support bundle: `d3ef434ade49dd71c3ee1090cabf11ef33226cf0af0628fecb716862193b535d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-b99c07d0da71
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
