# vulnerability-writeup

Write up vulnerabilities from disclosure documents, rough notes, supplied findings, PoCs, source code, or Codex Security scan output into polished, self-contained, source-backed reports. Use for one vulnerability or a disclosure campaign; a Codex Security scan is optional.

Read the [complete installed instructions](../../bundles/bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692/skills/vulnerability-writeup/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $vulnerability-writeup for <your task and constraints>.`
- Cursor or Claude Code: `/vulnerability-writeup <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/vulnerability-writeup__codex-cache__openai-curated__codex-security__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/codex-security/11c74d6b/skills/vulnerability-writeup`.
- Package source: `~/.codex/plugins/cache/openai-curated/codex-security/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-3c666ed52bc7`.
- Skill content SHA-256: `1bf9d86e02c319f5474beada54812c5532c36618f2e9adfafa9fdb77d4b8fa93`.
- Support bundle: `bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-3c666ed52bc7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
