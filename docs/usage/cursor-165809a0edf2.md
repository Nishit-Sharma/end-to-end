# figma-generate-design

Use this skill alongside figma-use when the task involves translating an application page, view, or multi-section layout into Figma. Triggers: 'write to Figma', 'create in Figma from code', 'push page to Figma', 'take this app/page and build it in Figma', 'create a screen', 'build a landing page in Figma', 'update the Figma screen to match code', 'convert this modal/dialog/drawer/panel to Figma'. This is the preferred workflow skill whenever the user wants to build or update a full page, modal, dialog, drawer, sidebar, panel, or any composed multi-section view in Figma from code or a description. Discovers design system components, variables, and styles from Code Connect files, existing screens, and library search, then imports them and assembles views incrementally section-by-section using design system tokens instead of hardcoded values.

Read the [complete installed instructions](../../bundles/803d987ad6427434b1272b36bb73ab910ec6e9aa12cb6e2df97e9a47f2069d94/skills-figquery/figma-generate-design/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-generate-design for <your task and constraints>.`
- Cursor or Claude Code: `/figma-generate-design <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073/skills-figquery/figma-generate-design`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073/skills-figquery/figma-generate-design`.
- Package source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073`.
- Upstream repository: https://github.com/figma/mcp-server-guide.
- Stable archive entry: `cursor-165809a0edf2`.
- Skill content SHA-256: `536d5952815aa5574caf6403cb0006aa8d77cbfd8cad931af3810bf23082a6e7`.
- Support bundle: `803d987ad6427434b1272b36bb73ab910ec6e9aa12cb6e2df97e9a47f2069d94`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-165809a0edf2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
