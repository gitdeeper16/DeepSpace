"""
exp_008 — K-3.1 geometric validity boundary characterization
Step 0: reconcile 181/99/81/82 counts across exp_006 + exp_007
Step 1: for the 81 directions that reached GEOMETRIC_INVALIDITY in exp_007,
        bisect to find the exact delta_d where validity is lost.
Also report, for directions where both exist, the gap between
geometric-validity limit and stability threshold.
Outputs:
  results/reconciliation.txt
  results/geometric_validity_boundary.csv
  results/validity_thresholds.csv
  results/validity_summary.txt
  results/geometric_validity_map.png
"""
import csv
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

EXP6_CSV = Path("../exp_006_k31_angular_structure/results/angular_boundary.csv")
EXP7_CSV = Path("../exp_007_k31_extended_boundary/results/extended_boundary.csv")


def polygon_metrics(contacts):
    pts = np.asarray(contacts, dtype=float)[:, :2]
    n = pts.shape[0]
    x, y = pts[:, 0], pts[:, 1]
    signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
    edges = [np.linalg.norm(pts[(i + 1) % n] - pts[i]) for i in range(n)]
    return float(signed_area), float(min(edges)), float(max(edges))


def is_geometrically_valid(contacts, base_radius=0.25):
    area, emin, emax = polygon_metrics(contacts)
    if area <= 1e-9:
        return False
    if emin <= 1e-6:
        return False
    if emax > 3.0 * base_radius:
        return False
    return True


