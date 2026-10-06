# notion-research-documentation

Research across Notion and synthesize into structured documentation; use when gathering info from multiple Notion sources to produce briefs, comparisons, or reports with citations.

Read the [complete installed instructions](../../bundles/9743099d112968a16415739d459eef822087421c34a50f2b44a927f1f475a401/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $notion-research-documentation for <your task and constraints>.`
- Cursor or Claude Code: `/notion-research-documentation <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/notion-research-documentation`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/9743099d112968a16415739d459eef822087421c34a50f2b44a927f1f475a401`.
- Package source: `~/.local/share/personal-ai-skills/bundles/9743099d112968a16415739d459eef822087421c34a50f2b44a927f1f475a401`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-accfd5ea589a`.
- Skill content SHA-256: `9743099d112968a16415739d459eef822087421c34a50f2b44a927f1f475a401`.
- Support bundle: `9743099d112968a16415739d459eef822087421c34a50f2b44a927f1f475a401`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-accfd5ea589a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
