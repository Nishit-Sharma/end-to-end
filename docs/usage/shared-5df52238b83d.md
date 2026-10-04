# huggingface-llm-trainer

This skill should be used when users want to train or fine-tune language models using TRL (Transformer Reinforcement Learning) on Hugging Face Jobs infrastructure. Covers SFT, DPO, GRPO and reward modeling training methods, plus GGUF conversion for local deployment. Includes guidance on the TRL Jobs package, UV scripts with PEP 723 format, dataset preparation and validation, hardware selection, cost estimation, Trackio monitoring, Hub authentication, and model persistence. Should be invoked for tasks involving cloud GPU training, GGUF conversion, or when users mention training on Hugging Face Jobs without local GPU setup.

Read the [complete installed instructions](../../bundles/ab6058e196942f12f4c215fc137ca86f6b527a8c01e8fb1c095d9edf4dcd7465/skills/llm-trainer/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $huggingface-llm-trainer for <your task and constraints>.`
- Cursor or Claude Code: `/huggingface-llm-trainer <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/huggingface-llm-trainer`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/hugging-face/skills/llm-trainer`.
- Package source: `~/.codex/.tmp/plugins/plugins/hugging-face`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-5df52238b83d`.
- Skill content SHA-256: `1ac1085a637421f41f2a643f5867a2aef30c4fbf73d0a72e6b867488a00218f7`.
- Support bundle: `ab6058e196942f12f4c215fc137ca86f6b527a8c01e8fb1c095d9edf4dcd7465`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-5df52238b83d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
