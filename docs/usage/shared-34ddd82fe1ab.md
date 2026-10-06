# ponytail-review

Code review focused exclusively on over-engineering. Finds what to delete: reinvented standard library, unneeded dependencies, speculative abstractions, dead flexibility. One line per finding: location, what to cut, what replaces it. Use when the user says "review for over-engineering", "what can we delete", "is this over-engineered", "simplify review", or invokes /ponytail-review. Complements correctness-focused review, this one only hunts complexity.

Read the [complete installed instructions](../../bundles/498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da/skills/ponytail-review/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-review for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/ponytail-review__codex-cache__ponytail__ponytail__4.9.0`.
- Resolved source: `~/.codex/plugins/cache/ponytail/ponytail/4.13.0/skills/ponytail-review`.
- Package source: `~/.codex/plugins/cache/ponytail/ponytail/4.13.0`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-34ddd82fe1ab`.
- Skill content SHA-256: `643b483ff40b3b460d6327939960474987022776da6fce2f643fbfeca1ab4fdd`.
- Support bundle: `498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-34ddd82fe1ab
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
