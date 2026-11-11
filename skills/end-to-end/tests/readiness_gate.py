"""Optional evidence-completeness preflight; cannot certify evidence or product quality.

Ledger: revision, requirements [{id, kinds}], evidence [{step, kind, revision,
date, mode, result, surface, procedure, pointer}]. Keep one current evidence row
per step/kind; history belongs in a separate history field. Kinds are source,
unit, mock, browser, live-service, live-device. Run with JSON or --self-test.
"""

import copy
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import unittest

KINDS = {"source", "unit", "mock", "browser", "live-service", "live-device"}


def readiness_gaps(ledger):
    if not isinstance(ledger, dict):
        return ["Ledger must be an object"]
    revision = ledger.get("revision")
    requirements = ledger.get("requirements")
    evidence = ledger.get("evidence", [])
    if not isinstance(revision, str) or not revision.strip():
        return ["Exact revision/diff identity is required"]
    if not isinstance(requirements, list) or not requirements:
        return ["Declare nonempty journey requirements before checking readiness"]
    if not isinstance(evidence, list):
        return ["Evidence must be a list"]
    gaps, seen = [], set()
    for requirement in requirements:
        if not isinstance(requirement, dict):
            gaps.append("Requirement must be an object")
            continue
        step, kinds = requirement.get("id"), requirement.get("kinds")
        if not isinstance(step, str) or not step.strip() or step in seen:
            gaps.append("Requirement IDs must be nonempty and unique")
            continue
        seen.add(step)
        if not isinstance(kinds, list) or not kinds or any(
            not isinstance(kind, str) or kind not in KINDS for kind in kinds
        ):
            gaps.append(f"{step}: declare supported required evidence kinds")
            continue
        for kind in kinds:
            candidates = [item for item in evidence if isinstance(item, dict)
                          and item.get("step") == step and item.get("kind") == kind]
            if len(candidates) > 1:
                gaps.append(f"{step}: ambiguous current {kind} evidence; move superseded records to history")
                continue
            def qualifies(item):
                if not isinstance(item, dict):
                    return False
                if any(item.get(key) != value for key, value in {
                    "step": step, "kind": kind, "revision": revision,
                    "result": "pass",
                }.items()):
                    return False
                if any(not isinstance(item.get(key), str) or not item[key].strip()
                       for key in ("surface", "procedure", "pointer")):
                    return False
                mode = item.get("mode")
                if mode not in ("real", "fixture", "static"):
                    return False
                if kind.startswith("live-") and mode != "real":
                    return False
                if kind == "mock" and mode != "fixture":
                    return False
                try:
                    date = datetime.fromisoformat(item["date"].replace("Z", "+00:00"))
                    return (date.utcoffset() == timezone.utc.utcoffset(date)
                            and date <= datetime.now(timezone.utc))
                except (KeyError, TypeError, ValueError, AttributeError):
                    return False
            if not any(qualifies(item) for item in candidates):
                gaps.append(f"{step}: missing passing {kind} evidence on {revision}")
    return gaps


class ReadinessTests(unittest.TestCase):
    def setUp(self):
        self.ledger = {
            "revision": "abc123+dirty-sha256:example",
            "requirements": [{"id": "capture-to-result", "kinds": ["live-device", "live-service"]}],
            "evidence": [],
        }
        for kind in ("live-device", "live-service"):
            self.ledger["evidence"].append({
                "step": "capture-to-result", "kind": kind,
                "revision": self.ledger["revision"], "date": "2026-01-01T12:00:00Z",
                "mode": "real", "result": "pass", "surface": "authorized test setup",
                "procedure": "capture synthetic request and observe resulting receipt",
                "pointer": "evidence/test-run.txt",
            })

    def test_complete_declared_real_journey_passes_preflight(self):
        self.assertEqual(readiness_gaps(self.ledger), [])

    def test_all_green_mock_suite_does_not_establish_real_journey(self):
        self.ledger["evidence"] = [dict(self.ledger["evidence"][0], kind="mock", mode="fixture") for _ in range(101)]
        self.assertEqual(len(readiness_gaps(self.ledger)), 2)

    def test_missing_or_failed_boundary_stays_open(self):
        for value in ("failed", "blocked", "pending"):
            with self.subTest(value=value):
                self.ledger["evidence"][0]["result"] = value
                self.assertEqual(len(readiness_gaps(self.ledger)), 1)

    def test_stale_revision_or_false_live_label_does_not_pass(self):
        for key, value in (("revision", "old"), ("mode", "fixture")):
            with self.subTest(key=key):
                ledger = copy.deepcopy(self.ledger)
                ledger["evidence"][0][key] = value
                self.assertEqual(len(readiness_gaps(ledger)), 1)

    def test_evidence_requires_timestamp_and_reproducible_pointer(self):
        for key, value in (("date", "2026-01-01"), ("date", "2999-01-01T00:00:00Z"),
                           ("pointer", ""), ("procedure", ""), ("surface", "")):
            with self.subTest(key=key, value=value):
                ledger = copy.deepcopy(self.ledger)
                ledger["evidence"][0][key] = value
                self.assertEqual(len(readiness_gaps(ledger)), 1)

    def test_requirements_cannot_be_empty_or_unknown(self):
        for requirements in ([], [{"id": "x", "kinds": []}], [{"id": "x", "kinds": ["test-count"]}]):
            self.assertTrue(readiness_gaps(dict(self.ledger, requirements=requirements)))

    def test_fixture_prototype_can_pass_its_explicit_scope(self):
        self.ledger["requirements"] = [{"id": "capture-to-result", "kinds": ["mock"]}]
        self.ledger["evidence"] = [dict(self.ledger["evidence"][0], kind="mock", mode="fixture")]
        self.assertEqual(readiness_gaps(self.ledger), [])

    def test_pass_and_failure_candidates_are_ambiguous_in_either_order(self):
        for reverse in (False, True):
            with self.subTest(reverse=reverse):
                ledger = copy.deepcopy(self.ledger)
                failed = dict(ledger["evidence"][0], result="failed")
                ledger["evidence"].append(failed)
                if reverse:
                    ledger["evidence"].reverse()
                self.assertTrue(any("ambiguous" in gap for gap in readiness_gaps(ledger)))

    def test_repaired_current_check_can_supersede_failure_in_history(self):
        self.ledger["history"] = [dict(self.ledger["evidence"][0], result="failed")]
        self.assertEqual(readiness_gaps(self.ledger), [])


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        unittest.main(argv=[sys.argv[0]])
    elif len(sys.argv) == 2:
        try:
            gaps = readiness_gaps(json.loads(Path(sys.argv[1]).read_text()))
        except (OSError, ValueError) as error:
            gaps = [f"Cannot read ledger: {error}"]
        print("\n".join(gaps) if gaps else "Declared evidence complete; review truth, coverage and remaining risks.")
        sys.exit(bool(gaps))
    else:
        sys.exit("Usage: python3 readiness_gate.py LEDGER.json | --self-test")
