# dynamo-interconnect-check

Validate that a Dynamo deployment's NIXL/UCX/NCCL interconnect is ready for disaggregated serving over RDMA/NVLink. Use after recipe-runner brings a deployment up (especially disagg/multi-node) to confirm the KV transport is correct; use troubleshoot for diagnosing already-failed pods.

Read the [complete installed instructions](../../bundles/0320b1339c074fa2bb0177a7b7c8a9b816c7764975f2540489395145588c3aff/skills/dynamo-interconnect-check/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $dynamo-interconnect-check for <your task and constraints>.`
- Cursor or Claude Code: `/dynamo-interconnect-check <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/nvidia/skills/dynamo-interconnect-check`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/nvidia/skills/dynamo-interconnect-check`.
- Package source: `~/.codex/.tmp/plugins/plugins/nvidia`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-1321d05bf70e`.
- Skill content SHA-256: `aaaf8431146f1eff33aff034c699579ee015b4f2d5c45bd67f22c90642c48308`.
- Support bundle: `0320b1339c074fa2bb0177a7b7c8a9b816c7764975f2540489395145588c3aff`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-1321d05bf70e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
