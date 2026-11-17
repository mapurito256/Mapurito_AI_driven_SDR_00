#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rules_engine.py - Ctx 02 (Architecture and Design Resolution) rule engine.

Pure Python, standard library only. No dependencies, no frameworks. This file
extends the shared engine design of Ctx 00/01 (same helpers: sha256, literal
citation verification, fail-closed gate runner). For viability it is a
self-contained script so the skill runs in isolation with fixed paths; the
shared core is duplicated rather than imported (a noted MVP cut).

Model/engine split (see SKILL.md):
  - The MODEL proposes alternatives, situates evidence per cell, and assigns an
    anchored-scale level. It NEVER chooses.
  - The ENGINE (this file) runs the eliminatory filter, the weighted sum, the
    sensitivity analysis, cycle detection and the topological order, and the
    hard gates. It is FAIL-CLOSED: on any inconsistency it accumulates errors
    and does NOT freeze. No model approves its own output; gate 2 is a person.

Commands (each reads JSON and writes JSON or prints a report):
  admit        02.1  Integrity of the Requirements Baseline + instantiate/verify
                     the decision-class catalog. Fail-closed (G02-1).
  freeze-criteria 02.3  Freeze CRT + weights + scales with a hash and timestamp,
                     BEFORE any scoring. Fail-closed (G02-2 setup).
  trade-study  02.4  Eliminatory filter first, weighted sum over survivors,
                     sensitivity; the ENGINE recomputes the winner and marks
                     each DEC robust / non-robust. Fail-closed (G02-2, G02-3).
  graph        02.5  Acyclic CMP/DEP graph + topological order = plan.
                     Fail-closed (G02-5).
  coverage     02.6  K1a / K1b / K2 / K3. Fail-closed (G02-4).
  gate         02.7  Re-run ALL hard gates of gate 2. Fail-closed.
  freeze       02.7  Freeze Selected Architecture + Implementation Plan with
                     Status + hash. Fail-closed (RM-16).

Rigor profile = MVP (N0 only, main line). Hard gates implemented:
  SCHEMA, G02-1 (input integrity), G02-2 (freeze-before-scoring, order of
  hashes/timestamps), G02-3 (eliminatory filter first; winner passes all
  eliminatory), G02-4 (coverage K1a/K1b/K2/K3), G02-5 (acyclic graph +
  topological order = plan), plus content N0: RM-25 (every DEC cites a REQ),
  RM-26 (criteria derived from requirements; >=2 ALT in critical decisions).
Sensitivity marks robust/non-robust; a non-robust decision is LISTED, not
blocked (it goes to the person at gate 2).

