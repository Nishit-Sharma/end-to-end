# aiq-research

Use when asked to run deep research or AI-Q research through a reachable NVIDIA AI-Q Blueprint backend. env: - AIQ_SERVER_URL network: - http://localhost:8000 Designed for Claude Code, OpenCode, Codex, and Agent Skills-compatible tools. Requires Python 3.11+ and network access to a running local AI-Q Blueprint server at `http://localhost:8000` by default. Non-local backends must be explicitly trusted by the user and granted by the host tool outside this public skill. version: "2.1.0" author: "NVIDIA AI-Q Blueprint Team <aiq-blueprint@nvidia.com>" github-url: "https://github.com/NVIDIA-AI-Blueprints/aiq" tags: - nvidia - aiq - blueprint - deep-research - research-agents - agent-skills languages: - python - bash domain: "research-agents

Read the [complete installed instructions](../../bundles/0320b1339c074fa2bb0177a7b7c8a9b816c7764975f2540489395145588c3aff/skills/aiq-research/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $aiq-research for <your task and constraints>.`
- Cursor or Claude Code: `/aiq-research <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/nvidia/skills/aiq-research`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/nvidia/skills/aiq-research`.
- Package source: `~/.codex/.tmp/plugins/plugins/nvidia`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-08153ac50a4d`.
- Skill content SHA-256: `1fa5a3bc8af144f33a9983d0ffca372ce678455db9788001f9bf19d5496647b1`.
- Support bundle: `0320b1339c074fa2bb0177a7b7c8a9b816c7764975f2540489395145588c3aff`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-08153ac50a4d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
