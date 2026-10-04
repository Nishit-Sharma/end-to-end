# threat-model

Use when Codex is already in the threat-modeling phase of a security scan, the user explicitly invokes $threat-model, or the user explicitly asks to create, update, or persist a repository threat model. Do not use as the primary trigger for full PR, commit, branch, patch, or repository scans.

Read the [complete installed instructions](../../bundles/1a1463d2c3102a4d3d9f6789f2188d9852b3e3bf5b17a8e266c9e49914416433/skills/threat-model/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $threat-model for <your task and constraints>.`
- Cursor or Claude Code: `/threat-model <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/threat-model__codex__openai-curated-remote__codex-security__57a58a56`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/codex-security/0.1.31/skills/threat-model`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/codex-security/0.1.31`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-2772514b9bcd`.
- Skill content SHA-256: `924d634bc8e8f5b779a22188e11b55c9b310c8eab7682abdd981a900a3394abc`.
- Support bundle: `1a1463d2c3102a4d3d9f6789f2188d9852b3e3bf5b17a8e266c9e49914416433`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-2772514b9bcd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
