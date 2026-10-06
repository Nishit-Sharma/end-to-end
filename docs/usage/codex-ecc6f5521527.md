# android-emulator-qa

Use when validating Android feature flows in an emulator with adb-driven launch, input, UI-tree inspection, screenshots, and logcat capture.

Read the [complete installed instructions](../../bundles/e2ce31383fb6607741004793e2439d98eb55fd2fd75fde64c9fd30361c2cedf5/skills/android-emulator-qa/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $android-emulator-qa for <your task and constraints>.`
- Cursor or Claude Code: `/android-emulator-qa <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/test-android-apps/skills/android-emulator-qa`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/test-android-apps/skills/android-emulator-qa`.
- Package source: `~/.codex/.tmp/plugins/plugins/test-android-apps`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-ecc6f5521527`.
- Skill content SHA-256: `5237ddb250f341ec8dad8c83b732d04537903730f7a1ec709ea5f142d69ee964`.
- Support bundle: `e2ce31383fb6607741004793e2439d98eb55fd2fd75fde64c9fd30361c2cedf5`.
- Notices: `skills/android-emulator-qa/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-ecc6f5521527
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
