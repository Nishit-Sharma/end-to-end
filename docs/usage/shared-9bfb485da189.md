# split-to-prs

Split current work into small reviewable PRs. Use when the user asks to split a chat, set of changes, branch, or PR.

Read the [complete installed instructions](../../bundles/3bfdd2763374bd9fa3122451e76f82372edc02785192e000badcc52167985e85/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $split-to-prs for <your task and constraints>.`
- Cursor or Claude Code: `/split-to-prs <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/split-to-prs`.
- Resolved source: `~/.cursor/skills-cursor/split-to-prs`.
- Package source: `~/.cursor/skills-cursor/split-to-prs`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-9bfb485da189`.
- Skill content SHA-256: `3bfdd2763374bd9fa3122451e76f82372edc02785192e000badcc52167985e85`.
- Support bundle: `3bfdd2763374bd9fa3122451e76f82372edc02785192e000badcc52167985e85`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-9bfb485da189
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
