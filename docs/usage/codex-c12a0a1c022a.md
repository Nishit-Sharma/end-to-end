# propose-security-hardening

Develop evidence-backed structural and architectural security hardening proposals from vulnerability disclosures, supplied findings, incident or assessment documents, source code, or a completed Codex Security scan. Use when a user asks for systemic improvements, alternatives beyond per-finding patches, before-and-after security architecture views, engineering tradeoff analysis, or an implementation-ready plan for a selected hardening option. Also use automatically after a Codex Security scan with reportable findings when the top-level scan workflow requests final-report hardening guidance.

Read the [complete installed instructions](../../bundles/bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692/skills/propose-security-hardening/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $propose-security-hardening for <your task and constraints>.`
- Cursor or Claude Code: `/propose-security-hardening <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/plugins/cache/openai-curated/codex-security/11c74d6b/skills/propose-security-hardening`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/codex-security/11c74d6b/skills/propose-security-hardening`.
- Package source: `~/.codex/plugins/cache/openai-curated/codex-security/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-c12a0a1c022a`.
- Skill content SHA-256: `f2ecae1c0c0792df7c6d5ff8e4389bfa4fbb79fe62283ea4aca11a2fdb727b62`.
- Support bundle: `bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-c12a0a1c022a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
