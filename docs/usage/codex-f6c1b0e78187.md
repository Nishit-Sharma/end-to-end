# ponytail-gain

Show ponytail's measured impact as a compact scoreboard: less code, less cost, more speed, from the benchmark medians. One-shot display, not a persistent mode, and not a per-repo number. Trigger: /ponytail-gain, "ponytail gain", "what does ponytail save", "show ponytail impact", "ponytail scoreboard".

Read the [complete installed instructions](../../bundles/936bb6985cf444c50961042e1d20e4c40edf51422e9a260d7ef195794647fb72/skills/ponytail-gain/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-gain for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-gain <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0/skills/ponytail-gain`.
- Resolved source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0/skills/ponytail-gain`.
- Package source: `~/.codex/plugins/cache/ponytail/ponytail/1.0.0`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `codex-f6c1b0e78187`.
- Skill content SHA-256: `6d39ad03abee0d2a69b1706e424802b3ae84deb1a350a8612bc26c0b542faabf`.
- Support bundle: `936bb6985cf444c50961042e1d20e4c40edf51422e9a260d7ef195794647fb72`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-f6c1b0e78187
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


