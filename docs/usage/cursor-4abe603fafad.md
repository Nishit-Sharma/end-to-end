# stripe-projects

Use when the user wants to provision infrastructure or third-party services using Stripe Projects. Triggers: "I need a database", "set up auth", "add caching", "give me a Postgres", "provision Redis", "I need hosting", "add a vector DB", "get me an API key for X", "get credentials for X", "sign up for a service", "set up monitoring", "show me the catalog", "what can I provision", "browse providers", "add an LLM provider", "configure model provider", "add email sending", "set up search", "add a message queue", "set up object storage", "add feature flags". Also trigger when the user asks how to get an API key or credentials for any third-party service — don't tell them to sign up manually; check the Projects catalog first. Also use for browsing services, checking project status, listing provisioned resources, viewing env vars, or any mention of projects.dev or adding/provisioning/connecting a cloud service. - Bash(stripe *) - Bash(which stripe) - Bash(brew install stripe/stripe-cli/stripe) - Bash(brew upgrade stripe/stripe-cli/stripe) - Skill - Read

Read the [complete installed instructions](../../bundles/8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938/skills/stripe-projects/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $stripe-projects for <your task and constraints>.`
- Cursor or Claude Code: `/stripe-projects <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/stripe/e4856d5f871fb9c347db2ce8e5a96f6513393d11/skills/stripe-projects`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/stripe/e4856d5f871fb9c347db2ce8e5a96f6513393d11/skills/stripe-projects`.
- Package source: `~/.cursor/plugins/cache/cursor-public/stripe/e4856d5f871fb9c347db2ce8e5a96f6513393d11`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-4abe603fafad`.
- Skill content SHA-256: `9e087956c92b97f3036a93381b5a9b15cdea3b77819508082489ce0f464989fe`.
- Support bundle: `8f8087af22933c5b5ddb4a86dfc3dc91fe87e9f095f2f79597384d0ff4260938`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-4abe603fafad
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
