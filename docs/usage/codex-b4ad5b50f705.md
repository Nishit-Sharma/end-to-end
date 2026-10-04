# triage-finding

Use when the user supplies or imports existing security findings, vulnerability reports, or security/vulnerability Jira/Linear tickets from scanners, advisories, GitHub, Atlassian Rovo, Linear, or similar backlog sources and wants static repo-impact triage. Do not use for discovery, duplicate-bug triage, validation, or fixes.

Read the [complete installed instructions](../../bundles/bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692/skills/triage-finding/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $triage-finding for <your task and constraints>.`
- Cursor or Claude Code: `/triage-finding <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated/codex-security/skills/triage-finding`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/codex-security/11c74d6b/skills/triage-finding`.
- Package source: `~/.codex/plugins/cache/openai-curated/codex-security/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-b4ad5b50f705`.
- Skill content SHA-256: `f0eeb125108337bb389220cfd7ee3100eda13b7db7f9754b95e24e0b967d5e6f`.
- Support bundle: `bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-b4ad5b50f705
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
