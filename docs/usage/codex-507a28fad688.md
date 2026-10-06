# netlify-ai-gateway

Guide for using Netlify AI Gateway to access AI models. Use when adding AI capabilities or selecting/changing AI models. Must be read before choosing a model. Covers supported providers (OpenAI, Anthropic, Google), SDK setup, environment variables, and the list of available models.

Read the [complete installed instructions](../../bundles/45aa6149b14ba267c382a5511899c23d077d8751cddc16d54b67e3088368eecc/skills/netlify-ai-gateway/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $netlify-ai-gateway for <your task and constraints>.`
- Cursor or Claude Code: `/netlify-ai-gateway <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/netlify/skills/netlify-ai-gateway`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/netlify/skills/netlify-ai-gateway`.
- Package source: `~/.codex/.tmp/plugins/plugins/netlify`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-507a28fad688`.
- Skill content SHA-256: `185dfbb1eb03914025c0f74827e1c5c1ec57f19045fb8b0fd9e2bdd9ce38b7a6`.
- Support bundle: `45aa6149b14ba267c382a5511899c23d077d8751cddc16d54b67e3088368eecc`.
- Notices: `skills/netlify-ai-gateway/LICENSE.txt`, `skills/netlify-blobs/LICENSE.txt`, `skills/netlify-caching/LICENSE.txt`, `skills/netlify-cli-and-deploy/LICENSE.txt`, `skills/netlify-config/LICENSE.txt`, `skills/netlify-deploy/LICENSE.txt`, `skills/netlify-edge-functions/LICENSE.txt`, `skills/netlify-forms/LICENSE.txt`, `skills/netlify-frameworks/LICENSE.txt`, `skills/netlify-functions/LICENSE.txt`, `skills/netlify-identity/LICENSE.txt`, `skills/netlify-image-cdn/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-507a28fad688
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
