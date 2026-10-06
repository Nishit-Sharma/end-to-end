# physical-ai-infrastructure-setup-and-resilient-scaling

Use when the user wants to set up, scale, validate, or harden NVIDIA physical AI infrastructure for synthetic data generation workflows across local MicroK8s or Azure AKS, including Kubernetes clusters, inference endpoint deployment, OSMO deployment, workload submission readiness, and infrastructure failure recovery. Trigger keywords: physical ai infrastructure, resilient scaling, SDG infrastructure, microk8s, azure aks, NVCF deployment, NIM Operator, OSMO deploy, workflow scaling. Don't trigger for: OSMO log summarization or workload-only operations unless infrastructure setup, scaling, validation, or recovery is requested. - Read - Shell Requires the selected component prerequisites, usually kubectl plus either MicroK8s or Azure CLI/Terraform, and OSMO or inference credentials for the chosen target. author: NVIDIA Physical AI tags: - physical-ai - infrastructure - kubernetes - azure - microk8s - osmo - nim-operator - scaling domain: ai-ml languages: - bash - hcl - yaml

Read the [complete installed instructions](../../bundles/0320b1339c074fa2bb0177a7b7c8a9b816c7764975f2540489395145588c3aff/skills/physical-ai-infrastructure-setup-and-resilient-scaling/SKILL.md) before invoking it. Those instructions define required inputs, tool calls, and checks. The quick invocation below is a starting point, not permission to skip that workflow.

- Codex: `Use $physical-ai-infrastructure-setup-and-resilient-scaling for <your task and constraints>.`
- Cursor or Claude Code: `/physical-ai-infrastructure-setup-and-resilient-scaling <your task and constraints>` after installing and confirming discovery. Host-managed and plugin skills may require the original host or plugin namespace.
- Explicit invocation required: follow the skill instructions and host policy.
- Source: `~/.codex/.tmp/plugins/plugins/nvidia/skills/physical-ai-infrastructure-setup-and-resilient-scaling`.
- Resolved source: `~/.codex/.tmp/plugins/plugins/nvidia/skills/physical-ai-infrastructure-setup-and-resilient-scaling`.
- Package source: `~/.codex/.tmp/plugins/plugins/nvidia`.
- Upstream repository: not recorded locally.
- Stable archive entry: `codex-65db1356fecd`.
- Skill content SHA-256: `c333d002cf466c7d6bee5e67d858b333f7f4237f80ff8fdb20f7cb4520795b4c`.
- Support bundle: `0320b1339c074fa2bb0177a7b7c8a9b816c7764975f2540489395145588c3aff`.
- Notices: none found.

Preview installation:

```sh
python3 tools/skills.py install --tool codex --id codex-65db1356fecd
```

Choose `cursor` or `claude` for the other tools. Add `--apply` after reviewing the plan. The installer refuses to replace existing unmanaged skills.

This is a locally available marketplace checkout. Its presence does not prove that the skill or plugin is enabled. Preserve it as an alternative and confirm compatibility before activating it.

No license notice was found in this skill package or the inspected ancestors. Rights remain unspecified. Keep this archive private; do not infer redistribution permission.
