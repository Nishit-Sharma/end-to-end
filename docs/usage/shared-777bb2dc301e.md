# wrangler

Cloudflare Workers CLI for deploying, developing, and managing Workers, KV, R2, D1, Vectorize, Hyperdrive, Workers AI, Containers, Queues, Workflows, Pipelines, and Secrets Store. Load before running wrangler commands to ensure correct syntax and best practices. Biases towards retrieval from Cloudflare docs over pre-trained knowledge.

Read the [complete installed instructions](../../bundles/fc9934e0504992b8a5600f14b4ee279fd16ca6fda20784f1120a851d6ee0dfb6/skills/wrangler/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $wrangler for <your task and constraints>.`
- Cursor or Claude Code: `/wrangler <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/wrangler`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/cloudflare/skills/wrangler`.
- Package source: `~/.codex/.tmp/plugins/plugins/cloudflare`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-777bb2dc301e`.
- Skill content SHA-256: `730c4e64bf9c1426d28711104db3d3ec6bdf5a963e6a5f85251dedd00b022ac2`.
- Support bundle: `fc9934e0504992b8a5600f14b4ee279fd16ca6fda20784f1120a851d6ee0dfb6`.
- Notices: `skills/agents-sdk/LICENSE.txt`, `skills/cloudflare/LICENSE.txt`, `skills/wrangler/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-777bb2dc301e
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


