# workers-best-practices

Reviews and authors Cloudflare Workers code against production best practices. Load when writing new Workers, reviewing Worker code, configuring wrangler.jsonc, or checking for common Workers anti-patterns (streaming, floating promises, global state, secrets, bindings, observability). Biases towards retrieval from Cloudflare docs over pre-trained knowledge.

Read the [complete installed instructions](../../bundles/fc9934e0504992b8a5600f14b4ee279fd16ca6fda20784f1120a851d6ee0dfb6/skills/workers-best-practices/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $workers-best-practices for <your task and constraints>.`
- Cursor or Claude Code: `/workers-best-practices <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/workers-best-practices`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/cloudflare/skills/workers-best-practices`.
- Package source: `~/.codex/.tmp/plugins/plugins/cloudflare`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-bfd16de078dd`.
- Skill content SHA-256: `f24314934e1aa9582f81ed7a621d14486385fc6118dc402a2e823f530e256fee`.
- Support bundle: `fc9934e0504992b8a5600f14b4ee279fd16ca6fda20784f1120a851d6ee0dfb6`.
- Notices: `skills/agents-sdk/LICENSE.txt`, `skills/cloudflare/LICENSE.txt`, `skills/wrangler/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-bfd16de078dd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


