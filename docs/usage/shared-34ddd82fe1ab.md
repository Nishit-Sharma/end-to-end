# ponytail-review

Code review focused exclusively on over-engineering. Finds what to delete: reinvented standard library, unneeded dependencies, speculative abstractions, dead flexibility. One line per finding: location, what to cut, what replaces it. Use when the user says "review for over-engineering", "what can we delete", "is this over-engineered", "simplify review", or invokes /ponytail-review. Complements correctness-focused review, this one only hunts complexity.

Read the [complete installed instructions](../../bundles/89f4a7645f82ec8595f94c66da15e6abf0041949ba999f7371c10547e46fb7ab/skills/ponytail-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-review for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/ponytail-review__codex-cache__ponytail__ponytail__4.9.0`.
- Resolved source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0/skills/ponytail-review`.
- Package source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-34ddd82fe1ab`.
- Skill content SHA-256: `0b65025db003f8da5f5a5efd57f6f79682632bbb12978a4c77d8dd871b359a12`.
- Support bundle: `89f4a7645f82ec8595f94c66da15e6abf0041949ba999f7371c10547e46fb7ab`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-34ddd82fe1ab
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