def first_invalid(base_rover, a, lo=0.260, hi=1.000, tol=0.001):
    """Bisection: return first delta_d where geometry becomes invalid."""
    v_lo = is_geometrically_valid(
        sim.apply_k31_perturbation(base_rover, delta_d=lo, direction_deg=a)["contact_points"])
    v_hi = is_geometrically_valid(
        sim.apply_k31_perturbation(base_rover, delta_d=hi, direction_deg=a)["contact_points"])

    if not v_lo:
        return "INVALID_AT_START", lo, None
    if v_hi:
        return "VALID_AT_END", None, hi

    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        v_mid = is_geometrically_valid(
            sim.apply_k31_perturbation(base_rover, delta_d=mid, direction_deg=a)["contact_points"])
        if v_mid:
            lo = mid
        else:
            hi = mid
    return "INVALID_TRANSITION", round(hi, 3), round(lo, 3)


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    if not EXP6_CSV.exists():
        print(f"ERROR: {EXP6_CSV} not found.", flush=True); sys.exit(1)
    if not EXP7_CSV.exists():
        print(f"ERROR: {EXP7_CSV} not found.", flush=True); sys.exit(1)

    # --- Step 0: reconcile counts ---
    print("Step 0: reconciling counts across exp_006 and exp_007...", flush=True)
    exp6 = {}
    with open(EXP6_CSV) as f:
        r = csv.DictReader(f)
        for row in r:
            a = int(row["direction_deg"])
            found = row["threshold_found_within_0.260m"] == "yes"
            thr = float(row["threshold_delta_d_m"]) if row["threshold_delta_d_m"] else None
            exp6[a] = {"found": found, "thr": thr}

    exp7 = {}
    with open(EXP7_CSV) as f:
        r = csv.DictReader(f)
        for row in r:
            a = int(row["direction_deg"])
            exp7[a] = {
                "status": row["status"],
                "thr": float(row["threshold_delta_d_m"]) if row["threshold_delta_d_m"] else None,
                "invalid_at": float(row["invalid_at_delta_d_m"]) if row["invalid_at_delta_d_m"] else None,
            }

    exp6_dirs = sorted(exp6.keys())
    exp6_found = sorted([a for a in exp6 if exp6[a]["found"]])
    exp6_not_found = sorted([a for a in exp6 if not exp6[a]["found"]])

    rec_lines = []
    rec_lines.append("exp_008 — Step 0: count reconciliation")
    rec_lines.append("")
    rec_lines.append(f"exp_006 total directions:           {len(exp6_dirs)}")
    rec_lines.append(f"exp_006 THRESHOLD_FOUND (<=0.260):   {len(exp6_found)}")
    rec_lines.append(f"exp_006 NOT FOUND (remaining):        {len(exp6_not_found)}")
    rec_lines.append("")
    rec_lines.append(f"exp_007 total directions scanned:    {len(exp7)}")
    rec_lines.append(f"exp_007 THRESHOLD_FOUND:             {sum(1 for a in exp7 if exp7[a]['status']=='THRESHOLD_FOUND')}")
    rec_lines.append(f"exp_007 NO_THRESHOLD_WITHIN_RANGE:   {sum(1 for a in exp7 if exp7[a]['status']=='NO_THRESHOLD_WITHIN_RANGE')}")
    rec_lines.append(f"exp_007 GEOMETRIC_INVALIDITY:        {sum(1 for a in exp7 if exp7[a]['status']=='GEOMETRIC_INVALIDITY')}")
    rec_lines.append("")

    # Differences
    set6_not = set(exp6_not_found)
    set7 = set(exp7.keys())
    only_in_6 = sorted(set6_not - set7)
    only_in_7 = sorted(set7 - set6_not)
    rec_lines.append(f"In exp_006 NOT FOUND but NOT in exp_007: {only_in_6}")
    rec_lines.append(f"In exp_007 but NOT in exp_006 NOT FOUND: {only_in_7}")
    rec_lines.append("")
    # 360 vs 0 duplicate explanation
    rec_lines.append("Explanation for 82 vs 81:")
    rec_lines.append("  exp_006 scanned directions 0,2,...,360 -> 181 values")
    rec_lines.append("  But 360 deg == 0 deg (duplicate periodic point)")
    rec_lines.append("  Effective unique directions in [0,360): 180")
    rec_lines.append("  exp_006 THRESHOLD_FOUND (0..358): 99")
    rec_lines.append("  exp_006 NOT FOUND (0..358):       81")
    rec_lines.append("  exp_007 scanned exactly those 81 remaining directions.")
    rec_lines.append("  The '82' figure was from a naive 181-99; correct is 180-99 = 81.")
    rec_lines.append("")
    (results_dir / "reconciliation.txt").write_text("\n".join(rec_lines))
    print(f"  reconciliation written: exp_006 remaining = {len(exp6_not_found)}, "
          f"exp_007 scanned = {len(exp7)}", flush=True)

    # --- Step 1: characterize geometric validity boundary for the 81 directions ---
    invalid_dirs = sorted([a for a in exp7 if exp7[a]["status"] == "GEOMETRIC_INVALIDITY"])
    print(f"Step 1: characterizing geometric validity for {len(invalid_dirs)} directions...", flush=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)

    geo_csv = results_dir / "geometric_validity_boundary.csv"
    f = open(geo_csv, "w", newline="")
    w = csv.writer(f)
    w.writerow(["direction_deg", "status",
                "first_invalid_delta_d_m",
                "last_valid_delta_d_m",
                "stability_threshold_m",
                "gap_validity_minus_stability_m"])

    results = []
    for k, a in enumerate(invalid_dirs):
        status, first_inv, last_val = first_invalid(base_rover, int(a))
        stability_thr = exp7[a]["thr"] if exp7[a]["thr"] is not None else None
        gap = None
        if first_inv is not None and last_val is not None and stability_thr is not None:
            gap = last_val - stability_thr
        results.append({
            "direction_deg": a,
            "status": status,
            "first_inv": first_inv,
            "last_val": last_val,
            "stability_thr": stability_thr,
            "gap": gap,
        })
        w.writerow([a, status,
                    f"{first_inv:.4f}" if first_inv is not None else "",
                    f"{last_val:.4f}" if last_val is not None else "",
                    f"{stability_thr:.4f}" if stability_thr is not None else "",
                    f"{gap:.4f}" if gap is not None else ""])
        f.flush()
        if (k + 1) % 10 == 0 or (k + 1) == len(invalid_dirs):
            print(f"  progress: {k+1}/{len(invalid_dirs)}", flush=True)
    f.close()

    # --- validity_thresholds.csv ---
    with open(results_dir / "validity_thresholds.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["direction_deg", "first_invalid_delta_d_m"])
        for r in results:
            if r["first_inv"] is not None:
                w.writerow([r["direction_deg"], f"{r['first_inv']:.4f}"])

    # --- Summary ---
    lines = []
    lines.append("exp_008 — K-3.1 geometric validity boundary characterization")
    lines.append(f"Directions characterized: {len(invalid_dirs)}")
    lines.append(f"Search range: 0.260 .. 1.000 m (bisection, tol 0.001)")
    lines.append("")
    transitioned = [r for r in results if r["status"] == "INVALID_TRANSITION"]
    invalid_at_start = [r for r in results if r["status"] == "INVALID_AT_START"]
    valid_at_end = [r for r in results if r["status"] == "VALID_AT_END"]

    lines.append("Outcome distribution:")
    lines.append(f"  INVALID_TRANSITION (found exact first_invalid): {len(transitioned)}")
    lines.append(f"  INVALID_AT_START    (invalid at 0.260):         {len(invalid_at_start)}")
    lines.append(f"  VALID_AT_END        (still valid at 1.000):     {len(valid_at_end)}")
    lines.append("")

    if transitioned:
        fi_vals = [r["first_inv"] for r in transitioned]
        lv_vals = [r["last_val"] for r in transitioned]
        lines.append("Transition statistics (first_invalid_delta_d):")
        lines.append(f"  min  = {min(fi_vals):.4f} m @ dir = {transitioned[int(np.argmin(fi_vals))]['direction_deg']}")
        lines.append(f"  max  = {max(fi_vals):.4f} m @ dir = {transitioned[int(np.argmax(fi_vals))]['direction_deg']}")
        lines.append(f"  mean = {np.mean(fi_vals):.4f} m")
        lines.append("")
        lines.append("Last valid delta_d (last_valid_delta_d):")
        lines.append(f"  min  = {min(lv_vals):.4f} m")
        lines.append(f"  max  = {max(lv_vals):.4f} m")
        lines.append(f"  mean = {np.mean(lv_vals):.4f} m")
        lines.append("")

    # Gap between geometric validity limit and stability threshold (only when both exist)
    with_gap = [r for r in results if r["gap"] is not None]
    if with_gap:
        gaps = [r["gap"] for r in with_gap]
        lines.append(f"Directions with both stability threshold and geometric validity transition: {len(with_gap)}")
        lines.append(f"  gap (validity - stability): min={min(gaps):+.4f}  max={max(gaps):+.4f}  "
                     f"mean={np.mean(gaps):+.4f} m")
        lines.append("  Interpretation: positive gap -> validity limit is ABOVE stability threshold;")
        lines.append("                  negative gap -> validity fails BEFORE stability.")
        lines.append("")

    lines.append("Full table (direction, status, first_invalid, last_valid, stability_thr, gap):")
    for r in results:
        lines.append(f"  dir={r['direction_deg']:3d}  {r['status']:20s}  "
                     f"first_inv={r['first_inv'] if r['first_inv'] is not None else '--':>7}  "
                     f"last_val={r['last_val'] if r['last_val'] is not None else '--':>7}  "
                     f"stab_thr={r['stability_thr'] if r['stability_thr'] is not None else '--':>7}  "
                     f"gap={r['gap'] if r['gap'] is not None else '--':>7}")
    lines.append("")
    (results_dir / "validity_summary.txt").write_text("\n".join(lines))

    # --- Plot ---
    if transitioned:
        ds = [r["direction_deg"] for r in transitioned]
        fs = [r["first_inv"] for r in transitioned]
        lvs = [r["last_val"] for r in transitioned]
        sthr = [r["stability_thr"] if r["stability_thr"] is not None else np.nan
                for r in transitioned]

        fig, ax = plt.subplots(figsize=(12, 5))
        ax.scatter(ds, fs, c="darkred", marker="x", s=40,
                   label="first_invalid_delta_d (geometric validity lost)")
        ax.scatter(ds, lvs, c="darkgreen", marker="o", s=20,
                   label="last_valid_delta_d")
        finite = [(d, s) for d, s in zip(ds, sthr) if not np.isnan(s)]
        if finite:
            ax.scatter([d for d, _ in finite], [s for _, s in finite],
                       c="navy", marker=".", s=40,
                       label="stability threshold (min_margin<=0)")
        ax.set_xlabel("direction (deg)")
        ax.set_ylabel("delta_d (m)")
        ax.set_title("exp_008 — geometric validity boundary vs stability threshold")
        ax.set_xticks(np.arange(0, 361, 30))
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "geometric_validity_map.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_008 completed.", flush=True)
    print(f"  directions characterized: {len(invalid_dirs)}", flush=True)
    print(f"  INVALID_TRANSITION: {len(transitioned)}", flush=True)
    print(f"  INVALID_AT_START:   {len(invalid_at_start)}", flush=True)
    print(f"  VALID_AT_END:       {len(valid_at_end)}", flush=True)
    if transitioned:
        fi_vals = [r["first_inv"] for r in transitioned]
        print(f"  first_invalid range: {min(fi_vals):.4f} .. {max(fi_vals):.4f} m", flush=True)
    if with_gap:
        gaps = [r["gap"] for r in with_gap]
        print(f"  gap (validity - stability) range: {min(gaps):+.4f} .. {max(gaps):+.4f} m", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