OUT of scope (reference/notice, not implemented): branch 02.4b (model & data)
and gates G02-6/G02-7, blind probe (manual), event log/telemetry, adjust-stage,
strict hash versioning, n>=3 runs, the full six-section DEE. Deferred on purpose.
"""

import argparse
import hashlib
import json
import sys

# --------------------------------------------------------------------------- #
# Closed vocabularies (RM-12 analogue). The engine is the single source of
# truth; the reference docs mirror these in prose.
# --------------------------------------------------------------------------- #

ORIGINS = {"declared", "derived", "proposed"}
REALIZATION = {"software", "acquired", "assembly"}
BELONGING = {"system", "dataset_bench"}
LINK_TYPES = {"data", "rf_signal"}
CRT_KINDS = {"eliminatory", "weighted"}
MATURITY = {"classical", "emergent"}

# Required closed fields per Ctx 02 item type. Items also carry id/text and,
# when origin is declared/derived, a `cita`.
SCHEMA = {
    "DCL": ["id", "text", "critical", "applicable"],
    "ALT": ["id", "dcl", "text", "maturity", "origin"],
    "CRT": ["id", "dcl", "text", "kind", "derives_from"],
    "DEC": ["id", "dcl", "chosen", "matrix", "rationale", "cites", "scored_at"],
    "CMP": ["id", "text", "realization", "belonging", "assignment"],
    "DEP": ["id", "producer", "consumer", "representation", "link_type"],
}
ITEM_TYPES = list(SCHEMA.keys())

# Default sensitivity tolerances (C02-03 is open; these are the MVP values).
WEIGHT_TOL = 0.10      # absolute perturbation applied to each weighted weight
SCALE_TOL = 1          # +/- one anchored level on each qualitative cell


# --------------------------------------------------------------------------- #
# Small helpers (shared core)
# --------------------------------------------------------------------------- #

def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def read_json(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def write_json(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")


def items_of(record, itype):
    return record.get("items", {}).get(itype, []) or []


def baseline_item_ids(baseline, itype):
    return {it.get("id") for it in (baseline.get("items", {}).get(itype, []) or [])}


# --------------------------------------------------------------------------- #
# Schema validation
# --------------------------------------------------------------------------- #

def validate_schema(record):
    errors = []
    items = record.get("items", {})
    seen = {}
    for itype in items:
        if itype not in SCHEMA:
            errors.append("SCHEMA: unknown item type '%s'" % itype)
    for itype, required in SCHEMA.items():
        for it in items_of(record, itype):
            iid = it.get("id", "<no-id>")
            for field in required:
                if field not in it or it[field] in (None, "", []):
                    errors.append("SCHEMA: %s %s missing required field '%s'"
                                  % (itype, iid, field))
            if iid in seen:
                errors.append("SCHEMA: duplicate id '%s'" % iid)
            seen[iid] = itype
            if itype == "ALT":
                if it.get("maturity") not in MATURITY:
                    errors.append("SCHEMA: ALT %s invalid maturity '%s'"
                                  % (iid, it.get("maturity")))
                if it.get("origin") not in ORIGINS:
                    errors.append("SCHEMA: ALT %s invalid origin '%s'"
                                  % (iid, it.get("origin")))
            if itype == "CRT" and it.get("kind") not in CRT_KINDS:
                errors.append("SCHEMA: CRT %s invalid kind '%s'"
                              % (iid, it.get("kind")))
            if itype == "CMP":
                if it.get("realization") not in REALIZATION:
                    errors.append("SCHEMA: CMP %s invalid realization '%s'"
                                  % (iid, it.get("realization")))
                if it.get("belonging") not in BELONGING:
                    errors.append("SCHEMA: CMP %s invalid belonging '%s'"
                                  % (iid, it.get("belonging")))
            if itype == "DEP" and it.get("link_type") not in LINK_TYPES:
                errors.append("SCHEMA: DEP %s invalid link_type '%s'"
                              % (iid, it.get("link_type")))
    return errors


# --------------------------------------------------------------------------- #
# G02-1 - input integrity (02.1)
# --------------------------------------------------------------------------- #

def gate_g1_integrity(record, baseline):
    """The Requirements Baseline is the frozen, matching baseline it claims to
    be, and the decision-class catalog is instantiated without ambiguity."""
    errors = []
    status = baseline.get("status")
    if status != "frozen":
        errors.append("G02-1: Requirements Baseline status is '%s', not 'frozen'"
                      % status)
    declared = baseline.get("frozen_sha256")
    recomputed = sha256_text(canonical(baseline.get("items", {})))
    stored = baseline.get("content_sha256")
    if stored and stored != recomputed:
        errors.append("G02-1: Requirements Baseline content hash mismatch "
                      "(stored %s, recomputed %s)"
                      % (str(stored)[:12], recomputed[:12]))
    if not declared:
        errors.append("G02-1: Requirements Baseline carries no frozen hash")
    # The record must pin the exact baseline hash it worked against.
    pinned = record.get("input", {}).get("requirements_baseline_sha256")
    if pinned and declared and pinned != declared:
        errors.append("G02-1: record pins baseline hash %s but the baseline is "
                      "%s (stale input)" % (pinned[:12], str(declared)[:12]))
    # Each Ctx 02 DFR must arrive with hurquilla + closure criterion.
    for dfr in (baseline.get("items", {}).get("DFR", []) or []):
        if dfr.get("responsible_stage") == "Ctx02":
            if not dfr.get("band"):
                errors.append("G02-1: %s (Ctx02 DFR) has no band (hurquilla)"
                              % dfr.get("id"))
            if not dfr.get("closure_criterion"):
                errors.append("G02-1: %s (Ctx02 DFR) has no closure criterion"
                              % dfr.get("id"))
    # Catalog instantiated: each DCL applicable or excluded with code.
    for dcl in items_of(record, "DCL"):
        if not dcl.get("applicable") and not dcl.get("exclusion"):
            errors.append("G02-1: %s is not applicable but carries no exclusion "
                          "code" % dcl.get("id"))
    return errors


# --------------------------------------------------------------------------- #
# Citations (heritated gate) - every declared/derived item cites an upstream id
# --------------------------------------------------------------------------- #

def gate_citations(record, baseline):
    errors = []
    up = set()
    for t in ("REQ", "LIM", "AC", "OBJ", "SCP", "SRC", "DFR"):
        up |= baseline_item_ids(baseline, t)
    local = {it.get("id") for t in ITEM_TYPES for it in items_of(record, t)}
    known = up | local
    for itype in ITEM_TYPES:
        for it in items_of(record, itype):
            if it.get("origin") in ("declared", "derived"):
                cite = it.get("cita")
                if not cite:
                    errors.append("citations: %s is %s but carries no cita"
                                  % (it.get("id"), it.get("origin")))
                elif cite not in known:
                    errors.append("citations: %s cites unknown id '%s'"
                                  % (it.get("id"), cite))
    return errors


# --------------------------------------------------------------------------- #
# G02-2 - freeze before scoring (02.3 / 02.4)
# --------------------------------------------------------------------------- #

def _criteria_payload(record):
    """The exact object whose hash is frozen in 02.3: criteria + weights +
    scales, in canonical form."""
    payload = []
    for crt in sorted(items_of(record, "CRT"), key=lambda c: c.get("id", "")):
        payload.append({
            "id": crt.get("id"),
            "dcl": crt.get("dcl"),
            "kind": crt.get("kind"),
            "weight": crt.get("weight"),
            "anchored_scale": crt.get("anchored_scale"),
        })
    return payload


def gate_g2_freeze(record):
    """The criteria/weights/scales hash was fixed BEFORE the first score, and it
    matches the current criteria. The control is of ORDER, not of content."""
    errors = []
    freeze = record.get("freeze", {})
    frozen_at = freeze.get("frozen_at")
    frozen_hash = freeze.get("criteria_hash")
    if frozen_at is None or frozen_hash is None:
        errors.append("G02-2: criteria were never frozen (no freeze record); "
                      "run freeze-criteria before trade-study")
        return errors
    actual = sha256_text(canonical(_criteria_payload(record)))
    if actual != frozen_hash:
        errors.append("G02-2: criteria/weights/scales changed after the freeze "
                      "(frozen %s, current %s) - weights fixed after scoring is "
                      "retrospective rationalization" % (frozen_hash[:12], actual[:12]))
    for dec in items_of(record, "DEC"):
        scored_at = dec.get("scored_at")
        if scored_at is None:
            errors.append("G02-2: %s has no scored_at timestamp" % dec.get("id"))
        elif scored_at < frozen_at:
            errors.append("G02-2: %s was scored at %s, BEFORE the freeze at %s "
                          "(impossible order)" % (dec.get("id"), scored_at, frozen_at))
    return errors


# --------------------------------------------------------------------------- #
# Trade study: eliminatory filter -> weighted sum -> sensitivity (02.4)
# The ENGINE computes the winner. The model never chooses.
# --------------------------------------------------------------------------- #

def _crt_by_dcl(record, dcl_id):
    return [c for c in items_of(record, "CRT") if c.get("dcl") == dcl_id]


def _alts_by_dcl(record, dcl_id):
    return [a for a in items_of(record, "ALT") if a.get("dcl") == dcl_id]


def _survivors(dec, elim_crt, alts):
    """Alternatives passing ALL eliminatory criteria (cell == 1)."""
    out = []
    matrix = dec.get("matrix", {})
    for a in alts:
        aid = a.get("id")
        ok = True
        for c in elim_crt:
            cell = matrix.get(aid, {}).get(c.get("id"))
            if cell != 1:
                ok = False
                break
        if ok:
            out.append(aid)
    return out


def _weighted_scores(dec, wtd_crt, survivors):
    scores = {}
    matrix = dec.get("matrix", {})
    for aid in survivors:
        s = 0.0
        for c in wtd_crt:
            w = c.get("weight") or 0.0
            cell = matrix.get(aid, {}).get(c.get("id"), 0)
            s += w * cell
        scores[aid] = s
    return scores


def _argmax(scores):
    if not scores:
        return None
    return max(scores.items(), key=lambda kv: (kv[1], kv[0]))[0]


def _is_robust(dec, wtd_crt, survivors):
    """Non-robust if any single-step perturbation (weight +/-WEIGHT_TOL, or a
    qualitative cell +/-SCALE_TOL clamped to 0..3) changes the winner."""
    base_scores = _weighted_scores(dec, wtd_crt, survivors)
    base_winner = _argmax(base_scores)
    if base_winner is None:
        return True, base_winner
    matrix = dec.get("matrix", {})
    for c in wtd_crt:
        cid = c.get("id")
        base_w = c.get("weight") or 0.0
        for dw in (WEIGHT_TOL, -WEIGHT_TOL):
            perturbed = dict(c)
            perturbed["weight"] = max(0.0, base_w + dw)
            sc = _weighted_scores(dec, [perturbed if x is c else x for x in wtd_crt], survivors)
            if _argmax(sc) != base_winner:
                return False, base_winner
        # Perturb each survivor's qualitative cell for this criterion.
        for aid in survivors:
            orig = matrix.get(aid, {}).get(cid, 0)
            for dv in (SCALE_TOL, -SCALE_TOL):
                newv = min(3, max(0, orig + dv))
                saved = matrix.get(aid, {}).get(cid)
                matrix.setdefault(aid, {})[cid] = newv
                sc = _weighted_scores(dec, wtd_crt, survivors)
                matrix[aid][cid] = saved
                if _argmax(sc) != base_winner:
                    return False, base_winner
    return True, base_winner


def run_trade_study(record):
    """Returns (errors, results) where results[dec_id] = dict with survivors,
    winner, robust. ENGINE chooses; verifies the model's `chosen` equals it."""
    errors = []
    results = {}
    for dec in items_of(record, "DEC"):
        did = dec.get("id")
        dcl = dec.get("dcl")
        alts = _alts_by_dcl(record, dcl)
        crts = _crt_by_dcl(record, dcl)
        elim = [c for c in crts if c.get("kind") == "eliminatory"]
        wtd = [c for c in crts if c.get("kind") == "weighted"]
        survivors = _survivors(dec, elim, alts)
        if not survivors:
            errors.append("G02-3: %s has no alternative surviving the eliminatory "
                          "filter; re-enter 02.2" % did)
            results[did] = {"survivors": [], "winner": None, "robust": None}
            continue
        scores = _weighted_scores(dec, wtd, survivors)
        winner = _argmax(scores)
        robust, _ = _is_robust(dec, wtd, survivors)
        results[did] = {"survivors": survivors, "winner": winner,
                        "robust": robust, "scores": scores}
        # The engine chooses: the model's `chosen` must equal the computed winner.
        if dec.get("chosen") != winner:
            errors.append("G02-3: %s chosen '%s' but the engine computes winner "
                          "'%s' (the model does not choose)"
                          % (did, dec.get("chosen"), winner))
        # G02-3: the winner passes every eliminatory criterion.
        if winner not in survivors:
            errors.append("G02-3: %s winner '%s' does not pass all eliminatory "
                          "criteria" % (did, winner))
    return errors, results


