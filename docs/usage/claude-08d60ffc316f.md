# stripe-pay

Helps users send funds to another Stripe business, transfer money to a Stripe Profile handle or network ID, or ask whether an agent can pay a Stripe business. Use Stripe Directory to find or verify a recipient when the user doesn't provide an exact Stripe Profile handle or network ID. short-description: Send funds to Stripe businesses - Bash(stripe directory *) - Bash(stripe pay *) - Bash(stripe whoami *)

Read the [complete installed instructions](../../bundles/8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938/skills/stripe-pay/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $stripe-pay for <your task and constraints>.`
- Cursor or Claude Code: `/stripe-pay <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/stripe-pay`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938/skills/stripe-pay`.
- Package source: `~/.local/share/personal-ai-skills/bundles/8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-08d60ffc316f`.
- Skill content SHA-256: `f33a4c6c77addf0a836eaacb8a1a3c9f4c6e5bb0c32b1e267ba184a941c546da`.
- Support bundle: `8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-08d60ffc316f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
