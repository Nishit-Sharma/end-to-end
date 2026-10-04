# stripe-apps

Use when building, modifying, or reviewing a Stripe App — or when the user describes something that implies one (e.g. "add a panel to the customer page", "customize my Stripe Dashboard", "react to Stripe events from my app", "connect my service to Stripe without sharing API keys"). Covers the full app development workflow (scaffold, preview, upload, versioning), UI extension architecture (sandboxed iframe, Stripe UI toolkit, viewports), extension types (UI extensions, backend-only, extension interfaces, embedded apps), authentication (platform keys, OAuth, restricted API keys), stripe-app.yaml manifest setup (permissions, viewports, CSP), webhook configuration for apps, Secret Store API, `fetchStripeSignature` auth, and marketplace publishing. Use when the user mentions Stripe Apps, UI extensions, @stripe/ui-extension-sdk, stripe-app.yaml, Dashboard extensions, or customizing the Stripe Dashboard.

Read the [complete installed instructions](../../bundles/ca76902ad26bb30170cfa448b61cd83dadc0d20fc57be95d74df981d37d2858d/skills/stripe-apps/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $stripe-apps for <your task and constraints>.`
- Cursor or Claude Code: `/stripe-apps <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/stripe/1953b6cce7344d880a054c42b8dd21ca3e50ebd5/skills/stripe-apps`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/stripe/1953b6cce7344d880a054c42b8dd21ca3e50ebd5/skills/stripe-apps`.
- Package source: `~/.cursor/plugins/cache/cursor-public/stripe/1953b6cce7344d880a054c42b8dd21ca3e50ebd5`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-cac8a804e40d`.
- Skill content SHA-256: `107576695d8cd4df01a78bd509e66f76ece40b1fae65e8e5377cf3fb1c06f49d`.
- Support bundle: `ca76902ad26bb30170cfa448b61cd83dadc0d20fc57be95d74df981d37d2858d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-cac8a804e40d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
