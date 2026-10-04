# boltz-small-molecule-design

Design new small-molecule binders with Boltz. Use when generating novel ligands or hits for a target without a fixed compound library. Not for screening existing molecules or one-off docking.

Read the [complete installed instructions](../../bundles/c7ab5c72994ac442fd7e6150053a2b1e1049bf0ba8deebdfd816b9d35b3aacf8/skills/boltz-small-molecule-design/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $boltz-small-molecule-design for <your task and constraints>.`
- Cursor or Claude Code: `/boltz-small-molecule-design <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/boltz-small-molecule-design`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli/skills/boltz-small-molecule-design`.
- Package source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-54aa98cbcdef`.
- Skill content SHA-256: `face8d94012faabf3cf1e13fb0566aad26a080826ced9b464f21beeb4340ac1f`.
- Support bundle: `c7ab5c72994ac442fd7e6150053a2b1e1049bf0ba8deebdfd816b9d35b3aacf8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-54aa98cbcdef
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


