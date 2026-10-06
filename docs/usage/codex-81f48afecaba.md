# shopify-storefront-graphql

Use for custom storefronts requiring direct GraphQL queries/mutations for data fetching and cart operations. Choose this when you need full control over data fetching and rendering your own UI. NOT for Web Components - if the prompt mentions HTML tags like <shopify-store>, <shopify-cart>, use storefront-web-components instead.

Read the [complete installed instructions](../../bundles/f0540528e20dcac73b6f53311e28f1091fa73f760a2b686013fbc4618f8d1631/skills/shopify-storefront-graphql/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $shopify-storefront-graphql for <your task and constraints>.`
- Cursor or Claude Code: `/shopify-storefront-graphql <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/shopify/skills/shopify-storefront-graphql`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/shopify/skills/shopify-storefront-graphql`.
- Package source: `~/.codex/.tmp/plugins/plugins/shopify`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-81f48afecaba`.
- Skill content SHA-256: `178f76336d3634cb22d9bd96b50e4eefdae54d21e29bdc7b42b27209c0fab33b`.
- Support bundle: `f0540528e20dcac73b6f53311e28f1091fa73f760a2b686013fbc4618f8d1631`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-81f48afecaba
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
