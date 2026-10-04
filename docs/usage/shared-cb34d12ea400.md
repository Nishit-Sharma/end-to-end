# shadcn

Manages shadcn components and projects — adding, searching, fixing, debugging, styling, and composing UI. Provides project context, component docs, and usage examples. Applies when working with shadcn/ui, component registries, presets, --preset codes, or any project with a components.json file. Also triggers for "shadcn init", "create an app with --preset", or "switch to --preset".

Read the [complete installed instructions](../../bundles/c627c3c3f41a866ed9601c9bbd61db1c4c5d311fa4ce3cafe2c9c1b35d0de319/skills/shadcn/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $shadcn for <your task and constraints>.`
- Cursor or Claude Code: `/shadcn <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/shadcn__cursor-plugin__cache__cursor-public__shadcn__10f1717a3e2a3c16cfbd43877c1e44063d9d749a`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/shadcn/10f1717a3e2a3c16cfbd43877c1e44063d9d749a/skills/shadcn`.
- Package source: `~/.cursor/plugins/cache/cursor-public/shadcn/10f1717a3e2a3c16cfbd43877c1e44063d9d749a`.
- Upstream repository: https://github.com/shadcn-ui/ui.
- Stable archive entry: `shared-cb34d12ea400`.
- Skill content SHA-256: `25aede7f7b1645e838986d80bea99fe2dd4229acab26030e0f64926752047afe`.
- Support bundle: `c627c3c3f41a866ed9601c9bbd61db1c4c5d311fa4ce3cafe2c9c1b35d0de319`.
- Notices: `LICENSE.md`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-cb34d12ea400
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


