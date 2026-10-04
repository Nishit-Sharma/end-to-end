# figma-use

**MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call `use_figma` directly without loading this skill first. Skipping it causes common, hard-to-debug failures. Trigger whenever the user wants to perform a write action or a unique read action that requires JavaScript execution in the Figma file context — e.g. create/edit/delete nodes, set up variables or tokens, build components and variants, modify auto-layout or fills, bind variables to properties, or inspect file structure programmatically.

Read the [complete installed instructions](../../bundles/445245ea6e1edb8bef48142a5a6636a8a6a58475806a3d14ec260039f733a464/skills/figma-use/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-use for <your task and constraints>.`
- Cursor or Claude Code: `/figma-use <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/figma-use`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/figma/skills/figma-use`.
- Package source: `~/.codex/.tmp/plugins/plugins/figma`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-37db34ad5935`.
- Skill content SHA-256: `c654b07ca646d71ea29dabf696c0318182e179c69d66af784ed36288caa78d02`.
- Support bundle: `445245ea6e1edb8bef48142a5a6636a8a6a58475806a3d14ec260039f733a464`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-37db34ad5935
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


