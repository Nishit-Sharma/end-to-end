# resend-cli

Operate the Resend platform from the terminal — send emails (including React Email .tsx templates via --react-email), manage domains, contacts, broadcasts, templates, webhooks, API keys, logs, automations, and events via the `resend` CLI. Use when the user wants to run Resend commands in the shell, scripts, or CI/CD pipelines, or send/preview React Email templates. Always load this skill before running `resend` commands — it contains the non-interactive flag contract and gotchas that prevent silent failures. author: resend # Skill version is independent from the CLI/package.json version — # bump it on skill content changes, not CLI releases. version: "2.6.0" homepage: https://resend.com/docs/cli-agents source: https://github.com/resend/resend-cli openclaw: primaryEnv: RESEND_API_KEY requires: env: - RESEND_API_KEY bins: - resend envVars: - name: RESEND_API_KEY required: true description: Resend API key for authenticating CLI commands - name: RESEND_PROFILE required: false description: Named auth profile for multi-account setups install: - kind: node package: resend-cli bins: [resend] label: Resend CLI links: repository: https://github.com/resend/resend-cli documentation: https://resend.com/docs/cli - name: RESEND_API_KEY description: Resend API key for authenticating CLI commands. Get yours at https://resend.com/api-keys required: true - name: RESEND_PROFILE description: Named auth profile for multi-account setups. Selects which stored API key to use (see `resend auth`). required: false - references/emails.md - references/domains.md - references/api-keys.md - references/automations.md - references/broadcasts.md - references/contacts.md - references/contact-properties.md - references/segments.md - references/templates.md - references/topics.md - references/logs.md - references/suppressions.md - references/webhooks.md - references/auth.md - references/workflows.md - references/error-codes.md

Read the [complete installed instructions](../../bundles/9a508a3a1cd4a2552dc5366584bc02fe66585c8e7c2a55ca544d2851ce780e42/skills/resend-cli/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $resend-cli for <your task and constraints>.`
- Cursor or Claude Code: `/resend-cli <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471/skills/resend-cli`.
- Resolved source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471/skills/resend-cli`.
- Package source: `~/.cursor/plugins/cache/cursor-public/resend/4b1558df96241f0a7eb416a1ce262650f2a5f471`.
- Upstream repository: https://github.com/resend/resend-skills.
- Stable archive entry: `cursor-02639aafb817`.
- Skill content SHA-256: `a9e7b1b2c42643710413b4de88efde16b53a42df7b1950c800ecc3c1183e7de7`.
- Support bundle: `9a508a3a1cd4a2552dc5366584bc02fe66585c8e7c2a55ca544d2851ce780e42`.
- Notices: `LICENSE`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id cursor-02639aafb817
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


