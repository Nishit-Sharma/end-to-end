# render-domains

Configures custom domains and TLS certificates on Render—DNS setup, CNAME records, apex domains, wildcard domains, and certificate troubleshooting. Use when the user needs to add a custom domain, configure DNS, set up HTTPS/TLS, troubleshoot certificate issuance, disable the onrender.com subdomain, or add a wildcard domain. Trigger terms: custom domain, DNS, CNAME, TLS, SSL, HTTPS, certificate, apex domain, wildcard domain, onrender.com, domain verification. author: Render version: "1.0.0" category: networking

Read the [complete installed instructions](../../bundles/e678a8dfdd8226081f4f2d6dfff0fea4ef6be8ce0f9be22c2f3d8fb853a3238d/skills/render-domains/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $render-domains for <your task and constraints>.`
- Cursor or Claude Code: `/render-domains <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/render/skills/render-domains`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/render/skills/render-domains`.
- Package source: `~/.codex/.tmp/plugins/plugins/render`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-62172d86ccc1`.
- Skill content SHA-256: `a7aba3fcadff517641c8e0957a82c9cd24b221d9c88421e73450b102b4f11d3d`.
- Support bundle: `e678a8dfdd8226081f4f2d6dfff0fea4ef6be8ce0f9be22c2f3d8fb853a3238d`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-62172d86ccc1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.
