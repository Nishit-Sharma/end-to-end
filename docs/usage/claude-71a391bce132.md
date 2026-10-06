# cloudflare-deploy

Deploy applications and infrastructure to Cloudflare using Workers, Pages, and related platform services. Use when the user asks to deploy, host, publish, or set up a project on Cloudflare.

Read the [complete installed instructions](../../bundles/ee12e221f887bbd4d2d2f5c18efb5e86c955f1164f0c7c3ce1d8682958011af3/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $cloudflare-deploy for <your task and constraints>.`
- Cursor or Claude Code: `/cloudflare-deploy <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/cloudflare-deploy`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/cloudflare-deploy`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/cloudflare-deploy`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-71a391bce132`.
- Skill content SHA-256: `ee12e221f887bbd4d2d2f5c18efb5e86c955f1164f0c7c3ce1d8682958011af3`.
- Support bundle: `ee12e221f887bbd4d2d2f5c18efb5e86c955f1164f0c7c3ce1d8682958011af3`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-71a391bce132
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
