# sandbox-sdk

Build sandboxed applications for secure code execution. Load when building AI code execution, code interpreters, CI/CD systems, interactive dev environments, or executing untrusted code. Covers Sandbox SDK lifecycle, commands, files, code interpreter, and preview URLs. Biases towards retrieval from Cloudflare docs over pre-trained knowledge.

Read the [complete installed instructions](../../bundles/fc9934e0504992b8a5600f14b4ee279fd16ca6fda20784f1120a851d6ee0dfb6/skills/sandbox-sdk/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $sandbox-sdk for <your task and constraints>.`
- Cursor or Claude Code: `/sandbox-sdk <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/cloudflare/skills/sandbox-sdk`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/cloudflare/skills/sandbox-sdk`.
- Package source: `~/.codex/.tmp/plugins/plugins/cloudflare`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-b07a5832f64a`.
- Skill content SHA-256: `0940d1d2fae04278f90f43d35347a6a79180a65691f4564a1b90c6117d90f56e`.
- Support bundle: `fc9934e0504992b8a5600f14b4ee279fd16ca6fda20784f1120a851d6ee0dfb6`.
- Notices: `skills/agents-sdk/LICENSE.txt`, `skills/cloudflare/LICENSE.txt`, `skills/wrangler/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-b07a5832f64a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This skill mentions app or MCP tools. Install its original plugin and connect the required services separately. Copying this skill does not install those tools.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
