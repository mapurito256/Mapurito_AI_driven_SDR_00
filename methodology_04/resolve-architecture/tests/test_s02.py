#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fail-closed tests for Ctx 02. Run from the skill root:

    python3 -m unittest discover -s tests -v

Each test takes the green seed, injects exactly one defect, and asserts the
engine rejects it. The required rejections (from the implementation prompt):
  - a DEC with no REQ cite must be rejected (RM-25);
  - weights fixed AFTER scoring must be rejected (G02-2);
  - a winner that violates an eliminatory criterion must be rejected (G02-3);
  - a graph with a cycle must be rejected (G02-5).
Plus: the clean seed passes all gates, and the engine (not the model) chooses.
"""
import copy
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import rules_engine as E  # noqa: E402

CASE = os.path.join(ROOT, "calibration", "case-seed")


def load(name):
    with open(os.path.join(CASE, name), "r", encoding="utf-8") as fh:
        return json.load(fh)


class Ctx02Tests(unittest.TestCase):
    def setUp(self):
        self.record = load("record.json")
        self.baseline = load("requirements-baseline.json")

    def gates(self, record=None, baseline=None):
        record = record if record is not None else self.record
        baseline = baseline if baseline is not None else self.baseline
        results, _ = E.run_hard_gates(record, baseline)
        return E.all_errors(results)

    # ----- the clean seed passes ----- #
    def test_clean_seed_passes_all_gates(self):
        self.assertEqual(self.gates(), [], "the clean seed must pass every gate")

    # ----- required rejection 1: DEC with no REQ ----- #
    def test_dec_without_req_rejected(self):
        r = copy.deepcopy(self.record)
        for d in r["items"]["DEC"]:
            if d["id"] == "DEC-03":
                d["cites"] = []  # drop every REQ cite
        errs = self.gates(record=r)
        self.assertTrue(any("RM-25" in e and "DEC-03" in e for e in errs),
                        "a DEC citing no REQ must be rejected")

    # ----- required rejection 2: weights fixed after scoring ----- #
    def test_weights_after_scoring_rejected(self):
        r = copy.deepcopy(self.record)
        # Change a weight WITHOUT re-freezing: the frozen hash no longer matches.
        for c in r["items"]["CRT"]:
            if c["id"] == "CRT-01a":
                c["weight"] = 0.9
        errs = self.gates(record=r)
        self.assertTrue(any("G02-2" in e for e in errs),
                        "weights changed after the freeze must be rejected")

    def test_scored_before_freeze_rejected(self):
        r = copy.deepcopy(self.record)
        r["freeze"]["frozen_at"] = 5000  # later than every scored_at
        errs = self.gates(record=r)
        self.assertTrue(any("G02-2" in e for e in errs),
                        "scoring before the freeze is an impossible order")

    # ----- required rejection 3: winner violates an eliminatory criterion ----- #
    def test_winner_violates_eliminatory_rejected(self):
        r = copy.deepcopy(self.record)
        # Make the chosen alternative of DEC-04 fail its eliminatory criterion.
        for d in r["items"]["DEC"]:
            if d["id"] == "DEC-04":
                d["matrix"]["ALT-04a"]["CRT-04a"] = 0  # now fails REQ-05 eliminatory
        errs = self.gates(record=r)
        self.assertTrue(any("G02-3" in e and "DEC-04" in e for e in errs),
                        "a winner failing an eliminatory criterion must be rejected")

    # ----- required rejection 4: cyclic graph ----- #
    def test_cyclic_graph_rejected(self):
        r = copy.deepcopy(self.record)
        r["items"]["DEP"].append({"id": "DEP-99", "producer": "CMP-04",
                                  "consumer": "CMP-01", "representation": "loop",
                                  "link_type": "data"})
        errs = self.gates(record=r)
        self.assertTrue(any("G02-5" in e and "cycle" in e for e in errs),
                        "a dependency cycle must be rejected")

    # ----- the engine chooses, not the model ----- #
    def test_engine_overrides_model_choice(self):
        r = copy.deepcopy(self.record)
        for d in r["items"]["DEC"]:
            if d["id"] == "DEC-01":
                d["chosen"] = "ALT-01b"  # the losing alternative
        errs = self.gates(record=r)
        self.assertTrue(any("G02-3" in e and "DEC-01" in e for e in errs),
                        "the model cannot pick a winner the engine disagrees with")

    # ----- stale / unfrozen input ----- #
    def test_unfrozen_baseline_rejected(self):
        b = copy.deepcopy(self.baseline)
        b["status"] = "candidate"
        errs = self.gates(baseline=b)
        self.assertTrue(any("G02-1" in e for e in errs),
                        "a non-frozen Requirements Baseline must be rejected")

    # ----- coverage: an orphan component ----- #
    def test_orphan_component_rejected(self):
        r = copy.deepcopy(self.record)
        r["items"]["CMP"].append({"id": "CMP-99", "text": "unrequested widget",
                                  "realization": "software", "belonging": "system",
                                  "assignment": [], "from_dec": None,
                                  "origin": "proposed"})
        errs = self.gates(record=r)
        self.assertTrue(any("K1b" in e and "CMP-99" in e for e in errs),
                        "a component justified by no REQ must be rejected")


if __name__ == "__main__":
    unittest.main(verbosity=2)
