# omniverse-cad-to-simready

Coordinate the end-to-end CAD/source-asset to SimReady workflow. Use for broad requests such as CAD to SimReady, source asset to simulation-ready USD, or prop packaging that require conversion, material/physics assignment, SimReady conformance, validation, and optional package creation; deploy or verify Content Agents services first when property assignment is enabled; route single-stage work through nested references.

Read the [complete installed instructions](../../bundles/0320b1339c074fa2bb0177a7b7c8a9b816c7764975f2540489395145588c3aff/skills/omniverse-cad-to-simready/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $omniverse-cad-to-simready for <your task and constraints>.`
- Cursor or Claude Code: `/omniverse-cad-to-simready <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/nvidia/skills/omniverse-cad-to-simready`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/nvidia/skills/omniverse-cad-to-simready`.
- Package source: `~/.codex/.tmp/plugins/plugins/nvidia`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-ac9e40356da1`.
- Skill content SHA-256: `881d373d939a0887ab0c8360d6871bdd915a1cb0101b7f9a2b1be8016ceffb76`.
- Support bundle: `0320b1339c074fa2bb0177a7b7c8a9b816c7764975f2540489395145588c3aff`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-ac9e40356da1
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
