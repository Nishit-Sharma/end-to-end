# ponytail-review

Review a diff for over-engineering. Finds what to delete: reinvented stdlib, needless deps, speculative abstractions. One line per finding.

Read the [complete installed instructions](../../bundles/89f4a7645f82ec8595f94c66da15e6abf0041949ba999f7371c10547e46fb7ab/.openclaw/skills/ponytail-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-review for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/ponytail-review`.
- Resolved source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0/.openclaw/skills/ponytail-review`.
- Package source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-8dfed670a1ba`.
- Skill content SHA-256: `5a8936546100f6d055d897ab1bcd68a7feadb928435283c82b436537d0011c98`.
- Support bundle: `89f4a7645f82ec8595f94c66da15e6abf0041949ba999f7371c10547e46fb7ab`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-8dfed670a1ba
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


