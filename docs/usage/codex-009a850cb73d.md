# mixpanelyst

This skill should be used when the user asks about Mixpanel product analytics, event data, funnel analysis, retention curves, cohort analysis, segmentation queries, user behavior, conversion rates, churn, DAU/MAU, ARPU, revenue metrics, feature adoption, A/B test results, user paths, flow analysis, or any request to query, explore, visualize, or analyze Mixpanel data using Python. Also use when the user asks to read, write, or manage Mixpanel "business context" — the markdown documentation that grounds AI assistants in an organization's structure and goals.

Read the [complete installed instructions](../../bundles/b5d23c65524591005fc628991c38ee6c11c51006460c5ac492c6f37549188304/skills/mixpanelyst/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $mixpanelyst for <your task and constraints>.`
- Cursor or Claude Code: `/mixpanelyst <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless/skills/mixpanelyst`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless/skills/mixpanelyst`.
- Package source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-009a850cb73d`.
- Skill content SHA-256: `78f19819259489c2f048477cafe612d3796db7d5e098234576760f44349f025a`.
- Support bundle: `b5d23c65524591005fc628991c38ee6c11c51006460c5ac492c6f37549188304`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-009a850cb73d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
