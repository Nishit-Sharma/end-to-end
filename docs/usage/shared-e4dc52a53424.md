# figma-use

**MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call `use_figma` directly without loading this skill first. Skipping it causes common, hard-to-debug failures. Trigger whenever the user wants to perform a write action or a unique read action that requires JavaScript execution in the Figma file context — e.g. create/edit/delete nodes, set up variables or tokens, build components and variants, modify auto-layout or fills, bind variables to properties, or inspect file structure programmatically.

Read the [complete installed instructions](../../bundles/4b243aa17b02861affd45d86686a9b785f6dac3c7a175ed714b9784b2b54e593/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-use for <your task and constraints>.`
- Cursor or Claude Code: `/figma-use <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/figma-use__source____Users__sharm1__.codex__vendor_imports__skills__skills__.curated`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/figma-use`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/figma-use`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-e4dc52a53424`.
- Skill content SHA-256: `4b243aa17b02861affd45d86686a9b785f6dac3c7a175ed714b9784b2b54e593`.
- Support bundle: `4b243aa17b02861affd45d86686a9b785f6dac3c7a175ed714b9784b2b54e593`.
- Notices: `LICENSE.TXT`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-e4dc52a53424
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


