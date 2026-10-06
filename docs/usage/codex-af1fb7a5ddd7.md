# security-scan

Use for a standard, single-pass security audit of an entire repository or a scoped path, package folder, or submodule with no diff to review.  This is the default repository scan.  Do not use for PR/commit/branch/working-tree diffs, or for deep, multi-pass, or variance-reducing scans.

Read the [complete installed instructions](../../bundles/bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692/skills/security-scan/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $security-scan for <your task and constraints>.`
- Cursor or Claude Code: `/security-scan <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/codex-security/skills/security-scan`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/codex-security/skills/security-scan`.
- Package source: `~/.codex/.tmp/plugins/plugins/codex-security`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-af1fb7a5ddd7`.
- Skill content SHA-256: `62015854283f7174ce5bd315dc8468162b7d5a104f289469d891e1c7fe342024`.
- Support bundle: `bd5aa6f4f2f761c142df15c633703daba7a05ae90feefdc5a69f56eb267b5692`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-af1fb7a5ddd7
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
