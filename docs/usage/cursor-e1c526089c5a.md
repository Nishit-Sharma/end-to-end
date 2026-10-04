# agent-email-inbox

Use when building any system where email content triggers actions — AI agent inboxes, automated support handlers, email-to-task pipelines, or any workflow processing untrusted inbound email. Always use this skill when the user wants to receive emails and act on them programmatically, even if they don't mention "agent" — the skill contains critical security patterns (sender allowlists, content filtering, sandboxed processing) that prevent untrusted email from controlling your system.

Read the [complete installed instructions](../../bundles/9a508a3a1cd4a2552dc5366584bc02fe66585c8e7c2a55ca544d2851ce780e42/skills/agent-email-inbox/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $agent-email-inbox for <your task and constraints>.`
- Cursor or Claude Code: `/agent-email-inbox <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471/skills/agent-email-inbox`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471/skills/agent-email-inbox`.
- Package source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471`.
- Upstream repository: https://github.com/resend/resend-skills.
- Stable archive entry: `cursor-e1c526089c5a`.
- Skill content SHA-256: `a0afceef18e880dfec9852b05a34a830c8a7793c693fb446d2064c54c4bb2d0c`.
- Support bundle: `9a508a3a1cd4a2552dc5366584bc02fe66585c8e7c2a55ca544d2851ce780e42`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-e1c526089c5a
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


