"""
exp_043 — Post-Run Local-Minimum Tracking Audit
Reads ../results/magnitude_dependence.csv (original Exp_043 output, unchanged).
Identifies rows where n_minima != branches_tracked and classifies the
discrepancy as far as the CSV allows.

IMPORTANT LIMITATION (stated in output):
  The CSV stores only successfully tracked minima in branches_json.
  It does not preserve the full output of find_local_minima per direction.
  Therefore disappearance vs tracking failure cannot be fully distinguished
  from the CSV alone; only the angular displacement of tracked minima and
  the count mismatch can be reported.

Outputs (under audit/results/):
  tracking_audit.csv
  tracking_audit_summary.json
  report.txt
"""
import csv
import json
from pathlib import Path

CSV_IN = Path("../results/magnitude_dependence.csv")
OUT_DIR = Path("results")
BRANCH_TOL_DEG = 15.0
TARGET_ALPHAS = [0.15, 0.20]


def circ_dist(a, b):
    d = abs(a - b)
    return min(d, 360.0 - d)


def load_rows():
    rows = []
    with open(CSV_IN) as f:
        r = csv.DictReader(f)
        for row in r:
            try:
                alpha = float(row["delta_alpha"])
                theta = row["theta"]
                theta_f = float(theta) if theta != "N/A" else None
                branches = json.loads(row["branches_json"]) if row["branches_json"] else []
                rows.append({
                    "delta_alpha": alpha,
                    "theta": theta_f,
                    "theta_str": theta,
                    "n_minima": int(row["n_minima"]),
                    "branches": branches,
                    "branches_tracked": int(row["branches_tracked"]),
                    "winning_branch": row["winning_branch"],
                    "winning_edge": row["winning_edge"],
                    "winning_margin": (float(row["winning_margin"])
                                       if row["winning_margin"] else None),
                    "gap": float(row["gap"]) if row["gap"] else None,
                })
            except (ValueError, KeyError, json.JSONDecodeError):
                continue
    return rows


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    rows = load_rows()
    print(f"Loaded {len(rows)} rows from {CSV_IN}", flush=True)

    # Only non-zero, non-N/A rows have meaningful theta
    rows_scan = [r for r in rows if r["theta"] is not None]
    print(f"Rows with valid theta: {len(rows_scan)}", flush=True)

    # Filter to alphas of interest for detailed analysis
    target = [r for r in rows_scan if round(r["delta_alpha"], 2) in TARGET_ALPHAS]

    # --- Audit CSV: per-row mismatch and shift info ---
    audit_rows = []
    unresolved = []
    confirmed_shift_gt_tol = []
    confirmed_shift_le_tol = []
    missing_in_branches = []

    # Group by delta_alpha, sorted by theta
    by_alpha = {}
    for r in rows_scan:
        by_alpha.setdefault(round(r["delta_alpha"], 2), []).append(r)
    for a in by_alpha:
        by_alpha[a].sort(key=lambda x: x["theta"])

    for alpha in sorted(by_alpha.keys()):
        seq = by_alpha[alpha]
        for idx, r in enumerate(seq):
            prev = seq[idx - 1] if idx > 0 else seq[-1]  # circular wrap
            n_min = r["n_minima"]
            n_tracked = r["branches_tracked"]
            mismatch = n_min != n_tracked
            # For each tracked branch, find nearest prev tracked branch by phi
            shifts = []
            for b in r["branches"]:
                if prev["branches"]:
                    best_prev = min(prev["branches"],
                                    key=lambda pb: circ_dist(pb["phi_deg"], b["phi_deg"]))
                    d = circ_dist(best_prev["phi_deg"], b["phi_deg"])
                    shifts.append(d)
                else:
                    shifts.append(None)
            max_shift = max((s for s in shifts if s is not None), default=None)
            audit_rows.append({
                "delta_alpha": alpha,
                "theta": r["theta"],
                "n_minima": n_min,
                "branches_tracked": n_tracked,
                "mismatch": mismatch,
                "n_untracked": n_min - n_tracked,
                "max_shift_from_prev_deg": max_shift,
                "winning_edge": r["winning_edge"],
                "n_branches_in_json": len(r["branches"]),
            })
            # Classify
            if mismatch:
                if max_shift is not None and max_shift > BRANCH_TOL_DEG:
                    confirmed_shift_gt_tol.append(
                        (alpha, r["theta"], n_min, n_tracked, max_shift))
                else:
                    unresolved.append((alpha, r["theta"], n_min, n_tracked, max_shift))
                if n_tracked < n_min:
                    missing_in_branches.append(
                        (alpha, r["theta"], n_min, n_tracked))
            elif n_min == n_tracked and max_shift is not None:
                if max_shift > BRANCH_TOL_DEG:
                    confirmed_shift_gt_tol.append(
                        (alpha, r["theta"], n_min, n_tracked, max_shift))
                else:
                    confirmed_shift_le_tol.append(
                        (alpha, r["theta"], n_min, n_tracked, max_shift))

    # --- Write audit CSV ---
    with open(OUT_DIR / "tracking_audit.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha", "theta", "n_minima", "branches_tracked",
                    "mismatch", "n_untracked", "max_shift_from_prev_deg",
                    "winning_edge", "n_branches_in_json"])
        for r in audit_rows:
            w.writerow([f"{r['delta_alpha']:.2f}", f"{r['theta']:.2f}",
                        r["n_minima"], r["branches_tracked"],
                        "yes" if r["mismatch"] else "no",
                        r["n_untracked"],
                        f"{r['max_shift_from_prev_deg']:.3f}"
                        if r["max_shift_from_prev_deg"] is not None else "",
                        r["winning_edge"],
                        r["n_branches_in_json"]])

    # --- Counts per alpha ---
    per_alpha_counts = {}
    for alpha in sorted(by_alpha.keys()):
        a_rows = [r for r in audit_rows if r["delta_alpha"] == alpha]
        per_alpha_counts[alpha] = {
            "n_theta": len(a_rows),
            "n_mismatch": sum(1 for r in a_rows if r["mismatch"]),
            "n_untracked_total": sum(r["n_untracked"] for r in a_rows),
            "max_shift": max((r["max_shift_from_prev_deg"]
                              for r in a_rows
                              if r["max_shift_from_prev_deg"] is not None),
                             default=None),
        }

    # --- Summary JSON ---
    summary = {
        "csv_in": str(CSV_IN),
        "n_rows_total": len(rows),
        "n_rows_with_theta": len(rows_scan),
        "target_alphas": TARGET_ALPHAS,
        "branch_tol_deg": BRANCH_TOL_DEG,
        "per_alpha_counts": per_alpha_counts,
        "confirmed_shift_gt_tol_count": len(confirmed_shift_gt_tol),
        "confirmed_shift_le_tol_count": len(confirmed_shift_le_tol),
        "unresolved_count": len(unresolved),
        "missing_in_branches_count": len(missing_in_branches),
        "confirmed_shift_gt_tol_examples": confirmed_shift_gt_tol[:5],
        "unresolved_examples": unresolved[:10],
        "missing_in_branches_examples": missing_in_branches[:10],
        "limitation": (
            "The CSV stores only successfully tracked minima in branches_json. "
            "It does not preserve the full output of find_local_minima per direction. "
            "Therefore genuine disappearance vs tracking failure cannot be fully "
            "distinguished from the CSV alone. If a minimum is missing from branches_json "
            "AND n_minima > branches_tracked, the row is classified as 'unresolved' "
            "unless the tracked shifts already exceed BRANCH_TOL_DEG."
        ),
    }
    (OUT_DIR / "tracking_audit_summary.json").write_text(json.dumps(summary, indent=2))

    # --- Report ---
    lines = []
    lines.append("Exp_043 Post-Run Tracking Audit — Report")
    lines.append("")
    lines.append(f"Input: {CSV_IN}")
    lines.append(f"Rows total: {len(rows)}, rows with valid theta: {len(rows_scan)}")
    lines.append(f"Target alphas: {TARGET_ALPHAS}")
    lines.append(f"Branch tolerance: {BRANCH_TOL_DEG} deg")
    lines.append("")
    lines.append("Per-alpha counts:")
    for alpha, c in per_alpha_counts.items():
        lines.append(f"  alpha={alpha:.2f}: n_theta={c['n_theta']}, "
                     f"n_mismatch={c['n_mismatch']}, "
                     f"n_untracked_total={c['n_untracked_total']}, "
                     f"max_shift={c['max_shift']:.3f} deg"
                     if c['max_shift'] is not None
                     else f"  alpha={alpha:.2f}: n_theta={c['n_theta']}, "
                          f"n_mismatch={c['n_mismatch']}, "
                          f"n_untracked_total={c['n_untracked_total']}, "
                          f"max_shift=None")
    lines.append("")
    lines.append(f"Confirmed tracking failures (shift > {BRANCH_TOL_DEG} deg): "
                 f"{len(confirmed_shift_gt_tol)}")
    for ex in confirmed_shift_gt_tol[:10]:
        lines.append(f"  alpha={ex[0]:.2f}, theta={ex[1]:.2f}, "
                     f"n_min={ex[2]}, n_tracked={ex[3]}, shift={ex[4]:.2f} deg")
    lines.append("")
    lines.append(f"Unresolved (n_minima > n_tracked, shift <= {BRANCH_TOL_DEG} deg): "
                 f"{len(unresolved)}")
    for ex in unresolved[:10]:
        lines.append(f"  alpha={ex[0]:.2f}, theta={ex[1]:.2f}, "
                     f"n_min={ex[2]}, n_tracked={ex[3]}")
    lines.append("")
    lines.append("LIMITATION:")
    lines.append(summary["limitation"])
    lines.append("")
    lines.append("Next step (if unresolved persists):")
    lines.append("  Re-apply find_local_minima on the SAME geometry at the")
    lines.append("  unresolved (alpha, theta) pairs — post-processing only,")
    lines.append("  not a full Exp_043 rerun. This is required to distinguish")
    lines.append("  disappearance from tracking failure.")
    (OUT_DIR / "report.txt").write_text("\n".join(lines))

    # --- Console ---
    print("exp_043 tracking audit completed.", flush=True)
    for alpha, c in per_alpha_counts.items():
        print(f"  alpha={alpha:.2f}: n_mismatch={c['n_mismatch']}, "
              f"n_untracked_total={c['n_untracked_total']}", flush=True)
    print(f"  confirmed shift > tol: {len(confirmed_shift_gt_tol)}", flush=True)
    print(f"  unresolved: {len(unresolved)}", flush=True)
    print(f"  missing in branches_json: {len(missing_in_branches)}", flush=True)
    print(f"  outputs in: {OUT_DIR.resolve()}", flush=True)


if __name__ == "__main__":
    main()
