# git-guardrails-claude-code

Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git operations, add git safety hooks, or block git push/reset in Claude Code.

Read the [complete installed instructions](../../bundles/31626d6b825a0a243322f4e64c9ef1ab7c39e1bbb3f068e054ebbf685dad7751/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $git-guardrails-claude-code for <your task and constraints>.`
- Cursor or Claude Code: `/git-guardrails-claude-code <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/git-guardrails-claude-code`.
- Resolved source: `~/.agents/skills/git-guardrails-claude-code`.
- Package source: `~/.agents/skills/git-guardrails-claude-code`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-f7d5959d81df`.
- Skill content SHA-256: `31626d6b825a0a243322f4e64c9ef1ab7c39e1bbb3f068e054ebbf685dad7751`.
- Support bundle: `31626d6b825a0a243322f4e64c9ef1ab7c39e1bbb3f068e054ebbf685dad7751`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-f7d5959d81df
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
