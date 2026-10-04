# figma-code-connect-components

Connects Figma design components to code components using Code Connect mapping tools. Use when user says "code connect", "connect this component to code", "map this component", "link component to code", "create code connect mapping", or wants to establish mappings between Figma designs and code implementations. For canvas writes via `use_figma`, use `figma-use`.

Read the [complete installed instructions](../../bundles/890b1c3613e7be6ef330e250dc557814c4ac1d8f7c1973af6e09e7659e3550be/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-code-connect-components for <your task and constraints>.`
- Cursor or Claude Code: `/figma-code-connect-components <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/figma-code-connect-components`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/figma-code-connect-components`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/figma-code-connect-components`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-5c840e5db3b7`.
- Skill content SHA-256: `890b1c3613e7be6ef330e250dc557814c4ac1d8f7c1973af6e09e7659e3550be`.
- Support bundle: `890b1c3613e7be6ef330e250dc557814c4ac1d8f7c1973af6e09e7659e3550be`.
- Notices: `LICENSE.TXT`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-5c840e5db3b7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