# --------------------------------------------------------------------------- #
# Content N0: RM-25 (every DEC cites a REQ) and RM-26 (criteria derived from
# requirements; >=2 ALT in critical decisions)
# --------------------------------------------------------------------------- #

def gate_content(record, baseline):
    errors = []
    req_ids = baseline_item_ids(baseline, "REQ")
    # RM-25: every DEC cites at least one REQ.
    for dec in items_of(record, "DEC"):
        cites = dec.get("cites", []) or []
        if not any(c in req_ids for c in cites):
            errors.append("RM-25: %s cites no REQ (every decision must trace to "
                          "a requirement)" % dec.get("id"))
        # rationale must cite existing matrix rows (its alternatives).
        matrix = dec.get("matrix", {})
        for ref in (dec.get("rationale_cells", []) or []):
            if ref not in matrix:
                errors.append("RM-25: %s rationale cites row '%s' absent from its "
                              "matrix" % (dec.get("id"), ref))
    # RM-26: each CRT derives from an existing REQ.
    for crt in items_of(record, "CRT"):
        dv = crt.get("derives_from")
        if dv not in req_ids:
            errors.append("RM-26: %s derives from '%s' which is not a REQ "
                          "(criteria must derive from requirements)"
                          % (crt.get("id"), dv))
    # RM-26: >=2 ALT in every critical decision class.
    for dcl in items_of(record, "DCL"):
        if dcl.get("critical") and dcl.get("applicable"):
            n = len(_alts_by_dcl(record, dcl.get("id")))
            if n < 2:
                errors.append("RM-26: critical class %s has %d alternative(s); "
                              ">=2 required" % (dcl.get("id"), n))
    return errors


