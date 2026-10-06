# netlify-image-cdn

Guide for using Netlify Image CDN for image optimization and transformation. Use when serving optimized images, creating responsive image markup, setting up user-uploaded image pipelines, or configuring image transformations. Covers the /.netlify/images endpoint, query parameters, remote image allowlisting, clean URL rewrites, and composing uploads with Functions + Blobs.

Read the [complete installed instructions](../../bundles/45aa6149b14ba267c382a5511899c23d077d8751cddc16d54b67e3088368eecc/skills/netlify-image-cdn/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $netlify-image-cdn for <your task and constraints>.`
- Cursor or Claude Code: `/netlify-image-cdn <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/netlify/skills/netlify-image-cdn`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/netlify/skills/netlify-image-cdn`.
- Package source: `~/.codex/.tmp/plugins/plugins/netlify`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-ae54dbeda763`.
- Skill content SHA-256: `865def28a9032dff87632bd3db72cb92f41d3eea14b1243b4fb3c390a540ff54`.
- Support bundle: `45aa6149b14ba267c382a5511899c23d077d8751cddc16d54b67e3088368eecc`.
- Notices: `skills/netlify-ai-gateway/LICENSE.txt`, `skills/netlify-blobs/LICENSE.txt`, `skills/netlify-caching/LICENSE.txt`, `skills/netlify-cli-and-deploy/LICENSE.txt`, `skills/netlify-config/LICENSE.txt`, `skills/netlify-deploy/LICENSE.txt`, `skills/netlify-edge-functions/LICENSE.txt`, `skills/netlify-forms/LICENSE.txt`, `skills/netlify-frameworks/LICENSE.txt`, `skills/netlify-functions/LICENSE.txt`, `skills/netlify-identity/LICENSE.txt`, `skills/netlify-image-cdn/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-ae54dbeda763
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
