# triage-finding

Use when the user supplies or imports existing security findings, vulnerability reports, or security/vulnerability Jira/Linear tickets from scanners, advisories, GitHub, Atlassian Rovo, Linear, or similar backlog sources and wants static repo-impact triage. Do not use for discovery, duplicate-bug triage, validation, or fixes.

Read the [complete installed instructions](../../bundles/1a1463d2c3102a4d3d9f6789f2188d9852b3e3bf5b17a8e266c9e49914416433/skills/triage-finding/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $triage-finding for <your task and constraints>.`
- Cursor or Claude Code: `/triage-finding <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated-remote/codex-security/skills/triage-finding`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/codex-security/0.1.31/skills/triage-finding`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/codex-security/0.1.31`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-59d6f01b1ac5`.
- Skill content SHA-256: `4cae790008eafa1cf81129a7ff097128748932c63521d9e3474cbe5c10bc82d3`.
- Support bundle: `1a1463d2c3102a4d3d9f6789f2188d9852b3e3bf5b17a8e266c9e49914416433`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-59d6f01b1ac5
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
