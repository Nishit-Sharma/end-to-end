# ponytail-review

Review a diff for over-engineering. Finds what to delete: reinvented stdlib, needless deps, speculative abstractions. One line per finding.

Read the [complete installed instructions](../../bundles/498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da/.openclaw/skills/ponytail-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-review for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/ponytail-review`.
- Resolved source: `~/.codex/plugins/cache/ponytail/ponytail/4.13.0/.openclaw/skills/ponytail-review`.
- Package source: `~/.codex/plugins/cache/ponytail/ponytail/4.13.0`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `claude-d9de818a957e`.
- Skill content SHA-256: `4ed4feb1091949a0aab6ee33d978df070d34333f93ffde9ca8caa92ec0bef5d4`.
- Support bundle: `498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-d9de818a957e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
