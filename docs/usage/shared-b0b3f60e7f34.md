# figma-use

**MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call `use_figma` directly without loading this skill first. Skipping it causes common, hard-to-debug failures. Trigger whenever the user wants to perform a write action or a unique read action that requires JavaScript execution in the Figma file context — e.g. create/edit/delete nodes, set up variables or tokens, build components and variants, modify auto-layout or fills, bind variables to properties, or inspect file structure programmatically.

Read the [complete installed instructions](../../bundles/7ed0ed04249aa4465b5b8af6fabd7919ecc5beda021a804f5c564b6d553acb20/skills/figma-use/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-use for <your task and constraints>.`
- Cursor or Claude Code: `/figma-use <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/figma-use__cursor-plugin__cache__cursor-public__figma__7f6562c4900fafb46e5e8fd3cc8ced954779bab3`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1/skills/figma-use`.
- Package source: `~/.cursor/plugins/cache/cursor-public/figma/f0493295acf5f7cbdebcbcc483c06de814420cb1`.
- Upstream repository: https://github.com/figma/mcp-server-guide.
- Stable archive entry: `shared-b0b3f60e7f34`.
- Skill content SHA-256: `c0ec29c478d48362bae3b0bcec6d588aacda79e38cbbd4f604ad9af72e65ceca`.
- Support bundle: `7ed0ed04249aa4465b5b8af6fabd7919ecc5beda021a804f5c564b6d553acb20`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-b0b3f60e7f34
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
