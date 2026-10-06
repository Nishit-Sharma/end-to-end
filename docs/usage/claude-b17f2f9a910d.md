# turnstile-spin

Set up, repair, or migrate to Cloudflare Turnstile bot verification in an existing frontend and backend, including server-side Siteverify.

Read the [complete installed instructions](../../bundles/7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd/skills/turnstile-spin/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $turnstile-spin for <your task and constraints>.`
- Cursor or Claude Code: `/turnstile-spin <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.claude/skills/turnstile-spin`.
- Resolved source: `~/.local/share/personal-ai-skills/bundles/7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd/skills/turnstile-spin`.
- Package source: `~/.local/share/personal-ai-skills/bundles/7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd`.
- Upstream repository: not recorded locally.
- Stable archive entry: `claude-b17f2f9a910d`.
- Skill content SHA-256: `ee45a7a365e2263229c5dec5a71b5be8d314e0dcc6cf0ab569a5ddffd38f059f`.
- Support bundle: `7f98859aa3ec19f1bea8639841178e96573af34d59a1d52e41d37d57ca09dddd`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id claude-b17f2f9a910d
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.
