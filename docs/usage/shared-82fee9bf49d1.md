# provision-droplet

Use when the user wants to spin up / create / launch / provision a DigitalOcean droplet (or "a remote dev box on DO") and connect to it from Codex as a remote SSH workspace.

Read the [complete installed instructions](../../bundles/d35f080475e9bd07d85440821a4d812c90fadae8cdea3c744c27c9205fb77861/skills/provision-droplet/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $provision-droplet for <your task and constraints>.`
- Cursor or Claude Code: `/provision-droplet <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skills/provision-droplet`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/digitalocean/skills/provision-droplet`.
- Package source: `~/.codex/.tmp/plugins/plugins/digitalocean`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-82fee9bf49d1`.
- Skill content SHA-256: `c4e417c6c7c81df5bd8a9711828d485e24b989f10aa8d3da6d0d1a1ef44e070f`.
- Support bundle: `d35f080475e9bd07d85440821a4d812c90fadae8cdea3c744c27c9205fb77861`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-82fee9bf49d1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
