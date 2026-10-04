# figma-create-new-file

Always use this skill when the user wants to create a new Figma Design, FigJam, or Slides file. You MUST invoke this skill BEFORE every `create_new_file` tool call.

Read the [complete installed instructions](../../bundles/803d987ad6427434b1272b36bb73ab910ec6e9aa12cb6e2df97e9a47f2069d94/skills-figquery/figma-create-new-file/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-create-new-file for <your task and constraints>.`
- Cursor or Claude Code: `/figma-create-new-file <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073/skills-figquery/figma-create-new-file`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073/skills-figquery/figma-create-new-file`.
- Package source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073`.
- Upstream repository: https://github.com/figma/mcp-server-guide.
- Stable archive entry: `cursor-d433e8cbed12`.
- Skill content SHA-256: `64dfb616ae05e630821d94b5f9f86149b8f864cf7873f4e68d32ddbace6ff173`.
- Support bundle: `803d987ad6427434b1272b36bb73ab910ec6e9aa12cb6e2df97e9a47f2069d94`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-d433e8cbed12
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
