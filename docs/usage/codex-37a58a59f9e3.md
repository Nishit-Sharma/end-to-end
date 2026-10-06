# upgrading-expo

Guidelines for upgrading Expo SDK versions and fixing dependency issues

Read the [complete installed instructions](../../bundles/11c012157da567100895cfb9d4e37306d16a2ce06c3e8846790b9c2fb67e6872/skills/upgrading-expo/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $upgrading-expo for <your task and constraints>.`
- Cursor or Claude Code: `/upgrading-expo <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/expo/skills/upgrading-expo`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/expo/skills/upgrading-expo`.
- Package source: `~/.codex/.tmp/plugins/plugins/expo`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-37a58a59f9e3`.
- Skill content SHA-256: `94532a9fc03680065612b86bc83f790510e37fe7e46e499e23d39ac9dd04b97b`.
- Support bundle: `11c012157da567100895cfb9d4e37306d16a2ce06c3e8846790b9c2fb67e6872`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-37a58a59f9e3
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
