# write-page

Create or edit requested Page/Space content, or use for prose you have already decided to save as a standalone Markdown file, only if the user did not explicitly request a Markdown file. Honor established formats, destinations, and repository documentation. A selected Page alone does not authorize a write.

Read the [complete installed instructions](../../bundles/002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3/skills/write-page/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $write-page for <your task and constraints>.`
- Cursor or Claude Code: `/write-page <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/write-page`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3/skills/write-page`.
- Package source: `~/.local/share/personal-ai-skills/bundles/002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-eaf53bb557df`.
- Skill content SHA-256: `595c3aa86062af378fb5572582a65f658517c07fad5e06dfa8e05731cfa7078d`.
- Support bundle: `002c72c16643995c22bdf34950edee336ebaf107f782d40c49e8712e16630ed3`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-eaf53bb557df
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
