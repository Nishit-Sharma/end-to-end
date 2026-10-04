# render-deploy

Deploy applications to Render by analyzing codebases, generating render.yaml Blueprints, and providing Dashboard deeplinks. Use when the user wants to deploy, host, publish, or set up their application on Render's cloud platform.

Read the [complete installed instructions](../../bundles/1d4d854a144c49b1b5b901c703a02379e92d516b6bdcb41dc3590faf31a7987e/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $render-deploy for <your task and constraints>.`
- Cursor or Claude Code: `/render-deploy <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/render-deploy__source____Users__sharm1__.codex__vendor_imports__skills__skills__.curated`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/render-deploy`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/render-deploy`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-37d19bbc2e74`.
- Skill content SHA-256: `1d4d854a144c49b1b5b901c703a02379e92d516b6bdcb41dc3590faf31a7987e`.
- Support bundle: `1d4d854a144c49b1b5b901c703a02379e92d516b6bdcb41dc3590faf31a7987e`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-37d19bbc2e74
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.
