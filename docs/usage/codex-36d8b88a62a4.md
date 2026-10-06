# search-company-knowledge

Search across company knowledge bases (Confluence, Jira, internal docs) to find and explain internal concepts, processes, and technical details. When an agent needs to: (1) Find or search for information about systems, terminology, processes, deployment, authentication, infrastructure, architecture, or technical concepts, (2) Search internal documentation, knowledge base, company docs, or our docs, (3) Explain what something is, how it works, or look up information, or (4) Synthesize information from multiple sources. Searches in parallel and provides cited answers.

Read the [complete installed instructions](../../bundles/a6180467baba216221b16b09c3058b6dd23095a8d21abc7afa00c9eeb635ebf7/skills/search-company-knowledge/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $search-company-knowledge for <your task and constraints>.`
- Cursor or Claude Code: `/search-company-knowledge <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo/skills/search-company-knowledge`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo/skills/search-company-knowledge`.
- Package source: `~/.codex/.tmp/plugins/plugins/atlassian-rovo`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-36d8b88a62a4`.
- Skill content SHA-256: `f6041e0614d663d970c2f9ce68ca7d58033223fea0dad5254926da7e088970c9`.
- Support bundle: `a6180467baba216221b16b09c3058b6dd23095a8d21abc7afa00c9eeb635ebf7`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-36d8b88a62a4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
