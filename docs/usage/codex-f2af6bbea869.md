# google-slides

Route Google Slides authoring requests and derive a design system from a native template or reference deck. Use this skill when the user provides an existing native Google Slides deck as a template, reference, or prior-period source, or asks to edit, update, repair, restyle, or clean up an existing native Google Slides deck. Use the Presentations skill instead for net-new presentation creation when no existing native Google Slides deck must be followed.

Read the [complete installed instructions](../../bundles/0c979fce0a9b4f68f9b1e77997f330a340f8a2635e7da080fa573e68deb02698/skills/google-slides/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $google-slides for <your task and constraints>.`
- Cursor or Claude Code: `/google-slides <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/plugin-sources/codex/openai-curated-remote/google-drive/skills/google-slides`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/google-drive/0.1.16/skills/google-slides`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/google-drive/0.1.16`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-f2af6bbea869`.
- Skill content SHA-256: `4d67c807628e7d3763301ca1744734f18858fd1ee7ad69d561a0fe07cf9d0354`.
- Support bundle: `0c979fce0a9b4f68f9b1e77997f330a340f8a2635e7da080fa573e68deb02698`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-f2af6bbea869
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
