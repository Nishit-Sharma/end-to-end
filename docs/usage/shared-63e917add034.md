# ponytail-gain

Show ponytail measured impact as a scoreboard: less code, less cost, more speed, from the agentic benchmark averages. One-shot display.

Read the [complete installed instructions](../../bundles/498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da/.openclaw/skills/ponytail-gain/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ponytail-gain for <your task and constraints>.`
- Cursor or Claude Code: `/ponytail-gain <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/ponytail-gain__source____Users__sharm1__.codex__.tmp__marketplaces__ponytail__.openclaw__skills`.
- Resolved source: `~/.codex/.tmp/marketplaces/ponytail/.openclaw/skills/ponytail-gain`.
- Package source: `~/.codex/.tmp/marketplaces/ponytail`.
- Upstream repository: https://github.com/DietrichGebert/ponytail.
- Stable archive entry: `shared-63e917add034`.
- Skill content SHA-256: `164358880d8303e39f0d42bcb666b9fb20a48d8b561bb028823628ee0ad579b0`.
- Support bundle: `498cc7b0c4bd63b1b97b9a8f797f123efed43abee43e7cee6fbf1da9d2a5f7da`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-63e917add034
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