# --------------------------------------------------------------------------- #
# G02-5 - acyclic graph + topological order = plan (02.5)
# --------------------------------------------------------------------------- #

def topological_order(record):
    """Kahn's algorithm over CMP/DEP. Returns (order, errors). A cycle yields an
    error and a partial order."""
    errors = []
    cmps = [c.get("id") for c in items_of(record, "CMP")]
    cmp_set = set(cmps)
    succ = {c: [] for c in cmps}
    indeg = {c: 0 for c in cmps}
    for dep in items_of(record, "DEP"):
        p, c = dep.get("producer"), dep.get("consumer")
        if p not in cmp_set or c not in cmp_set:
            errors.append("G02-5: %s links unknown component(s) %s -> %s"
                          % (dep.get("id"), p, c))
            continue
        succ[p].append(c)
        indeg[c] += 1
    # Deterministic Kahn: pop smallest id with indegree 0.
    ready = sorted([c for c in cmps if indeg[c] == 0])
    order = []
    while ready:
        n = ready.pop(0)
        order.append(n)
        for m in sorted(succ[n]):
            indeg[m] -= 1
            if indeg[m] == 0:
                ready.append(m)
        ready.sort()
    if len(order) != len(cmps):
        remaining = sorted(set(cmps) - set(order))
        errors.append("G02-5: dependency graph has a cycle; components not "
                      "ordered: %s" % ", ".join(remaining))
    return order, errors


