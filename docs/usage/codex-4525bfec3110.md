# imagegen

Generate or edit raster images when the task benefits from AI-created bitmap visuals such as photos, illustrations, textures, sprites, mockups, or transparent-background cutouts. Use when Codex should create a brand-new image, transform an existing image, or derive visual variants from references, and the output should be a bitmap asset rather than repo-native code or vector. Do not use when the task is better handled by editing existing SVG/vector/code-native assets, extending an established icon or logo system, or building the visual directly in HTML/CSS/canvas.

Read the [complete installed instructions](../../bundles/457b5ca0a6d4c291bc670d4602d4e66a04e51920832efdbe87bc4550eac8360c/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $imagegen for <your task and constraints>.`
- Cursor or Claude Code: `/imagegen <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/skills/.system/imagegen`.
- Resolved source: `~/.codex/skills/.system/imagegen`.
- Package source: `~/.codex/skills/.system/imagegen`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-4525bfec3110`.
- Skill content SHA-256: `457b5ca0a6d4c291bc670d4602d4e66a04e51920832efdbe87bc4550eac8360c`.
- Support bundle: `457b5ca0a6d4c291bc670d4602d4e66a04e51920832efdbe87bc4550eac8360c`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-4525bfec3110
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a host-managed built-in. Prefer the built-in from the destination app; this archived copy documents the installed version.
