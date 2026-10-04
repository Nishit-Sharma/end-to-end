# vercel-deploy

Deploy applications and websites to Vercel. Use when the user requests deployment actions like "deploy my app", "deploy and give me the link", "push this live", or "create a preview deployment".

Read the [complete installed instructions](../../bundles/e4430d95173bded9f0b9100755c8ef83561f85e6d07cb311638b0a72b13127cc/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $vercel-deploy for <your task and constraints>.`
- Cursor or Claude Code: `/vercel-deploy <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/vercel-deploy`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/vercel-deploy`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/vercel-deploy`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-0b9a3da3713f`.
- Skill content SHA-256: `e4430d95173bded9f0b9100755c8ef83561f85e6d07cb311638b0a72b13127cc`.
- Support bundle: `e4430d95173bded9f0b9100755c8ef83561f85e6d07cb311638b0a72b13127cc`.
- Notices: `LICENSE.txt`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-0b9a3da3713f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


