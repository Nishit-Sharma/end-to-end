# create-pet

Create, repair, validate, preview, upload, or activate an animated v2 pet in ChatGPT Work mode from a character idea, brand cue, or reference image. Use for new ChatGPT Pets, custom mascots, non-pixel styles, and unattached sprite sheets requiring nine animation states plus sixteen look directions. Preserve Library artifacts and Pets MCP lifecycle behavior. Exclude real pets, standalone images, and other-app pets; clarify before invoking.

Read the [complete installed instructions](../../bundles/2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840/skills/create-pet/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $create-pet for <your task and constraints>.`
- Cursor or Claude Code: `/create-pet <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/create-pet`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840/skills/create-pet`.
- Package source: `~/.local/share/personal-ai-skills/bundles/2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-78df1fc718ef`.
- Skill content SHA-256: `4abb4403ed66ce01245ebd11fd0ced861a34bc148ac8f54587e88b84f2e4d121`.
- Support bundle: `2f1e59f622ebce341efb8d0218bbbea14bf65506d57d5bd65b6e605a8c635840`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-78df1fc718ef
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
