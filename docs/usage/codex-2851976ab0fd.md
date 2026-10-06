# codex-expo-run-actions

Wire Expo projects into the Codex app with project-local run scripts and .codex/environments/environment.toml actions. Use when the user wants the Codex app Run button, build/run actions, action buttons, or a stable Expo start/run workflow from Codex.

Read the [complete installed instructions](../../bundles/11c012157da567100895cfb9d4e37306d16a2ce06c3e8846790b9c2fb67e6872/skills/codex-expo-run-actions/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $codex-expo-run-actions for <your task and constraints>.`
- Cursor or Claude Code: `/codex-expo-run-actions <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/expo/skills/codex-expo-run-actions`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/expo/skills/codex-expo-run-actions`.
- Package source: `~/.codex/.tmp/plugins/plugins/expo`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-2851976ab0fd`.
- Skill content SHA-256: `a5adf176c065efd054d58ee5fb4d559c2e5e8d070d21aac52331c5fab65b527a`.
- Support bundle: `11c012157da567100895cfb9d4e37306d16a2ce06c3e8846790b9c2fb67e6872`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-2851976ab0fd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
