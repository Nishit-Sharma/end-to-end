# figma-swiftui

SwiftUI ↔ Figma translation. Use whenever the user mentions Swift, SwiftUI, iOS, iPhone, or iPad — in EITHER direction — translating a Figma design into SwiftUI (design → code), or pushing SwiftUI views / screens / tokens back into a Figma file (code → design). Triggers on phrases like 'implement this Figma design in SwiftUI', 'build this screen in Swift', 'push this SwiftUI view to Figma', 'mirror my Swift code in a Figma file', or whenever a Figma URL appears alongside `.swift` files / an `.xcodeproj`. Routes to a direction-specific reference doc; loads alongside `figma-use` for the code → design path.

Read the [complete installed instructions](../../bundles/803d987ad6427434b1272b36bb73ab910ec6e9aa12cb6e2df97e9a47f2069d94/skills-figquery/figma-swiftui/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-swiftui for <your task and constraints>.`
- Cursor or Claude Code: `/figma-swiftui <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073/skills-figquery/figma-swiftui`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073/skills-figquery/figma-swiftui`.
- Package source: `~/.cursor/plugins/cache/cursor-public/figma/aaa07946b60797706c131ca50e50ca526a44b073`.
- Upstream repository: https://github.com/figma/mcp-server-guide.
- Stable archive entry: `cursor-84dad407a12c`.
- Skill content SHA-256: `9caa00f3c82d8b770f976bd2d04b248c30c628448695896b6cf80d26d0d67d8d`.
- Support bundle: `803d987ad6427434b1272b36bb73ab910ec6e9aa12cb6e2df97e9a47f2069d94`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-84dad407a12c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
