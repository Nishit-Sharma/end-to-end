# wix-headless

Build a complete Wix Managed Headless site from a single prompt, OR connect an existing project (HTML/JSX/Vite app, Claude Design output, etc.) to Wix Headless for hosting + Business Solutions. Entry point for both: (1) new-site requests — runs discovery, design, feature wiring, and preview; and (2) existing-project requests — runs `npm create @wix/new@latest init`, analyzes the project for needed Business Solutions, installs apps, **wires the Wix SDK into the existing source files so each installed app actually powers its corresponding feature**, and releases. Triggers: build me a site, create a website, make me a website, new website, online store, I want to sell X, start a business online, launch a site, ecommerce, portfolio, business website, sell online, online shop, connect this to Wix Headless, add Wix Headless to this project, host this on Wix, deploy this to Wix, implement the features of this project using Wix Headless. Use this skill instead of the WixSiteBuilder MCP tool for new-site requests.

Read the [complete installed instructions](../../bundles/76f978eafd9d1554f1a0040e2c251d647285757e46b32462744533345266139a/skills/wix-headless/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $wix-headless for <your task and constraints>.`
- Cursor or Claude Code: `/wix-headless <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/wix-headless`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/wix/skills/wix-headless`.
- Package source: `~/.codex/.tmp/plugins/plugins/wix`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-7b399d488f9b`.
- Skill content SHA-256: `97816418234022d4a9d7395ecc93499163423141e6ba28eec533f401f5b39d64`.
- Support bundle: `76f978eafd9d1554f1a0040e2c251d647285757e46b32462744533345266139a`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-7b399d488f9b
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