def gate_g5_graph(record):
    _, errors = topological_order(record)
    return errors


# --------------------------------------------------------------------------- #
# G02-4 - coverage K1a / K1b / K2 / K3 (02.6)
# --------------------------------------------------------------------------- #

def gate_g4_coverage(record, baseline):
    errors = []
    reqs = {r.get("id"): r for r in (baseline.get("items", {}).get("REQ", []) or [])}
    dec_ids = {d.get("id") for d in items_of(record, "DEC")}
    cmp_ids = {c.get("id") for c in items_of(record, "CMP")}

    # K1a: each assignable REQ -> a DEC or a CMP.
    covered = set()
    for cmp in items_of(record, "CMP"):
        for a in (cmp.get("assignment", []) or []):
            if a in reqs:
                covered.add(a)
    for dec in items_of(record, "DEC"):
        for c in (dec.get("cites", []) or []):
            if c in reqs:
                covered.add(c)
    for rid, r in reqs.items():
        if r.get("assignable") and rid not in covered:
            errors.append("G02-4 (K1a): REQ %s is assignable but no DEC or CMP "
                          "covers it" % rid)

    # K1b: each CMP -> at least one REQ (or, for dataset_bench, a branch DEC).
    for cmp in items_of(record, "CMP"):
        assigns = cmp.get("assignment", []) or []
        if cmp.get("belonging") == "dataset_bench":
            if not any(a in dec_ids for a in assigns):
                errors.append("G02-4 (K1b): dataset_bench CMP %s has no branch "
                              "DEC justifying it" % cmp.get("id"))
        else:
            if not any(a in reqs for a in assigns):
                errors.append("G02-4 (K1b): CMP %s is justified by no REQ "
                              "(architecture grew on its own)" % cmp.get("id"))

    # K2: each applicable DCL -> a resolved DEC (or not-applicable w/ code).
    resolved = {d.get("dcl") for d in items_of(record, "DEC")}
    for dcl in items_of(record, "DCL"):
        if dcl.get("applicable"):
            if dcl.get("id") not in resolved:
                errors.append("G02-4 (K2): applicable class %s has no DEC"
                              % dcl.get("id"))
        else:
            if not dcl.get("exclusion"):
                errors.append("G02-4 (K2): class %s not applicable without a "
                              "code" % dcl.get("id"))

    # K3: each CRT -> a REQ of origin.
    for crt in items_of(record, "CRT"):
        if crt.get("derives_from") not in reqs:
            errors.append("G02-4 (K3): CRT %s derives from no REQ"
                          % crt.get("id"))
    return errors


# --------------------------------------------------------------------------- #
# Consolidated hard-gate runner (gate / freeze)
# --------------------------------------------------------------------------- #

