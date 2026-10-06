# boltz-structure-and-binding

Predict structures and binding for one defined complex with Boltz. Use when folding a protein, RNA, DNA, or ligand complex, docking one ligand, predicting an interface, or scoring binding. Not for screening libraries or design.

Read the [complete installed instructions](../../bundles/c7ab5c72994ac442fd7e6150053a2b1e1049bf0ba8deebdfd816b9d35b3aacf8/skills/boltz-structure-and-binding/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $boltz-structure-and-binding for <your task and constraints>.`
- Cursor or Claude Code: `/boltz-structure-and-binding <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli/skills/boltz-structure-and-binding`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli/skills/boltz-structure-and-binding`.
- Package source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-725625c6fe7d`.
- Skill content SHA-256: `7bff6af5017614b58612d1498121f34ccffc3ca086da99882338ad28ddd3bb8b`.
- Support bundle: `c7ab5c72994ac442fd7e6150053a2b1e1049bf0ba8deebdfd816b9d35b3aacf8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-725625c6fe7d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
