# ucp

Use when the user wants to use the UCP CLI to find, compare, buy, or track products from online merchants, or to set up and troubleshoot the local UCP profile required for merchant-scoped operations. Covers global catalog search (\"find me X under $Y\"), named-merchant transactions (\"buy this from Z.com\"), order tracking, `ucp profile init`, `ucp doctor`, carts, checkout, orders, and UCP setup/help. Falls back to merchant-hosted handoff when direct in-protocol checkout isn't available.

Read the [complete installed instructions](../../bundles/f0540528e20dcac73b6f53311e28f1091fa73f760a2b686013fbc4618f8d1631/skills/ucp/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $ucp for <your task and constraints>.`
- Cursor or Claude Code: `/ucp <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/shopify/skills/ucp`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/shopify/skills/ucp`.
- Package source: `~/.codex/.tmp/plugins/plugins/shopify`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-bdccf11096ab`.
- Skill content SHA-256: `16927037befecf3395c5d9d4a57935359bae0cabbc1b11d5add8ec52dfdcf770`.
- Support bundle: `f0540528e20dcac73b6f53311e28f1091fa73f760a2b686013fbc4618f8d1631`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-bdccf11096ab
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
