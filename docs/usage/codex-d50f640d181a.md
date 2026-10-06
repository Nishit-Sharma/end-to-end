# netlify-config

Reference for netlify.toml configuration. Use when configuring build settings, redirects, rewrites, headers, deploy contexts, environment variables, or any site-level configuration. Covers the complete netlify.toml syntax including redirects with splats/conditions, headers, deploy contexts, functions config, and edge functions config.

Read the [complete installed instructions](../../bundles/45aa6149b14ba267c382a5511899c23d077d8751cddc16d54b67e3088368eecc/skills/netlify-config/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $netlify-config for <your task and constraints>.`
- Cursor or Claude Code: `/netlify-config <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/netlify/skills/netlify-config`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/netlify/skills/netlify-config`.
- Package source: `~/.codex/.tmp/plugins/plugins/netlify`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-d50f640d181a`.
- Skill content SHA-256: `a836f7daa303e6057876b9ab9cb9ab5f24d6b9527c70ae7047ad79aa9c547de4`.
- Support bundle: `45aa6149b14ba267c382a5511899c23d077d8751cddc16d54b67e3088368eecc`.
- Notices: `skills/netlify-ai-gateway/LICENSE.txt`, `skills/netlify-blobs/LICENSE.txt`, `skills/netlify-caching/LICENSE.txt`, `skills/netlify-cli-and-deploy/LICENSE.txt`, `skills/netlify-config/LICENSE.txt`, `skills/netlify-deploy/LICENSE.txt`, `skills/netlify-edge-functions/LICENSE.txt`, `skills/netlify-forms/LICENSE.txt`, `skills/netlify-frameworks/LICENSE.txt`, `skills/netlify-functions/LICENSE.txt`, `skills/netlify-identity/LICENSE.txt`, `skills/netlify-image-cdn/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-d50f640d181a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
