# netlify-deploy

Deploy projects to Netlify with the Netlify CLI. Use when the user wants to link a repo, validate deploy settings, run a deploy, or choose between preview and production flows.

Read the [complete installed instructions](../../bundles/45aa6149b14ba267c382a5511899c23d077d8751cddc16d54b67e3088368eecc/skills/netlify-deploy/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $netlify-deploy for <your task and constraints>.`
- Cursor or Claude Code: `/netlify-deploy <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/netlify-deploy`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/netlify/skills/netlify-deploy`.
- Package source: `~/.codex/.tmp/plugins/plugins/netlify`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-1da34de4349d`.
- Skill content SHA-256: `708ceb28e23fe9c0107a171c0bcfa9d6b19e5d749537e2d613063b530f208717`.
- Support bundle: `45aa6149b14ba267c382a5511899c23d077d8751cddc16d54b67e3088368eecc`.
- Notices: `skills/netlify-ai-gateway/LICENSE.txt`, `skills/netlify-blobs/LICENSE.txt`, `skills/netlify-caching/LICENSE.txt`, `skills/netlify-cli-and-deploy/LICENSE.txt`, `skills/netlify-config/LICENSE.txt`, `skills/netlify-deploy/LICENSE.txt`, `skills/netlify-edge-functions/LICENSE.txt`, `skills/netlify-forms/LICENSE.txt`, `skills/netlify-frameworks/LICENSE.txt`, `skills/netlify-functions/LICENSE.txt`, `skills/netlify-identity/LICENSE.txt`, `skills/netlify-image-cdn/LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-1da34de4349d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


