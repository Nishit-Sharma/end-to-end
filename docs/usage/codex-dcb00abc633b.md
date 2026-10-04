# maintain-space

Reconcile new evidence into existing ChatGPT Pages or a Space when the user requests upkeep. For a direct text correction, use write-page. Do not use for ordinary chat drafts, writing, or advice, or treat a selected Page as a request to save. Schedule future upkeep only when requested.

Read the [complete installed instructions](../../bundles/5e789dfb54c963c1d60d821168cd80f822011d45cbed51cbdf1611cd79339a9c/skills/maintain-space/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $maintain-space for <your task and constraints>.`
- Cursor or Claude Code: `/maintain-space <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/plugins/cache/openai-curated-remote/pages/0.1.19/skills/maintain-space`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/pages/0.1.19/skills/maintain-space`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/pages/0.1.19`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-dcb00abc633b`.
- Skill content SHA-256: `78ff7b824c8e03bd18957ff79da4f743f286f2c02af1aa348f2443df402c467f`.
- Support bundle: `5e789dfb54c963c1d60d821168cd80f822011d45cbed51cbdf1611cd79339a9c`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-dcb00abc633b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
