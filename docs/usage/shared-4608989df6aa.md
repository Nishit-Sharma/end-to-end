# latex-compile

Compile a TeX project from Codex, trying bundled Tectonic for simple projects and falling back to detected TeX Live or MacTeX when needed.

Read the [complete installed instructions](../../bundles/e7910097d63e1e9c7dc0e2666ad7c7cba48d74ba4023608c8448c775685760d8/skills/latex-compile/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $latex-compile for <your task and constraints>.`
- Cursor or Claude Code: `/latex-compile <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/latex-compile__codex-bundled__openai-bundled__plugins__latex`.
- Resolved source: `~/.codex/plugins/cache/openai-bundled/latex/0.2.8/skills/latex-compile`.
- Package source: `~/.codex/plugins/cache/openai-bundled/latex/0.2.8`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-4608989df6aa`.
- Skill content SHA-256: `9f4ad45f9297d77c37e04c73969f4acc4e6c60158aeb9ebde291bf1415ac5968`.
- Support bundle: `e7910097d63e1e9c7dc0e2666ad7c7cba48d74ba4023608c8448c775685760d8`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-4608989df6aa
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
