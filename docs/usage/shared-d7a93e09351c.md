# interface-review

Reviews your work across multiple categories like UI, typography, layout, color, writing and accessibility and gives you a detailed analysis of the findings.

Read the [complete installed instructions](../../bundles/c334e48b37d2b713c059a784a771481cf94469d986f0b42b82ad751e8e64dd1b/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $interface-review for <your task and constraints>.`
- Cursor or Claude Code: `/interface-review <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: yes.
- Source: `~/.agents/skills/interface-review`.
- Resolved source: `~/.agents/skills/interface-review`.
- Package source: `~/.agents/skills/interface-review`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-d7a93e09351c`.
- Skill content SHA-256: `c334e48b37d2b713c059a784a771481cf94469d986f0b42b82ad751e8e64dd1b`.
- Support bundle: `c334e48b37d2b713c059a784a771481cf94469d986f0b42b82ad751e8e64dd1b`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-d7a93e09351c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
