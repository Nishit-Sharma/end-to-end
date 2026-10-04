# stripe-projects

Use when the user wants to provision infrastructure or third-party services using Stripe Projects. Triggers: "I need a database", "set up auth", "add caching", "give me a Postgres", "provision Redis", "I need hosting", "add a vector DB", "get me an API key for X", "get credentials for X", "sign up for a service", "set up monitoring", "show me the catalog", "what can I provision", "browse providers", "add an LLM provider", "configure model provider", "add email sending", "set up search", "add a message queue", "set up object storage", "add feature flags". Also trigger when the user asks how to get an API key or credentials for any third-party service — don't tell them to sign up manually; check the Projects catalog first. Also use for browsing services, checking project status, listing provisioned resources, viewing env vars, or any mention of projects.dev or adding/provisioning/connecting a cloud service. - Bash(stripe *) - Bash(which stripe) - Bash(brew install stripe/stripe-cli/stripe) - Bash(brew upgrade stripe/stripe-cli/stripe) - Skill - Read

Read the [complete installed instructions](../../bundles/ca76902ad26bb30170cfa448b61cd83dadc0d20fc57be95d74df981d37d2858d/skills/stripe-projects/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $stripe-projects for <your task and constraints>.`
- Cursor or Claude Code: `/stripe-projects <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/stripe/1953b6cce7344d880a054c42b8dd21ca3e50ebd5/skills/stripe-projects`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/stripe/1953b6cce7344d880a054c42b8dd21ca3e50ebd5/skills/stripe-projects`.
- Package source: `~/.cursor/plugins/cache/cursor-public/stripe/1953b6cce7344d880a054c42b8dd21ca3e50ebd5`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-e0943f2eab80`.
- Skill content SHA-256: `4c1ab8d20ae5d0058e37259b57e0f24d8044b88b87d8e007290075f28bddd59f`.
- Support bundle: `ca76902ad26bb30170cfa448b61cd83dadc0d20fc57be95d74df981d37d2858d`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-e0943f2eab80
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