HARD_GATES = [
    ("SCHEMA", "closed fields per item"),
    ("G02-1", "Requirements Baseline frozen + matching hash; DFR bands"),
    ("CITES", "every declared/derived item cites a known id"),
    ("G02-2", "criteria/weights/scales frozen BEFORE scoring (order of hashes)"),
    ("G02-3", "eliminatory filter first; engine-computed winner passes all elim"),
    ("RM-25/26", "every DEC cites a REQ; CRT derive from REQ; >=2 ALT in critical"),
    ("G02-4", "coverage K1a/K1b/K2/K3"),
    ("G02-5", "acyclic graph; topological order = plan"),
]


def run_hard_gates(record, baseline):
    results = {}
    results["SCHEMA"] = validate_schema(record)
    results["G02-1"] = gate_g1_integrity(record, baseline)
    results["CITES"] = gate_citations(record, baseline)
    results["G02-2"] = gate_g2_freeze(record)
    ts_errors, ts_results = run_trade_study(record)
    results["G02-3"] = ts_errors
    results["RM-25/26"] = gate_content(record, baseline)
    results["G02-4"] = gate_g4_coverage(record, baseline)
    results["G02-5"] = gate_g5_graph(record)
    return results, ts_results


def gate_report(results, ts_results, order):
    lines = []
    for gid, desc in HARD_GATES:
        errs = results.get(gid, [])
        verdict = "GREEN" if not errs else "RED"
        lines.append("  [%-5s] %-10s %s" % (verdict, gid, desc))
        for e in errs:
            lines.append("            - %s" % e)
    # Non-robust decisions are a NOTICE, not a gate: they go to the person.
    nonrobust = [d for d, r in ts_results.items() if r.get("robust") is False]
    lines.append("")
    lines.append("  NOTICE - decisions for the person at gate 2:")
    if nonrobust:
        for d in sorted(nonrobust):
            r = ts_results[d]
            lines.append("    * %s is NON-ROBUST (winner %s flips under tolerance) "
                         "- the person chooses" % (d, r.get("winner")))
    else:
        lines.append("    * none; every decision is robust")
    lines.append("")
    lines.append("  Implementation Plan (topological order of CMP/DEP):")
    lines.append("    %s" % " -> ".join(order) if order else "    <none>")
    return "\n".join(lines)


def all_errors(results):
    out = []
    for gid, _ in HARD_GATES:
        out.extend(results.get(gid, []))
    return out


def consolidate(record, baseline, ts_results, order):
    arch = {
        "project": baseline.get("project"),
        "stage": "Ctx02",
        "status": "candidate",
        "input": {"requirements_baseline_sha256": baseline.get("frozen_sha256")},
        "items": record.get("items", {}),
        "freeze": record.get("freeze", {}),
        "decisions": {
            d: {"winner": r.get("winner"), "robust": r.get("robust"),
                "survivors": r.get("survivors")}
            for d, r in ts_results.items()
        },
        "implementation_plan": order,
    }
    arch["content_sha256"] = sha256_text(canonical(arch["items"]))
    return arch


# --------------------------------------------------------------------------- #
# Command implementations
# --------------------------------------------------------------------------- #

def cmd_admit(args):
    record = read_json(args.record)
    baseline = read_json(args.baseline)
    errs = validate_schema(record) + gate_g1_integrity(record, baseline) \
        + gate_citations(record, baseline)
    if errs:
        print("admit: FAIL-CLOSED (%d error(s))" % len(errs))
        for e in errs:
            print("  - %s" % e)
        return 1
    print("admit: GREEN - Requirements Baseline frozen & matching; catalog "
          "instantiated (%d DCL, %d applicable)"
          % (len(items_of(record, "DCL")),
             sum(1 for d in items_of(record, "DCL") if d.get("applicable"))))
    return 0


def cmd_freeze_criteria(args):
    record = read_json(args.record)
    payload = _criteria_payload(record)
    h = sha256_text(canonical(payload))
    freeze = {"criteria_hash": h, "frozen_at": args.at}
    if args.out:
        record["freeze"] = freeze
        write_json(args.out, record)
    print("freeze-criteria: criteria/weights/scales FROZEN")
    print("  hash %s at t=%s (%d criteria)" % (h[:12], args.at, len(payload)))
    print("  scoring must happen AFTER this timestamp (G02-2 is an order control)")
    return 0


