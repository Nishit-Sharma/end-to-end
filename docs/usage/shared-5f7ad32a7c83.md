# define-goal

Help the user define a concrete, measurable goal before starting work, especially when they ask to use the goal tool, create a goal, set an objective, clarify success criteria, or turn a fuzzy intention into a quantitative outcome. Use this skill for goal creation and goal refinement only; it does not manage durable snapshots, decision logs, or long-running execution artifacts.

Read the [complete installed instructions](../../bundles/da052aab5d158f1726f860f132e558799897360097cba98b585e9a2e0bd9362c/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $define-goal for <your task and constraints>.`
- Cursor or Claude Code: `/define-goal <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/define-goal`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/define-goal`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/define-goal`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-5f7ad32a7c83`.
- Skill content SHA-256: `da052aab5d158f1726f860f132e558799897360097cba98b585e9a2e0bd9362c`.
- Support bundle: `da052aab5d158f1726f860f132e558799897360097cba98b585e9a2e0bd9362c`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-5f7ad32a7c83
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


