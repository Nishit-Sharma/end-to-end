# domain-modeling

Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.

Read the [complete installed instructions](../../bundles/674172fea2b7ddd736034d3fda1c1e63921dd6b49a022a5f047ef84cfb645dcf/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $domain-modeling for <your task and constraints>.`
- Cursor or Claude Code: `/domain-modeling <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/domain-modeling`.
- Resolved source: `~/.agents/skills/domain-modeling`.
- Package source: `~/.agents/skills/domain-modeling`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-f2c1b9277d38`.
- Skill content SHA-256: `674172fea2b7ddd736034d3fda1c1e63921dd6b49a022a5f047ef84cfb645dcf`.
- Support bundle: `674172fea2b7ddd736034d3fda1c1e63921dd6b49a022a5f047ef84cfb645dcf`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-f2c1b9277d38
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
