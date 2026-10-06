# chief-of-staff

Pursue a long-running goal in a single session by co-ordinating subagents.

Read the [complete installed instructions](../../bundles/ad435496b0331e8d68616cb60f924ce199d92275fda4f0643171b1eefc746267/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $chief-of-staff for <your task and constraints>.`
- Cursor or Claude Code: `/chief-of-staff <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/chief-of-staff`.
- Resolved source: `~/.agents/skills/chief-of-staff`.
- Package source: `~/.agents/skills/chief-of-staff`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-14bba9c53c01`.
- Skill content SHA-256: `ad435496b0331e8d68616cb60f924ce199d92275fda4f0643171b1eefc746267`.
- Support bundle: `ad435496b0331e8d68616cb60f924ce199d92275fda4f0643171b1eefc746267`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-14bba9c53c01
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
