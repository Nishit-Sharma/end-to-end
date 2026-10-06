# huggingface-community-evals

Run evaluations for Hugging Face Hub models using inspect-ai and lighteval on local hardware. Use for backend selection, local GPU evals, and choosing between vLLM / Transformers / accelerate. Not for HF Jobs orchestration, model-card PRs, .eval_results publication, or community-evals automation.

Read the [complete installed instructions](../../bundles/ab6058e196942f12f4c215fc137ca86f6b527a8c01e8fb1c095d9edf4dcd7465/skills/community-evals/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $huggingface-community-evals for <your task and constraints>.`
- Cursor or Claude Code: `/huggingface-community-evals <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/hugging-face/skills/community-evals`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/hugging-face/skills/community-evals`.
- Package source: `~/.codex/.tmp/plugins/plugins/hugging-face`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-ac1cc0f8cef9`.
- Skill content SHA-256: `beaa6e21b4ce40d14b7be34dc9bdfe86567032493e2f8551395c1c7ea6462fc7`.
- Support bundle: `ab6058e196942f12f4c215fc137ca86f6b527a8c01e8fb1c095d9edf4dcd7465`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-ac1cc0f8cef9
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
