"""
exp_043 — Missing Minima Classification (TASK 4.1)
==================================================

Pure post-processing. Reads two existing CSVs only:
  1. audit/results/partial_re_eval.csv    (raw minima phis, per mismatch row)
  2. results/magnitude_dependence.csv     (original branches_json, per row)

For every raw minimum that is NOT represented in the original
branches_json (matched circularly within MATCH_TOL_DEG), we measure
its angular distance to the TRACKED branches of the IMMEDIATELY
PRECEDING theta row (theta - ANGULAR_STEP) for the same delta_alpha,
and classify it as:

  NEAR_ANCESTOR              : min distance to any previously tracked
                               branch is <  BRANCH_TOL_DEG.
  FAR_FROM_ANCESTOR          : min distance >= BRANCH_TOL_DEG.
  NO_PREVIOUS_TRACKED_BRANCH : the previous theta row has zero tracked
                               branches to compare against.

Notes
-----
- "FAR_FROM_ANCESTOR" does NOT prove the minimum is geometrically new.
  It only says: no tracked ancestor exists within the current tracking
  tolerance. Proving emergence requires additional geometric analysis.
- No call to find_local_minima.
- No margin recomputation.
- No modification of exp_043.py or its outputs.

Outputs
-------
  audit/results/missing_minima_classification.csv
  audit/results/missing_minima_classification_summary.json
"""
import csv
import json
import math
from pathlib import Path


PARTIAL_CSV  = Path("results/partial_re_eval.csv")          # under audit/
ORIGINAL_CSV = Path("../results/magnitude_dependence.csv")  # exp_043 original
OUT_DIR      = Path("results")

MATCH_TOL_DEG = 0.01     # tolerance for "this raw minimum == this tracked branch"
BRANCH_TOL_DEG = 15.0    # same as exp_043.BRANCH_TOL_DEG
ANGULAR_STEP = 2.0       # matches exp_043.ANGULAR_STEP


def circ_dist(a, b):
    """Circular angular distance in degrees, in [0, 180]."""
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def parse_raw_phis(raw_phis_str, row_id):
    """Parse raw_phis_deg field. Returns (list, error_or_None)."""
    try:
        phis = json.loads(raw_phis_str) if raw_phis_str else []
        return [float(p) for p in phis], None
    except (json.JSONDecodeError, TypeError, ValueError) as e:
        return [], f"row {row_id}: raw_phis_deg parse error: {e}"


def parse_branches(branches_str, row_id):
    """Parse branches_json. Returns (list_of_phi, error_or_None)."""
    try:
        brs = json.loads(branches_str) if branches_str else []
        phis = [float(b["phi_deg"]) for b in brs]
        return phis, None
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        return [], f"row {row_id}: branches_json parse error: {e}"


def load_partial_rows():
    """Load mismatch rows from partial_re_eval.csv."""
    rows = []
    errors = []
    with open(PARTIAL_CSV) as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            try:
                alpha = float(row["delta_alpha"])
                theta = float(row["theta"])
            except (KeyError, ValueError) as e:
                errors.append(f"partial row {i}: {e}")
                continue
            phis, err = parse_raw_phis(row.get("raw_phis_deg", ""), i)
            if err:
                errors.append(err)
                continue
            rows.append({
                "delta_alpha": alpha,
                "theta": theta,
                "raw_phis": phis,
                "n_raw": int(row.get("n_minima_raw", len(phis)) or len(phis)),
                "n_tracked_rec": int(row.get("n_tracked_recorded", 0) or 0),
            })
    return rows, errors


def load_original_branches():
    """Load branches_json from magnitude_dependence.csv, keyed by (alpha, theta)."""
    table = {}
    errors = []
    with open(ORIGINAL_CSV) as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            try:
                alpha = float(row["delta_alpha"])
                theta_str = row["theta"]
                if theta_str == "N/A":
                    continue
                theta = float(theta_str)
            except (KeyError, ValueError):
                # expected for the zero-alpha reference row — skip silently
                continue
            phis, err = parse_branches(row.get("branches_json", ""), i)
            if err:
                errors.append(err)
                continue
            table[(round(alpha, 2), round(theta, 4))] = phis
    return table, errors


