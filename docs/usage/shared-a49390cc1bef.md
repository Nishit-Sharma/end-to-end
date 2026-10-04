# shopify-use-shopify-cli

Choose when the user needs **Shopify CLI** to run or fix something now: validate app or extension config on disk (`shopify.app.toml`, `shopify.app.<name>.toml`, `shopify.extension.toml`); run or troubleshoot store workflows (`shopify store auth`, `shopify store execute`); inventory or product changes by handle, SKU, or location name; or CLI setup, auth, upgrade issues. Emphasize **commands and operational steps**, not only authoring GraphQL. Skip for API-only understanding or codegen with no CLI execution. Examples: validate configuration before deploy; run an existing query via CLI; list products; missing `shopify store execute`.

Read the [complete installed instructions](../../bundles/f0540528e20dcac73b6f53311e28f1091fa73f760a2b686013fbc4618f8d1631/skills/shopify-use-shopify-cli/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $shopify-use-shopify-cli for <your task and constraints>.`
- Cursor or Claude Code: `/shopify-use-shopify-cli <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/shopify-use-shopify-cli`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/shopify/skills/shopify-use-shopify-cli`.
- Package source: `~/.codex/.tmp/plugins/plugins/shopify`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-a49390cc1bef`.
- Skill content SHA-256: `7d84be376bbc309cf39dba196fee9b023bf026c249949e81f2242e661facfcf7`.
- Support bundle: `f0540528e20dcac73b6f53311e28f1091fa73f760a2b686013fbc4618f8d1631`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-a49390cc1bef
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


