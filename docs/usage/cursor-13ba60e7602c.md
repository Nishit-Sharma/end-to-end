# verify-this

Verify a claim with fresh local evidence: restate it falsifiably, capture baseline and treatment, compare artifacts, and return VERIFIED, NOT VERIFIED, or INCONCLUSIVE.

Read the [complete installed instructions](../../bundles/8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5/skills/verify-this/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $verify-this for <your task and constraints>.`
- Cursor or Claude Code: `/verify-this <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/verify-this`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70/skills/verify-this`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e5a8186d7b43be8d6ac4452440fbead5f1a51c70`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-13ba60e7602c`.
- Skill content SHA-256: `f4710866d02c74d93a4029f86cf8baa1ddaad78934d60549ec2b207215d2b5ce`.
- Support bundle: `8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-13ba60e7602c
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
