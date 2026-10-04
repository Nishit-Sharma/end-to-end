# signing-entitlements

Inspect macOS signing, entitlements, and Gatekeeper issues. Use when diagnosing code signing, sandbox, hardened runtime, or trust failures.

Read the [complete installed instructions](../../bundles/d3ef434ade49dd71c3ee1090cabf11ef33226cf0af0628fecb716862193b535d/skills/signing-entitlements/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $signing-entitlements for <your task and constraints>.`
- Cursor or Claude Code: `/signing-entitlements <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/signing-entitlements__codex-cache__openai-curated__build-macos-apps__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/build-macos-apps/11c74d6b/skills/signing-entitlements`.
- Package source: `~/.codex/plugins/cache/openai-curated/build-macos-apps/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-0fcac74fb053`.
- Skill content SHA-256: `9021bc8ab0e97cb1db0bf5a7f4252191a95415c05e972108057966a17b8a78be`.
- Support bundle: `d3ef434ade49dd71c3ee1090cabf11ef33226cf0af0628fecb716862193b535d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-0fcac74fb053
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
