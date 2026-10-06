# huggingface-jobs

This skill should be used when users want to run any workload on Hugging Face Jobs infrastructure. Covers UV scripts, Docker-based jobs, hardware selection, cost estimation, authentication with tokens, secrets management, timeout configuration, and result persistence. Designed for general-purpose compute workloads including data processing, inference, experiments, batch jobs, and any Python-based tasks. Should be invoked for tasks involving cloud compute, GPU workloads, or when users mention running jobs on Hugging Face infrastructure without local setup.

Read the [complete installed instructions](../../bundles/ab6058e196942f12f4c215fc137ca86f6b527a8c01e8fb1c095d9edf4dcd7465/skills/jobs/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $huggingface-jobs for <your task and constraints>.`
- Cursor or Claude Code: `/huggingface-jobs <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/huggingface-jobs`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/hugging-face/skills/jobs`.
- Package source: `~/.codex/.tmp/plugins/plugins/hugging-face`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-d4fdee999edd`.
- Skill content SHA-256: `315e76461ad156334f9c63c9070dc49fcb7fdf9ca2f55278cdad1ffced5ccc0a`.
- Support bundle: `ab6058e196942f12f4c215fc137ca86f6b527a8c01e8fb1c095d9edf4dcd7465`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-d4fdee999edd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
