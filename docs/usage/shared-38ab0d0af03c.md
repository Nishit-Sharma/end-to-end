# upgrading-expo

Guidelines for upgrading Expo SDK versions and fixing dependency issues

Read the [complete installed instructions](../../bundles/11c012157da567100895cfb9d4e37306d16a2ce06c3e8846790b9c2fb67e6872/skills/upgrading-expo/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $upgrading-expo for <your task and constraints>.`
- Cursor or Claude Code: `/upgrading-expo <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/upgrading-expo__codex-cache__openai-curated__expo__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/expo/11c74d6b/skills/upgrading-expo`.
- Package source: `~/.codex/plugins/cache/openai-curated/expo/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-38ab0d0af03c`.
- Skill content SHA-256: `94532a9fc03680065612b86bc83f790510e37fe7e46e499e23d39ac9dd04b97b`.
- Support bundle: `11c012157da567100895cfb9d4e37306d16a2ce06c3e8846790b9c2fb67e6872`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-38ab0d0af03c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


