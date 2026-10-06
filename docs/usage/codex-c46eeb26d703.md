# boltz-cli-setup

Boltz CLI setup and auth. Use when installing, updating, verifying, or authenticating `boltz-api`, or fixing missing CLI, PATH, sandbox, browser login, or auth errors.

Read the [complete installed instructions](../../bundles/c7ab5c72994ac442fd7e6150053a2b1e1049bf0ba8deebdfd816b9d35b3aacf8/skills/boltz-cli-setup/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $boltz-cli-setup for <your task and constraints>.`
- Cursor or Claude Code: `/boltz-cli-setup <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli/skills/boltz-cli-setup`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli/skills/boltz-cli-setup`.
- Package source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-c46eeb26d703`.
- Skill content SHA-256: `579a664e73bbcc5999dc15bcc97d9f1225b6669d6f000822be4a7f1d47ec6402`.
- Support bundle: `c7ab5c72994ac442fd7e6150053a2b1e1049bf0ba8deebdfd816b9d35b3aacf8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-c46eeb26d703
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
