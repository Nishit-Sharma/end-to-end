# ponytail-help

Quick-reference card for all ponytail modes, skills, and commands. One-shot display, not a persistent mode. Trigger: /ponytail-help, "ponytail help", "what ponytail commands", "how do I use ponytail".

Read the [complete installed instructions](../../bundles/498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da/skills/ponytail-help/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-help for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-help <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/plugins/cache/ponytail/ponytail/4.13.0/skills/ponytail-help`.
- Resolved source: `~/.codex/plugins/cache/ponytail/ponytail/4.13.0/skills/ponytail-help`.
- Package source: `~/.codex/plugins/cache/ponytail/ponytail/4.13.0`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `codex-5a50b5ae9e84`.
- Skill content SHA-256: `eec976208f322468a5a260548eddac4505beffff5d8b2f552829a1308275670a`.
- Support bundle: `498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-5a50b5ae9e84
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
