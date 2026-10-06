# figma-implement-motion

Translates Figma motion and animations into production-ready application code. Use when implementing animation/motion from a Figma design — user mentions "implement this motion", "add animation from Figma", "animate this component", provides a Figma URL whose node is animated, or when `get_design_context` returns motion data or instructs you to call `get_motion_context`.

Read the [complete installed instructions](../../bundles/445245ea6e1edb8bef48142a5a6636a8a6a58475806a3d14ec260039f733a464/skills/figma-implement-motion/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-implement-motion for <your task and constraints>.`
- Cursor or Claude Code: `/figma-implement-motion <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/figma/skills/figma-implement-motion`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/figma/skills/figma-implement-motion`.
- Package source: `~/.codex/.tmp/plugins/plugins/figma`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-ceba8a24239a`.
- Skill content SHA-256: `61dd6f66f43a1fe4b77c64c85ee57f7afd9618f7f56e62bf944aae1b39e33b5e`.
- Support bundle: `445245ea6e1edb8bef48142a5a6636a8a6a58475806a3d14ec260039f733a464`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-ceba8a24239a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
