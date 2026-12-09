# Use the portable package

Copy this entire `end-to-end` directory, keeping its internal layout, into a skill directory supported by your assistant. Or give the assistant this folder and ask it to read `SKILL.md` and follow the relative references. No companion skill installation is required. Discovery/activation still depends on your host's skill support; this package does not install a runtime or grant access to tools/accounts.

The Markdown workflow works without scripts. Optional validation scripts use Python 3 standard library only:

- `python3 scripts/check-workflow-links.py` checks local references, path containment, prohibited machine-specific paths, and symlinks.
- `python3 scripts/check-workflow-links.py --self-test` exercises its failure cases.
- `python3 tests/readiness_gate.py --self-test` tests the optional evidence ledger.
- `python3 scripts/ready_frontier.py --self-test` tests dependency/resource readiness; pass a plan JSON to inspect its frontier without launching work.

These checks establish package/evidence-record properties, not end-to-end product correctness or model reliability. See [sources and license notices](references/sources.md) for adapted provenance and known limits. Keep the notice with the folder. No private transcripts, bookmark exports, credentials, or machine-specific installation state are needed to use the package.
