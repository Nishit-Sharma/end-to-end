# signing-entitlements

Inspect macOS signing, entitlements, and Gatekeeper issues. Use when diagnosing code signing, sandbox, hardened runtime, or trust failures.

Read the [complete installed instructions](../../bundles/d3ef434ade49dd71c3ee1090cabf11ef33226cf0af0628fecb716862193b535d/skills/signing-entitlements/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $signing-entitlements for <your task and constraints>.`
- Cursor or Claude Code: `/signing-entitlements <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/build-macos-apps/skills/signing-entitlements`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/build-macos-apps/skills/signing-entitlements`.
- Package source: `~/.codex/.tmp/plugins/plugins/build-macos-apps`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-96e57d4a17cb`.
- Skill content SHA-256: `9021bc8ab0e97cb1db0bf5a7f4252191a95415c05e972108057966a17b8a78be`.
- Support bundle: `d3ef434ade49dd71c3ee1090cabf11ef33226cf0af0628fecb716862193b535d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-96e57d4a17cb
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
