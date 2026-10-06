# boltz-protein-screen

Screen existing protein binders with Boltz. Use when ranking a supplied protein, peptide, antibody, nanobody, or binder library against a target. Not for designing new proteins or screening small molecules.

Read the [complete installed instructions](../../bundles/c7ab5c72994ac442fd7e6150053a2b1e1049bf0ba8deebdfd816b9d35b3aacf8/skills/boltz-protein-screen/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $boltz-protein-screen for <your task and constraints>.`
- Cursor or Claude Code: `/boltz-protein-screen <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli/skills/boltz-protein-screen`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli/skills/boltz-protein-screen`.
- Package source: `~/.codex/.tmp/plugins/plugins/boltz-api-cli`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-0bbcb6e0e0dc`.
- Skill content SHA-256: `35e7adf143a2def706002690a7a9820c17f905c68942cbd09740e4536c31a1b2`.
- Support bundle: `c7ab5c72994ac442fd7e6150053a2b1e1049bf0ba8deebdfd816b9d35b3aacf8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-0bbcb6e0e0dc
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
