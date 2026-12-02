"""
exp_043 — Raw-Minima Continuity Analysis (TASK 4.2)
====================================================

Pure post-processing. Reads ONLY:
  1. audit/results/partial_re_eval.csv   (raw minima phis per mismatch row)
  2. results/magnitude_dependence.csv    (branches_json, for context & matching)

For every mismatch row at (alpha, theta):

  Missing minima (definition (a)):
      every raw phi at theta that has NO match in branches_json(theta)
      within MATCH_TOL_DEG (0.01 deg).

  Continuity classification (per missing minimum):
      Look at raw_phis at theta - ANGULAR_STEP for the same alpha.
      If that row is unavailable OR empty in the partial_re_eval CSV:
          continuity_class = NO_PREV_RAW_OR_EMPTY
          (reason: missing coverage, NOT proof of discontinuity)
      Else:
          dmin = min circ_dist(missing_phi, prev_raw_phi)
          classify by dmin:
              dmin <= 5           -> CONTINUOUS_TIGHT
              5 <  dmin <= 15     -> CONTINUOUS_LOOSE
              15 < dmin <= 30     -> WEAK_CONTINUITY
              30 < dmin <= 60     -> FAR
              dmin >  60          -> DISCONTINUOUS

  Independent flags per record:
      missing_from_branches           : True by construction (definition (a))
      has_raw_ancestor_within_15deg   : True if dmin is not None and dmin <= 15
      previous_raw_available          : True if a non-empty raw_phis exists at theta-2
      previous_raw_count              : number of raw minima at theta-2 (0 if unavailable)

Constraints:
  - No modification of exp_043.py or its outputs.
  - No call to find_local_minima.
  - No margin recomputation.
  - Deterministic.
  - Explicit counts of NO_PREV_RAW_OR_EMPTY and its reason.

Outputs (under audit/results/):
  raw_minima_continuity.csv
  raw_minima_continuity_summary.json
"""
import csv
import json
from pathlib import Path


PARTIAL_CSV  = Path("results/partial_re_eval.csv")
ORIGINAL_CSV = Path("../results/magnitude_dependence.csv")
OUT_DIR      = Path("results")

MATCH_TOL_DEG  = 0.01
ANGULAR_STEP   = 2.0

# Continuity thresholds (degrees)
TH_TIGHT       = 5.0
TH_LOOSE       = 15.0
TH_WEAK        = 30.0
TH_FAR         = 60.0


def circ_dist(a, b):
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def classify_continuity(dmin):
    if dmin is None:
        return "NO_PREV_RAW_OR_EMPTY"
    if dmin <= TH_TIGHT:
        return "CONTINUOUS_TIGHT"
    if dmin <= TH_LOOSE:
        return "CONTINUOUS_LOOSE"
    if dmin <= TH_WEAK:
        return "WEAK_CONTINUITY"
    if dmin <= TH_FAR:
        return "FAR"
    return "DISCONTINUOUS"


def parse_phis(raw_phis_str, row_id, field_name):
    """Parse a JSON list of phis. Returns (list_of_float, error_or_None)."""
    try:
        if not raw_phis_str:
            return [], None
        values = json.loads(raw_phis_str)
        return [float(v) for v in values], None
    except (json.JSONDecodeError, TypeError, ValueError) as e:
        return [], f"row {row_id} ({field_name}): {e}"


def parse_branches(branches_str, row_id):
    """Parse branches_json -> list of phi_deg. Returns (list, error_or_None)."""
    try:
        if not branches_str:
            return [], None
        brs = json.loads(branches_str)
        return [float(b["phi_deg"]) for b in brs], None
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        return [], f"row {row_id} (branches_json): {e}"


def load_partial():
    """
    Load partial_re_eval.csv keyed by (alpha, theta).
    Stores raw_phis, n_raw, n_tracked_recorded.
    """
    table = {}
    errors = []
    with open(PARTIAL_CSV) as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            try:
                alpha = round(float(row["delta_alpha"]), 2)
                theta = round(float(row["theta"]), 4)
            except (KeyError, ValueError) as e:
                errors.append(f"partial row {i} (key): {e}")
                continue
            phis, err = parse_phis(row.get("raw_phis_deg", ""), i,
                                   "raw_phis_deg")
            if err:
                errors.append(err)
                continue
            table[(alpha, theta)] = {
                "raw_phis": phis,
                "n_raw": len(phis),
                "n_tracked_rec": int(row.get("n_tracked_recorded", 0) or 0),
            }
    return table, errors


