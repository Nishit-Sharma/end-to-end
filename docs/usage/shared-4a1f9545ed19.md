# figma-create-new-file

Create a new blank Figma file. Use when the user wants to create a new Figma design or FigJam file, or when you need a new file before calling use_figma. Handles plan resolution via whoami if needed. Usage — /figma-create-new-file [editorType] [fileName] (e.g. /figma-create-new-file figjam My Whiteboard)

Read the [complete installed instructions](../../bundles/e73f14cde76fa3e73c07667707508b56ae0e846b9bc88f5485a6681f8b3da2bd/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-create-new-file for <your task and constraints>.`
- Cursor or Claude Code: `/figma-create-new-file <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/figma-create-new-file__source____Users__sharm1__.codex__vendor_imports__skills__skills__.curated`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/figma-create-new-file`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/figma-create-new-file`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-4a1f9545ed19`.
- Skill content SHA-256: `e73f14cde76fa3e73c07667707508b56ae0e846b9bc88f5485a6681f8b3da2bd`.
- Support bundle: `e73f14cde76fa3e73c07667707508b56ae0e846b9bc88f5485a6681f8b3da2bd`.
- Notices: `LICENSE.TXT`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-4a1f9545ed19
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


