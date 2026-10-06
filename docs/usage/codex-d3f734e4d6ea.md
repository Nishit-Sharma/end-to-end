# openai-ads-conversions-setup

Guide Codex through instrumenting or extending repositories with OpenAI Ads Measurement Pixel and optional Conversions API (CAPI). Use when adding Ads conversion tracking, browser pixel events, server-side conversion events, event_id deduplication, CAPI secret placeholders, incremental conversion coverage, or validating Ads conversion setup. Applies to local repositories and PR review contexts; prioritize safe, reviewable diffs and never place API keys or secrets in source code or client bundles.

Read the [complete installed instructions](../../bundles/9ba4d7b13a06d4c068d538a54af63f3196d1a617b75764b240779dd4ede8ff22/skills/openai-ads-conversions-setup/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $openai-ads-conversions-setup for <your task and constraints>.`
- Cursor or Claude Code: `/openai-ads-conversions-setup <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/openai-ads-conversions/skills/openai-ads-conversions-setup`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/openai-ads-conversions/skills/openai-ads-conversions-setup`.
- Package source: `~/.codex/.tmp/plugins/plugins/openai-ads-conversions`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-d3f734e4d6ea`.
- Skill content SHA-256: `e7521fb5f9777a4708f5a50a97d763cbe2974e2366dbbe1e6721e8129d21a64c`.
- Support bundle: `9ba4d7b13a06d4c068d538a54af63f3196d1a617b75764b240779dd4ede8ff22`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-d3f734e4d6ea
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