def load_original_branches():
    """Load branches_json from magnitude_dependence.csv keyed by (alpha, theta)."""
    table = {}
    errors = []
    with open(ORIGINAL_CSV) as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            try:
                alpha = round(float(row["delta_alpha"]), 2)
                theta_str = row["theta"]
                if theta_str == "N/A":
                    continue
                theta = round(float(theta_str), 4)
            except (KeyError, ValueError):
                continue  # zero-alpha reference row — silently skipped by design
            phis, err = parse_branches(row.get("branches_json", ""), i)
            if err:
                errors.append(err)
                continue
            table[(alpha, theta)] = phis
    return table, errors


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    partial, err_p = load_partial()
    branches, err_o = load_original_branches()

    if err_p or err_o:
        print("Parsing errors:", flush=True)
        for e in err_p + err_o:
            print(f"  {e}", flush=True)
        print("", flush=True)

    out_rows = []
    skipped_no_branches = 0
    n_missing_total = 0

    for (alpha, theta), pr in sorted(partial.items()):
        key = (alpha, theta)

        if key not in branches:
            print(f"  SKIP: no original branches at "
                  f"alpha={alpha}, theta={theta}", flush=True)
            skipped_no_branches += 1
            continue

        current_branches = branches[key]
        raw_phis = pr["raw_phis"]

        # Definition (a): a raw minimum is "missing" if no tracked branch
        # at the SAME theta matches it within MATCH_TOL_DEG.
        missing_phis = [
            rp for rp in raw_phis
            if not any(circ_dist(rp, tp) <= MATCH_TOL_DEG
                       for tp in current_branches)
        ]
        n_missing_total += len(missing_phis)

        # Previous raw row (theta - ANGULAR_STEP, circular)
        prev_theta = round((theta - ANGULAR_STEP) % 360.0, 4)
        prev_key = (alpha, prev_theta)
        prev_data = partial.get(prev_key)

        if prev_data is None:
            prev_raw_available = False
            prev_raw_phis = []
            prev_reason = "row_missing_from_partial_csv"
        elif len(prev_data["raw_phis"]) == 0:
            prev_raw_available = False
            prev_raw_phis = []
            prev_reason = "row_present_but_raw_phis_empty"
        else:
            prev_raw_available = True
            prev_raw_phis = prev_data["raw_phis"]
            prev_reason = None

        for mp in missing_phis:
            if not prev_raw_available:
                nearest_phi = None
                dmin = None
                cls = "NO_PREV_RAW_OR_EMPTY"
            else:
                best = min(prev_raw_phis,
                           key=lambda pp: circ_dist(mp, pp))
                nearest_phi = best
                dmin = circ_dist(mp, best)
                cls = classify_continuity(dmin)

            has_within_15 = (dmin is not None and dmin <= TH_LOOSE)

            out_rows.append({
                "delta_alpha": alpha,
                "theta": theta,
                "missing_phi_deg": mp,
                "missing_from_branches": True,
                "nearest_raw_ancestor_phi_deg": nearest_phi,
                "nearest_raw_distance_deg": dmin,
                "continuity_class": cls,
                "has_raw_ancestor_within_15deg": has_within_15,
                "previous_raw_count": len(prev_raw_phis),
                "previous_raw_available": prev_raw_available,
                "previous_raw_unavailable_reason": prev_reason,
                "current_raw_count": len(raw_phis),
                "current_tracked_count": len(current_branches),
            })

    # ---- Write CSV ----
    csv_out = OUT_DIR / "raw_minima_continuity.csv"
    with open(csv_out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "delta_alpha", "theta", "missing_phi_deg",
            "missing_from_branches",
            "nearest_raw_ancestor_phi_deg",
            "nearest_raw_distance_deg",
            "continuity_class",
            "has_raw_ancestor_within_15deg",
            "previous_raw_count",
            "previous_raw_available",
            "previous_raw_unavailable_reason",
            "current_raw_count",
            "current_tracked_count",
        ])
        for r in out_rows:
            w.writerow([
                f"{r['delta_alpha']:.2f}",
                f"{r['theta']:.2f}",
                f"{r['missing_phi_deg']:.3f}",
                "yes" if r["missing_from_branches"] else "no",
                f"{r['nearest_raw_ancestor_phi_deg']:.3f}"
                if r["nearest_raw_ancestor_phi_deg"] is not None else "",
                f"{r['nearest_raw_distance_deg']:.3f}"
                if r["nearest_raw_distance_deg"] is not None else "",
                r["continuity_class"],
                "yes" if r["has_raw_ancestor_within_15deg"] else "no",
                r["previous_raw_count"],
                "yes" if r["previous_raw_available"] else "no",
                r["previous_raw_unavailable_reason"] or "",
                r["current_raw_count"],
                r["current_tracked_count"],
            ])

    # ---- Aggregations ----
    classes = [
        "CONTINUOUS_TIGHT", "CONTINUOUS_LOOSE", "WEAK_CONTINUITY",
        "FAR", "DISCONTINUOUS", "NO_PREV_RAW_OR_EMPTY",
    ]
    per_alpha = {}
    for r in out_rows:
        a = f"{r['delta_alpha']:.2f}"
        per_alpha.setdefault(a, {c: 0 for c in classes})
        per_alpha[a][r["continuity_class"]] += 1

    total_by_class = {c: sum(1 for r in out_rows
                             if r["continuity_class"] == c)
                      for c in classes}

    reasons_prev_unavailable = {}
    for r in out_rows:
        if r["continuity_class"] == "NO_PREV_RAW_OR_EMPTY":
            why = r["previous_raw_unavailable_reason"] or "unknown"
            reasons_prev_unavailable[why] = (
                reasons_prev_unavailable.get(why, 0) + 1)

    has_ancestor_15 = sum(1 for r in out_rows
                          if r["has_raw_ancestor_within_15deg"])

    summary = {
        "inputs": {
            "partial_re_eval_csv": str(PARTIAL_CSV),
            "original_csv":        str(ORIGINAL_CSV),
        },
        "constants": {
            "match_tol_deg":     MATCH_TOL_DEG,
            "angular_step_deg":  ANGULAR_STEP,
            "thresholds_deg": {
                "tight": TH_TIGHT, "loose": TH_LOOSE,
                "weak": TH_WEAK,   "far":   TH_FAR,
            },
        },
        "n_mismatch_rows_processed": len(partial),
        "n_mismatch_rows_skipped_no_branches": skipped_no_branches,
        "n_missing_minima_total": n_missing_total,
        "total_by_class": total_by_class,
        "per_alpha": per_alpha,
        "n_with_raw_ancestor_within_15deg": has_ancestor_15,
        "n_without_raw_ancestor_within_15deg": (
            len(out_rows) - has_ancestor_15),
        "no_prev_raw_breakdown_by_reason": reasons_prev_unavailable,
        "notes": [
            "Definition (a) was used: every raw phi at theta with no match "
            "in branches_json(theta) within MATCH_TOL_DEG is counted as a "
            "missing minimum. Definition (b) is captured by the boolean "
            "has_raw_ancestor_within_15deg and the continuity_class column.",
            "NO_PREV_RAW_OR_EMPTY indicates a COVERAGE gap, not a "
            "geometric discontinuity: the previous theta row either is "
            "absent from partial_re_eval.csv (because it was not a "
            "mismatch row and thus was not re-evaluated), or has an "
            "empty raw_phis list. It must NOT be interpreted as "
            "evidence of a new branch.",
            "CONTINUOUS_TIGHT / CONTINUOUS_LOOSE (<= 15 deg) suggest a "
            "plausible raw-minima ancestor, i.e. possible continuity "
            "missed by track_branch. Proving continuity requires the "
            "margin signature of each minimum, which is outside this "
            "task's scope.",
            "WEAK_CONTINUITY / FAR are intermediate; they indicate a "
            "raw ancestor exists but only at a large angular offset.",
            "DISCONTINUOUS (> 60 deg) indicates no plausible raw "
            "ancestor within 60 deg at theta - 2.",
            "This script performs pure post-processing: no "
            "find_local_minima call, no margin recomputation, no "
            "modification of exp_043.py or its outputs.",
        ],
    }
    (OUT_DIR / "raw_minima_continuity_summary.json").write_text(
        json.dumps(summary, indent=2))

    # ---- Console ----
    print("Raw-minima continuity analysis completed.", flush=True)
    print(f"  mismatch rows processed      : {len(partial)}", flush=True)
    print(f"  mismatch rows skipped (no branches at theta) : "
          f"{skipped_no_branches}", flush=True)
    print(f"  missing minima total         : {n_missing_total}", flush=True)
    print("  continuity_class totals:", flush=True)
    for c in classes:
        print(f"    {c:24s} : {total_by_class[c]}", flush=True)
    print(f"  with raw ancestor <= 15 deg  : {has_ancestor_15}", flush=True)
    print(f"  without raw ancestor <= 15 deg: "
          f"{len(out_rows) - has_ancestor_15}", flush=True)
    print("  per-alpha:", flush=True)
    for a in sorted(per_alpha):
        row = per_alpha[a]
        print(f"    alpha={a}: " +
              " | ".join(f"{c}={row[c]}" for c in classes),
              flush=True)
    if reasons_prev_unavailable:
        print("  NO_PREV_RAW_OR_EMPTY reasons:", flush=True)
        for why, cnt in reasons_prev_unavailable.items():
            print(f"    {why}: {cnt}", flush=True)
    print(f"  outputs in                   : {OUT_DIR.resolve()}", flush=True)


if __name__ == "__main__":
    main()
