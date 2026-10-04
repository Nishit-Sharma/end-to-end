# security-scan

Use for a standard, single-pass security audit of an entire repository or a scoped path, package, folder, or submodule with no diff to review. This is the default repository scan. Do not use for PR, commit, branch, or working-tree diffs, or for deep, multi-pass scans.

Read the [complete installed instructions](../../bundles/1a1463d2c3102a4d3d9f6789f2188d9852b3e3bf5b17a8e266c9e49914416433/skills/security-scan/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $security-scan for <your task and constraints>.`
- Cursor or Claude Code: `/security-scan <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated-remote/codex-security/skills/security-scan`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/codex-security/0.1.31/skills/security-scan`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/codex-security/0.1.31`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-6cce5cbe4b0b`.
- Skill content SHA-256: `c3351b293ce9a409b480e15b30d9e6660773de95ffa8f19e10286dc7184f2a30`.
- Support bundle: `1a1463d2c3102a4d3d9f6789f2188d9852b3e3bf5b17a8e266c9e49914416433`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-6cce5cbe4b0b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
