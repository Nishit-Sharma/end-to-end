# figma-generate-design

Use this skill alongside figma-use when the task involves translating an application page, view, or multi-section layout into Figma. Triggers: 'write to Figma', 'create in Figma from code', 'push page to Figma', 'take this app/page and build it in Figma', 'create a screen', 'build a landing page in Figma', 'update the Figma screen to match code'. This is the preferred workflow skill whenever the user wants to build or update a full page, screen, or view in Figma from code or a description. Discovers design system components, variables, and styles via search_design_system, imports them, and assembles screens incrementally section-by-section using design system tokens instead of hardcoded values.

Read the [complete installed instructions](../../bundles/b09508fedcb8a3164f28be31a4eaeca110742a7d936ee03cb4044b1e053bbe95/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $figma-generate-design for <your task and constraints>.`
- Cursor or Claude Code: `/figma-generate-design <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.agents/skill-variants/figma-generate-design__source____Users__sharm1__.codex__vendor_imports__skills__skills__.curated`.
- Resolved source: `~/.codex/vendor_imports/skills/skills/.curated/figma-generate-design`.
- Package source: `~/.codex/vendor_imports/skills/skills/.curated/figma-generate-design`.
- Upstream repository: not recorded locally.
- Stable archive entry: `shared-895ed4f029dd`.
- Skill content SHA-256: `b09508fedcb8a3164f28be31a4eaeca110742a7d936ee03cb4044b1e053bbe95`.
- Support bundle: `b09508fedcb8a3164f28be31a4eaeca110742a7d936ee03cb4044b1e053bbe95`.
- Notices: `LICENSE.TXT`.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id shared-895ed4f029dd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.


