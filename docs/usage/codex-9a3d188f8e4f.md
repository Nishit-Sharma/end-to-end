# ponytail-review

Code review focused exclusively on over-engineering. Finds what to delete: reinvented standard library, unneeded dependencies, speculative abstractions, dead flexibility. One line per finding: location, what to cut, what replaces it. Use when the user says "review for over-engineering", "what can we delete", "is this over-engineered", "simplify review", or invokes /ponytail-review. Complements correctness-focused review, this one only hunts complexity.

Read the [complete installed instructions](../../bundles/936bb6985cf444c50961042e1d20e4c40edf51422e9a260d7ef195794647fb72/skills/ponytail-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-review for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0/skills/ponytail-review`.
- Resolved source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0/skills/ponytail-review`.
- Package source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `codex-9a3d188f8e4f`.
- Skill content SHA-256: `0b65025db003f8da5f5a5efd57f6f79682632bbb12978a4c77d8dd871b359a12`.
- Support bundle: `936bb6985cf444c50961042e1d20e4c40edf51422e9a260d7ef195794647fb72`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-9a3d188f8e4f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


