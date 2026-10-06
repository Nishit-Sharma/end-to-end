# mixpanel-headless-setup

This skill installs mixpanel_headless, pandas, numpy, matplotlib, seaborn, networkx, anytree, scipy (and pyarrow on Python 3.11+), then verifies Mixpanel credentials. It should be invoked when setting up a new environment for Mixpanel data analysis, when dependencies are missing, or when configuring service account or OAuth credentials for the first time.

Read the [complete installed instructions](../../bundles/b5d23c65524591005fc628991c38ee6c11c51006460c5ac492c6f37549188304/skills/setup/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $mixpanel-headless-setup for <your task and constraints>.`
- Cursor or Claude Code: `/mixpanel-headless-setup <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless/skills/setup`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless/skills/setup`.
- Package source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-1bad3c651089`.
- Skill content SHA-256: `ec60302dba30c642c3a529c1411a9aa35e4a5f7e17a9a56daba45d5b258bffaf`.
- Support bundle: `b5d23c65524591005fc628991c38ee6c11c51006460c5ac492c6f37549188304`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-1bad3c651089
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
