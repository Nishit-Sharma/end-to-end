# huggingface-papers

Look up and read Hugging Face paper pages in markdown, and use the papers API for structured metadata such as authors, linked models/datasets/spaces, Github repo and project page. Use when the user shares a Hugging Face paper page URL, an arXiv URL or ID, or asks to summarize, explain, or analyze an AI research paper.

Read the [complete installed instructions](../../bundles/ab6058e196942f12f4c215fc137ca86f6b527a8c01e8fb1c095d9edf4dcd7465/skills/papers/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $huggingface-papers for <your task and constraints>.`
- Cursor or Claude Code: `/huggingface-papers <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/hugging-face/skills/papers`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/hugging-face/skills/papers`.
- Package source: `~/.codex/.tmp/plugins/plugins/hugging-face`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-5109fc2eec86`.
- Skill content SHA-256: `ffde07f3b70f9094755b456839e0d599b20e39992361e1089fb28c54449f392a`.
- Support bundle: `ab6058e196942f12f4c215fc137ca86f6b527a8c01e8fb1c095d9edf4dcd7465`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-5109fc2eec86
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