def build_previous_lookup(table):
    """For each (alpha, theta) key, return tracked phis at (theta - ANGULAR_STEP).

    Uses circular wrap: if previous key not found, try theta - ANGULAR_STEP mod 360.
    """
    lookup = {}
    for (alpha, theta), phis in table.items():
        prev_theta = (theta - ANGULAR_STEP) % 360.0
        prev_key = (alpha, round(prev_theta, 4))
        lookup[(alpha, theta)] = table.get(prev_key, None)  # None => not found
    return lookup


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    partial_rows, err_partial = load_partial_rows()
    branches_table, err_orig = load_original_branches()

    if err_partial or err_orig:
        print("Parsing errors encountered:", flush=True)
        for e in err_partial + err_orig:
            print(f"  {e}", flush=True)
        print("", flush=True)

    prev_lookup = build_previous_lookup(branches_table)

    out_rows = []
    skipped = 0
    n_missing_total = 0

    for r in partial_rows:
        alpha = round(r["delta_alpha"], 2)
        theta = round(r["theta"], 4)
        key = (alpha, theta)

        if key not in branches_table:
            print(f"  SKIP: no original branches for alpha={alpha}, theta={theta}",
                  flush=True)
            skipped += 1
            continue

        current_tracked = branches_table[key]
        prev_tracked = prev_lookup.get(key, None)

        # Identify missing minima: raw phis with no tracked match within MATCH_TOL
        missing_phis = []
        for rp in r["raw_phis"]:
            if not any(circ_dist(rp, tp) <= MATCH_TOL_DEG
                       for tp in current_tracked):
                missing_phis.append(rp)

        n_missing_total += len(missing_phis)

        for mp in missing_phis:
            if prev_tracked is None:
                classification = "NO_PREVIOUS_TRACKED_BRANCH"
                nearest_phi = None
                distance = None
            elif len(prev_tracked) == 0:
                classification = "NO_PREVIOUS_TRACKED_BRANCH"
                nearest_phi = None
                distance = None
            else:
                dists = [(circ_dist(mp, pp), pp) for pp in prev_tracked]
                distance, nearest_phi = min(dists, key=lambda x: x[0])
                if distance < BRANCH_TOL_DEG:
                    classification = "NEAR_ANCESTOR"
                else:
                    classification = "FAR_FROM_ANCESTOR"

            out_rows.append({
                "delta_alpha": alpha,
                "theta": r["theta"],
                "missing_phi_deg": mp,
                "nearest_previous_phi_deg": nearest_phi,
                "angular_distance_deg": distance,
                "classification": classification,
                "previous_tracked_count": (
                    len(prev_tracked) if prev_tracked is not None else 0
                ),
                "current_raw_minima_count": r["n_raw"],
                "current_tracked_count": len(current_tracked),
            })

    # ---- Write classification CSV ----
    with open(OUT_DIR / "missing_minima_classification.csv", "w",
              newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "delta_alpha", "theta", "missing_phi_deg",
            "nearest_previous_phi_deg", "angular_distance_deg",
            "classification", "previous_tracked_count",
            "current_raw_minima_count", "current_tracked_count",
        ])
        for r in out_rows:
            w.writerow([
                f"{r['delta_alpha']:.2f}",
                f"{r['theta']:.2f}",
                f"{r['missing_phi_deg']:.3f}",
                f"{r['nearest_previous_phi_deg']:.3f}"
                if r["nearest_previous_phi_deg"] is not None else "",
                f"{r['angular_distance_deg']:.3f}"
                if r["angular_distance_deg"] is not None else "",
                r["classification"],
                r["previous_tracked_count"],
                r["current_raw_minima_count"],
                r["current_tracked_count"],
            ])

    # ---- Per-alpha, per-classification summary ----
    per_alpha = {}
    for r in out_rows:
        a = f"{r['delta_alpha']:.2f}"
        per_alpha.setdefault(a, {
            "NEAR_ANCESTOR": 0,
            "FAR_FROM_ANCESTOR": 0,
            "NO_PREVIOUS_TRACKED_BRANCH": 0,
        })
        per_alpha[a][r["classification"]] += 1

    total_counts = {
        "NEAR_ANCESTOR": sum(1 for r in out_rows
                             if r["classification"] == "NEAR_ANCESTOR"),
        "FAR_FROM_ANCESTOR": sum(1 for r in out_rows
                                 if r["classification"] == "FAR_FROM_ANCESTOR"),
        "NO_PREVIOUS_TRACKED_BRANCH": sum(
            1 for r in out_rows
            if r["classification"] == "NO_PREVIOUS_TRACKED_BRANCH"),
    }

    summary = {
        "inputs": {
            "partial_re_eval_csv": str(PARTIAL_CSV),
            "original_csv":        str(ORIGINAL_CSV),
        },
        "constants": {
            "match_tol_deg":    MATCH_TOL_DEG,
            "branch_tol_deg":   BRANCH_TOL_DEG,
            "angular_step_deg": ANGULAR_STEP,
        },
        "n_mismatch_rows_processed": len(partial_rows),
        "n_mismatch_rows_skipped":   skipped,
        "n_missing_minima_total":    n_missing_total,
        "classification_totals":     total_counts,
        "per_alpha":                 per_alpha,
        "parse_error_count":         len(err_partial) + len(err_orig),
        "parse_errors":              (err_partial + err_orig)[:20],
        "notes": [
            "FAR_FROM_ANCESTOR does NOT prove geometric emergence.",
            "It only says: no tracked branch from the previous theta "
            "lies within BRANCH_TOL_DEG of this missing minimum, under "
            "the current tracking criterion.",
            "NEAR_ANCESTOR suggests the missing minimum had a tracked "
            "ancestor within tolerance but was still not linked — a "
            "candidate indicator of a track_branch limitation.",
            "NO_PREVIOUS_TRACKED_BRANCH: no comparison is possible; "
            "the previous theta row had zero tracked branches.",
            "This script is pure post-processing: no find_local_minima "
            "call, no margin recomputation, no modification of any "
            "original Exp_043 file.",
        ],
    }
    (OUT_DIR / "missing_minima_classification_summary.json").write_text(
        json.dumps(summary, indent=2))

    # ---- Console ----
    print("Missing minima classification completed.", flush=True)
    print(f"  mismatch rows processed : {len(partial_rows)}", flush=True)
    print(f"  mismatch rows skipped   : {skipped}", flush=True)
    print(f"  missing minima total    : {n_missing_total}", flush=True)
    print("  classification totals:", flush=True)
    for k, v in total_counts.items():
        print(f"    {k:28s} : {v}", flush=True)
    print("  per-alpha:", flush=True)
    for a, counts in sorted(per_alpha.items()):
        print(f"    alpha={a}: "
              f"NEAR={counts['NEAR_ANCESTOR']}, "
              f"FAR={counts['FAR_FROM_ANCESTOR']}, "
              f"NO_PREV={counts['NO_PREVIOUS_TRACKED_BRANCH']}",
              flush=True)
    if summary["parse_error_count"] > 0:
        print(f"  parse errors: {summary['parse_error_count']} "
              f"(see summary JSON)", flush=True)
    print(f"  outputs in              : {OUT_DIR.resolve()}", flush=True)


if __name__ == "__main__":
    main()
