# improve

Survey any codebase as a senior advisor and produce prioritized, self-contained implementation plans for OTHER models/agents to execute. Strictly read-only on source code — never implements, fixes, or refactors anything itself. Use when asked to audit a codebase, find improvement opportunities (bugs, security, performance, test coverage, tech debt, migrations, DX), suggest features or where to take the project next (roadmap, product direction), or generate handoff plans for another agent to implement.

Read the [complete installed instructions](../../bundles/2e6ee3658199af067eff64a68d5a5e7dfbfc6b9b8ee11fc721bb4c56bc9d3c44/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $improve for <your task and constraints>.`
- Cursor or Claude Code: `/improve <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/improve`.
- Resolved source: `~/.agents/skills/improve`.
- Package source: `~/.agents/skills/improve`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-48644ba45edd`.
- Skill content SHA-256: `2e6ee3658199af067eff64a68d5a5e7dfbfc6b9b8ee11fc721bb4c56bc9d3c44`.
- Support bundle: `2e6ee3658199af067eff64a68d5a5e7dfbfc6b9b8ee11fc721bb4c56bc9d3c44`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-48644ba45edd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
