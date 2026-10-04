# loop-on-ci

Monitor PR checks and fix failures until green. Uses gh pr checks as the source of truth for PR-attached checks.

Read the [complete installed instructions](../../bundles/8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5/skills/loop-on-ci/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $loop-on-ci for <your task and constraints>.`
- Cursor or Claude Code: `/loop-on-ci <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/loop-on-ci`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a/skills/loop-on-ci`.
- Package source: `~/.cursor/plugins/cache/cursor-public/cursor-team-kit/e43c7ee26e0038c6c1fa8380dd34ce86ff94cb2a`.
- Upstream repository: not recorded locally.
- Stable archive entry: `cursor-e41383ef2b4f`.
- Skill content SHA-256: `d0f2451303671accf683f0fff2ff288bb1b289894840d2f2c5897c35aa74efec`.
- Support bundle: `8fb7510e4dc6c52088f1b5337a2a39461d2f5b4102a40ff3990122fbbfa6a1f5`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-e41383ef2b4f
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


