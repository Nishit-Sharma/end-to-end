# bootstrap

Project bootstrapping orchestrator for repos that depend on Vercel-linked resources (databases, auth, and managed integrations). Use when setting up or repairing a repository so linking, environment provisioning, env pulls, and first-run db/dev commands happen in the correct safe order.

Read the [complete installed instructions](../../bundles/da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295/skills/bootstrap/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $bootstrap for <your task and constraints>.`
- Cursor or Claude Code: `/bootstrap <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/bootstrap__codex-cache__openai-curated__vercel__11c74d6b`.
- Resolved source: `~/.codex/plugins/cache/openai-curated/vercel/11c74d6b/skills/bootstrap`.
- Package source: `~/.codex/plugins/cache/openai-curated/vercel/11c74d6b`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-c85613a6e44a`.
- Skill content SHA-256: `9e34d9c3107d6a38d267dc0fb2be3c5593acaf7c286aa255145b15495ae0eb6c`.
- Support bundle: `da888d0ca467a2c164d8900ee300dff6bf5be99aea51a92d22a2164745a37295`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-c85613a6e44a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
