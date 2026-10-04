# finding-discovery

Use when Codex is already in the finding-discovery phase of a security scan or the user explicitly asks to discover candidate security findings in a repository or code change. Do not use as the primary trigger for full PR, commit, branch, patch, or repository scans.

Read the [complete installed instructions](../../bundles/1a1463d2c3102a4d3d9f6789f2188d9852b3e3bf5b17a8e266c9e49914416433/skills/finding-discovery/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $finding-discovery for <your task and constraints>.`
- Cursor or Claude Code: `/finding-discovery <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/finding-discovery__codex__openai-curated-remote__codex-security__d6736084`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/codex-security/0.1.31/skills/finding-discovery`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/codex-security/0.1.31`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-738db9a6c6ae`.
- Skill content SHA-256: `b51885d9c3f0f00bab54e4a028f66131f33bbfdea5fc5832c080cd881759324a`.
- Support bundle: `1a1463d2c3102a4d3d9f6789f2188d9852b3e3bf5b17a8e266c9e49914416433`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-738db9a6c6ae
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