def cmd_trade_study(args):
    record = read_json(args.record)
    g2 = gate_g2_freeze(record)
    if g2:
        print("trade-study: FAIL-CLOSED - criteria not frozen before scoring")
        for e in g2:
            print("  - %s" % e)
        return 1
    errs, results = run_trade_study(record)
    print("trade-study: eliminatory filter -> weighted sum -> sensitivity")
    for did in sorted(results):
        r = results[did]
        tag = "robust" if r.get("robust") else "NON-ROBUST -> person"
        print("  %s: survivors=%s winner=%s [%s]"
              % (did, ",".join(r.get("survivors", [])), r.get("winner"), tag))
    if errs:
        print("trade-study: FAIL-CLOSED (%d error(s))" % len(errs))
        for e in errs:
            print("  - %s" % e)
        return 1
    print("trade-study: GREEN - engine computed every winner; filter ran first")
    return 0


def cmd_graph(args):
    record = read_json(args.record)
    order, errs = topological_order(record)
    if errs:
        print("graph: FAIL-CLOSED")
        for e in errs:
            print("  - %s" % e)
        return 1
    print("graph: GREEN - acyclic; Implementation Plan =")
    print("  %s" % " -> ".join(order))
    return 0


def cmd_coverage(args):
    record = read_json(args.record)
    baseline = read_json(args.baseline)
    errs = gate_g4_coverage(record, baseline)
    if errs:
        print("coverage: FAIL-CLOSED (%d error(s))" % len(errs))
        for e in errs:
            print("  - %s" % e)
        return 1
    print("coverage: GREEN - K1a/K1b/K2/K3 all disposed at 100%")
    return 0


def cmd_gate(args):
    record = read_json(args.record)
    baseline = read_json(args.baseline)
    results, ts_results = run_hard_gates(record, baseline)
    order, _ = topological_order(record)
    print("gate 2: hard gates")
    print(gate_report(results, ts_results, order))
    errs = all_errors(results)
    if errs:
        print("gate 2: FAIL-CLOSED - %d error(s); NOT ready to freeze" % len(errs))
        return 1
    print("gate 2: GREEN - all hard gates pass; the person signs gate 2 "
          "(and chooses any non-robust decision)")
    return 0


def cmd_freeze(args):
    record = read_json(args.record)
    baseline = read_json(args.baseline)
    results, ts_results = run_hard_gates(record, baseline)
    order, _ = topological_order(record)
    errs = all_errors(results)
    print("freeze: re-running all hard gates")
    print(gate_report(results, ts_results, order))
    if errs:
        print("freeze: FAIL-CLOSED - %d error(s); architecture NOT frozen" % len(errs))
        return 1
    arch = consolidate(record, baseline, ts_results, order)
    arch["status"] = "frozen"
    arch["frozen_sha256"] = sha256_text(
        canonical({k: arch[k] for k in sorted(arch) if k != "frozen_sha256"}))
    if args.out:
        write_json(args.out, arch)
        print("freeze: GREEN - Selected Architecture + Implementation Plan FROZEN "
              "-> %s" % args.out)
        print("        content sha256 %s | frozen sha256 %s"
              % (arch["content_sha256"][:12], arch["frozen_sha256"][:12]))
    return 0


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def build_parser():
    p = argparse.ArgumentParser(description="Ctx 02 rule engine (MVP, stdlib).")
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("admit", help="02.1 integrity + catalog")
    s.add_argument("record")
    s.add_argument("--baseline", required=True)
    s.set_defaults(func=cmd_admit)

    s = sub.add_parser("freeze-criteria", help="02.3 freeze CRT+weights+scales")
    s.add_argument("record")
    s.add_argument("--at", required=True, help="freeze timestamp (ISO or int)")
    s.add_argument("--out")
    s.set_defaults(func=cmd_freeze_criteria)

    s = sub.add_parser("trade-study", help="02.4 filter/sum/sensitivity")
    s.add_argument("record")
    s.set_defaults(func=cmd_trade_study)

    s = sub.add_parser("graph", help="02.5 acyclic graph + plan")
    s.add_argument("record")
    s.set_defaults(func=cmd_graph)

    s = sub.add_parser("coverage", help="02.6 K1a/K1b/K2/K3")
    s.add_argument("record")
    s.add_argument("--baseline", required=True)
    s.set_defaults(func=cmd_coverage)

    s = sub.add_parser("gate", help="02.7 all hard gates")
    s.add_argument("record")
    s.add_argument("--baseline", required=True)
    s.set_defaults(func=cmd_gate)

    s = sub.add_parser("freeze", help="02.7 freeze architecture + plan")
    s.add_argument("record")
    s.add_argument("--baseline", required=True)
    s.add_argument("--out")
    s.set_defaults(func=cmd_freeze)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
