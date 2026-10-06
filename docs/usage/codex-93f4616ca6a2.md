# figma-swiftui

SwiftUI ↔ Figma translation. Use whenever the user mentions Swift, SwiftUI, iOS, iPhone, or iPad — in EITHER direction — translating a Figma design into SwiftUI (design → code), or pushing SwiftUI views / screens / tokens back into a Figma file (code → design). Triggers on phrases like 'implement this Figma design in SwiftUI', 'build this screen in Swift', 'push this SwiftUI view to Figma', 'mirror my Swift code in a Figma file', or whenever a Figma URL appears alongside `.swift` files / an `.xcodeproj`. Routes to a direction-specific reference doc; loads alongside `figma-use` for the code → design path.

Read the [complete installed instructions](../../bundles/445245ea6e1edb8bef48142a5a6636a8a6a58475806a3d14ec260039f733a464/skills/figma-swiftui/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-swiftui for <your task and constraints>.`
- Cursor or Claude Code: `/figma-swiftui <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/figma/skills/figma-swiftui`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/figma/skills/figma-swiftui`.
- Package source: `~/.codex/.tmp/plugins/plugins/figma`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-93f4616ca6a2`.
- Skill content SHA-256: `9caa00f3c82d8b770f976bd2d04b248c30c628448695896b6cf80d26d0d67d8d`.
- Support bundle: `445245ea6e1edb8bef48142a5a6636a8a6a58475806a3d14ec260039f733a464`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-93f4616ca6a2
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
