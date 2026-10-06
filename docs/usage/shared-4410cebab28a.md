# plan-zoom-product

Use when choosing products.

Read the [complete installed instructions](../../bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/plan-zoom-product/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $plan-zoom-product for <your task and constraints>.`
- Cursor or Claude Code: `/plan-zoom-product <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/plan-zoom-product`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8/skills/plan-zoom-product`.
- Package source: `~/.local/share/personal-ai-skills/bundles/04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-4410cebab28a`.
- Skill content SHA-256: `fe7f9897c80df4cb4ff20bc2d480317a44f9095d5661da80c2b520dac468aeda`.
- Support bundle: `04f656d0e347f5071db9257712565c06d72cbfd72e4fb9a9753700a4aa7a0eb8`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-4410cebab28a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
