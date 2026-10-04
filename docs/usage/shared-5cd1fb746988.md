# code-review

Reviews code changes using CodeRabbit AI. Use when user asks for code review, PR feedback, code quality checks, security issues, or requests fix-review cycles.

Read the [complete installed instructions](../../bundles/344006055f75bf343bd5b3b5dcd88d70e86f22b1559eca1054d54abeffa051cd/skills/coderabbit-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $code-review for <your task and constraints>.`
- Cursor or Claude Code: `/code-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/code-review__codex-plugin__coderabbit`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/coderabbit/skills/coderabbit-review`.
- Package source: `~/.codex/.tmp/plugins/plugins/coderabbit`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-5cd1fb746988`.
- Skill content SHA-256: `ad9ce79fa4ebfe96d7a4a9b4789878584cd48d35184451a1cc53524fabbb9971`.
- Support bundle: `344006055f75bf343bd5b3b5dcd88d70e86f22b1559eca1054d54abeffa051cd`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-5cd1fb746988
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
