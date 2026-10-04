# ask-matt

Ask which skill or flow fits your situation. A router over the skills in this repo.

Read the [complete installed instructions](../../bundles/26af9185c22e05d91dd7a5a81b6469cd85ec87f200e0bfedf9b982970ac4b584/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ask-matt for <your task and constraints>.`
- Cursor or Claude Code: `/ask-matt <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/ask-matt`.
- Resolved source: `~/.agents/skills/ask-matt`.
- Package source: `~/.agents/skills/ask-matt`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-6cf02c5160ef`.
- Skill content SHA-256: `26af9185c22e05d91dd7a5a81b6469cd85ec87f200e0bfedf9b982970ac4b584`.
- Support bundle: `26af9185c22e05d91dd7a5a81b6469cd85ec87f200e0bfedf9b982970ac4b584`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-6cf02c5160ef
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
