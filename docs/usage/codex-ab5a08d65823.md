# mixpanel-auth

Manage Mixpanel Headless authentication: check session state, list/add/use accounts, run OAuth login, switch projects/workspaces, manage targets, and check bridge credentials.

Read the [complete installed instructions](../../bundles/b5d23c65524591005fc628991c38ee6c11c51006460c5ac492c6f37549188304/skills/mixpanel-auth/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $mixpanel-auth for <your task and constraints>.`
- Cursor or Claude Code: `/mixpanel-auth <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless/skills/mixpanel-auth`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless/skills/mixpanel-auth`.
- Package source: `~/.codex/.tmp/plugins/plugins/mixpanel-headless`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-ab5a08d65823`.
- Skill content SHA-256: `2bd8ad014919b9a6db555c78be18ccf00cc2c99cd9c1694c34c331c2c92944d0`.
- Support bundle: `b5d23c65524591005fc628991c38ee6c11c51006460c5ac492c6f37549188304`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-ab5a08d65823
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
