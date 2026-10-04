# write-page

Create or edit requested Page/Space content, or use for prose you have already decided to save as a standalone Markdown file, only if the user did not explicitly request a Markdown file. Honor established formats, destinations, and repository documentation. A selected Page alone does not authorize a write.

Read the [complete installed instructions](../../bundles/5e789dfb54c963c1d60d821168cd80f822011d45cbed51cbdf1611cd79339a9c/skills/write-page/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $write-page for <your task and constraints>.`
- Cursor or Claude Code: `/write-page <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/plugins/cache/openai-curated-remote/pages/0.1.19/skills/write-page`.
- Resolved source: `~/.codex/plugins/cache/openai-curated-remote/pages/0.1.19/skills/write-page`.
- Package source: `~/.codex/plugins/cache/openai-curated-remote/pages/0.1.19`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-b4c79024a5e4`.
- Skill content SHA-256: `3d7894b7b9037ec0fbdbe119f806698657dd4faa29e839bf7f1c6ac268edccbc`.
- Support bundle: `5e789dfb54c963c1d60d821168cd80f822011d45cbed51cbdf1611cd79339a9c`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-b4c79024a5e4
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
