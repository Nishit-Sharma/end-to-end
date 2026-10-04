# texlive-runtime-installer

Detect existing TeX Live or MacTeX first, then optionally install a Codex-managed full TeX Live runtime only when no existing TeX Live installation is detected.

Read the [complete installed instructions](../../bundles/e7910097d63e1e9c7dc0e2666ad7c7cba48d74ba4023608c8448c775685760d8/skills/texlive-runtime-installer/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $texlive-runtime-installer for <your task and constraints>.`
- Cursor or Claude Code: `/texlive-runtime-installer <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-bundled/latex/skills/texlive-runtime-installer`.
- Resolved source: `~/.codex/plugins/cache/openai-bundled/latex/0.2.8/skills/texlive-runtime-installer`.
- Package source: `~/.codex/plugins/cache/openai-bundled/latex/0.2.8`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-41cc23cbf67e`.
- Skill content SHA-256: `5a891520f0624e7570b6799a3a2d4106a0d015eeb06de31aa4c71d345c90dc54`.
- Support bundle: `e7910097d63e1e9c7dc0e2666ad7c7cba48d74ba4023608c8448c775685760d8`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-41cc23cbf67e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
