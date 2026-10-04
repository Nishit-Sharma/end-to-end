# propose-security-hardening

Develop evidence-backed structural and architectural security hardening proposals from vulnerability disclosures, supplied findings, incident or assessment documents, source code, or a completed Codex Security scan. Use when a user asks for systemic improvements, alternatives beyond per-finding patches, before-and-after security architecture views, engineering tradeoff analysis, or an implementation-ready plan for a selected hardening option. Also use automatically after a Codex Security scan with reportable findings when the top-level scan workflow requests final-report hardening guidance.

Read the [complete installed instructions](../../bundles/1a1463d2c3102a4d3d9f6789f2188d9852b3e3bf5b17a8e266c9e49914416433/skills/propose-security-hardening/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $propose-security-hardening for <your task and constraints>.`
- Cursor or Claude Code: `/propose-security-hardening <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/propose-security-hardening__codex__openai-curated-remote__codex-security__89e2fe70`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/codex-security/0.1.31/skills/propose-security-hardening`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/codex-security/0.1.31`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-51a9ec3c8094`.
- Skill content SHA-256: `44e0f03fb06e1f1b7bdfb40b6ac640614670c95421d731deb7ec6ae270abd677`.
- Support bundle: `1a1463d2c3102a4d3d9f6789f2188d9852b3e3bf5b17a8e266c9e49914416433`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-51a9ec3c8094
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
