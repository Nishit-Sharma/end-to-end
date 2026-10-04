# code-review

Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/spec asked for?). Runs both reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to \"review since X\".

Read the [complete installed instructions](../../bundles/7d075d6d1b4a557658e2990996257f5f40ad9e99261bdae9361095a5949c4d14/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $code-review for <your task and constraints>.`
- Cursor or Claude Code: `/code-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/code-review`.
- Resolved source: `~/.agents/skills/code-review`.
- Package source: `~/.agents/skills/code-review`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-97cccea49c59`.
- Skill content SHA-256: `7d075d6d1b4a557658e2990996257f5f40ad9e99261bdae9361095a5949c4d14`.
- Support bundle: `7d075d6d1b4a557658e2990996257f5f40ad9e99261bdae9361095a5949c4d14`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-97cccea49c59
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
