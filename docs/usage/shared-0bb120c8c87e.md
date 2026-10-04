# test-triage

Triage macOS tests across Xcode and SwiftPM. Use when narrowing failures, explaining assertions or crashes, or separating setup from regressions.

Read the [complete installed instructions](../../bundles/d3ef434ade49dd71c3ee1090cabf11ef33226cf0af0628fecb716862193b535d/skills/test-triage/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $test-triage for <your task and constraints>.`
- Cursor or Claude Code: `/test-triage <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/test-triage__codex-cache__openai-curated__build-macos-apps__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/build-macos-apps/11c74d6b/skills/test-triage`.
- Package source: `~/.codex/plugins/cache/openai-curated/build-macos-apps/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-0bb120c8c87e`.
- Skill content SHA-256: `95b797a0696a2d1656abfec6e2ef72605a5ad85950e514c9b9f6ace1d92561a4`.
- Support bundle: `d3ef434ade49dd71c3ee1090cabf11ef33226cf0af0628fecb716862193b535d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-0bb120c8c87e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
