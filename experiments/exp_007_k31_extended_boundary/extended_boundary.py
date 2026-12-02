"""
exp_007 — K-3.1 extended instability boundary mapping
Target: the 82 directions that had no threshold <= 0.260 m in exp_006
Search: 0.260 .. 1.000 m (bisection, resolution 0.001 m)
Geometric validity check applied at each delta_d
Outputs:
  results/extended_boundary.csv
  results/complete_angular_boundary.csv   (merged exp_006 + exp_007)
  results/threshold_distribution.csv
  results/extended_boundary_summary.txt
  results/complete_boundary_map.png
"""
import csv
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

STEPS = 50
EXP6_CSV = Path("../exp_006_k31_angular_structure/results/angular_boundary.csv")


def polygon_metrics(contacts):
    """Return (signed_area, min_edge, max_edge)."""
    pts = np.asarray(contacts, dtype=float)[:, :2]
    n = pts.shape[0]
    x, y = pts[:, 0], pts[:, 1]
    signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
    edges = [np.linalg.norm(pts[(i + 1) % n] - pts[i]) for i in range(n)]
    return float(signed_area), float(min(edges)), float(max(edges))


def is_geometrically_valid(contacts, base_radius=0.25):
    area, emin, emax = polygon_metrics(contacts)
    if area <= 1e-9:
        return False, "non_positive_area"
    if emin <= 1e-6:
        return False, "degenerate_edge"
    if emax > 3.0 * base_radius:
        return False, "excessive_span"
    return True, "ok"


def min_margin_at(base_rover, d, a):
    rover_p = sim.apply_k31_perturbation(
        base_rover, delta_d=float(d), direction_deg=float(a))
    margins = sim.run_simulation(rover_p, steps=STEPS)
    return float(np.min(margins))


def search_threshold(base_rover, a, lo=0.260, hi=1.000, tol=0.001):
    """Return (status, threshold, margin). Status in THRESHOLD_FOUND / NO_THRESHOLD / GEOMETRIC_INVALIDITY."""
    # Check validity of geometric configuration at lo and hi
    rover_lo = sim.apply_k31_perturbation(base_rover, delta_d=lo, direction_deg=a)
    rover_hi = sim.apply_k31_perturbation(base_rover, delta_d=hi, direction_deg=a)
    v_lo, why_lo = is_geometrically_valid(rover_lo["contact_points"])
    v_hi, why_hi = is_geometrically_valid(rover_hi["contact_points"])

    if not v_lo and not v_hi:
        # Entire range invalid; check where it becomes invalid
        # Find first invalid delta_d by simple scan (coarse)
        d_scan = np.arange(lo, hi + 1e-9, 0.01)
        first_invalid = None
        for d in d_scan:
            rover_p = sim.apply_k31_perturbation(base_rover, delta_d=float(d), direction_deg=a)
            v, _ = is_geometrically_valid(rover_p["contact_points"])
            if not v:
                first_invalid = float(d)
                break
        return "GEOMETRIC_INVALIDITY", first_invalid, None

    if not v_hi:
        # Find first invalid within [lo, hi] via bisection on validity
        dlo, dhi = lo, hi
        first_invalid = None
        for _ in range(20):
            mid = 0.5 * (dlo + dhi)
            rover_p = sim.apply_k31_perturbation(base_rover, delta_d=mid, direction_deg=a)
            v, _ = is_geometrically_valid(rover_p["contact_points"])
            if v:
                dlo = mid
            else:
                first_invalid = mid
                dhi = mid
        return "GEOMETRIC_INVALIDITY", first_invalid, None

    m_lo = min_margin_at(base_rover, lo, a)
    m_hi = min_margin_at(base_rover, hi, a)
    if m_hi > 0.0:
        return "NO_THRESHOLD_WITHIN_RANGE", None, m_hi

    # Bisect within [lo, hi]
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        m_mid = min_margin_at(base_rover, mid, a)
        if m_mid <= 0.0:
            hi = mid
        else:
            lo = mid
    m_hi = min_margin_at(base_rover, hi, a)
    if m_hi <= 0.0:
        return "THRESHOLD_FOUND", round(hi, 3), m_hi
    return "NO_THRESHOLD_WITHIN_RANGE", None, m_hi


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    if not EXP6_CSV.exists():
        print(f"ERROR: {EXP6_CSV} not found.", flush=True)
        sys.exit(1)

    # Load exp_006 to determine which directions still need scanning
    exp6 = {}
    with open(EXP6_CSV) as f:
        r = csv.DictReader(f)
        for row in r:
            a = int(row["direction_deg"])
            found = row["threshold_found_within_0.260m"] == "yes"
            thr = float(row["threshold_delta_d_m"]) if row["threshold_delta_d_m"] else None
            exp6[a] = (found, thr)

    remaining = sorted([a for a in exp6 if not exp6[a][0]])
    print(f"Directions to scan: {len(remaining)}", flush=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    ext_csv = results_dir / "extended_boundary.csv"
    f = open(ext_csv, "w", newline="")
    w = csv.writer(f)
    w.writerow(["direction_deg", "status", "threshold_delta_d_m",
                "min_margin_at_threshold_m", "invalid_at_delta_d_m"])

    for k, a in enumerate(remaining):
        status, thr, m = search_threshold(base_rover, int(a))
        invalid_at = thr if status == "GEOMETRIC_INVALIDITY" else None
        w.writerow([int(a), status,
                    f"{thr:.4f}" if (status == "THRESHOLD_FOUND" and thr is not None) else "",
                    f"{m:.6f}" if (status == "THRESHOLD_FOUND" and m is not None) else "",
                    f"{invalid_at:.4f}" if invalid_at is not None else ""])
        f.flush()
        if (k + 1) % 10 == 0 or (k + 1) == len(remaining):
            print(f"  progress: {k+1}/{len(remaining)}  (dir={a}, status={status})", flush=True)
    f.close()

    # --- Merge exp_006 + exp_007 ---
    ext = {}
    with open(ext_csv) as f2:
        r = csv.DictReader(f2)
        for row in r:
            a = int(row["direction_deg"])
            ext[a] = row

    complete = []
    for a in sorted(set(list(exp6.keys()) + list(ext.keys()))):
        if a in exp6 and exp6[a][0]:
            complete.append({"direction_deg": a, "status": "THRESHOLD_FOUND",
                             "threshold_delta_d_m": exp6[a][1],
                             "source": "exp_006"})
        elif a in ext:
            st = ext[a]["status"]
            thr = float(ext[a]["threshold_delta_d_m"]) if ext[a]["threshold_delta_d_m"] else None
            complete.append({"direction_deg": a, "status": st,
                             "threshold_delta_d_m": thr,
                             "source": "exp_007"})
        else:
            complete.append({"direction_deg": a, "status": "UNKNOWN",
                             "threshold_delta_d_m": None, "source": "-"})

    with open(results_dir / "complete_angular_boundary.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["direction_deg", "status", "threshold_delta_d_m", "source"])
        for r in complete:
            w.writerow([r["direction_deg"], r["status"],
                        f"{r['threshold_delta_d_m']:.4f}" if r["threshold_delta_d_m"] is not None else "",
                        r["source"]])

    # --- Threshold distribution ---
    found = [r for r in complete if r["status"] == "THRESHOLD_FOUND"]
    no_thr = [r for r in complete if r["status"] == "NO_THRESHOLD_WITHIN_RANGE"]
    invalid = [r for r in complete if r["status"] == "GEOMETRIC_INVALIDITY"]
    unknown = [r for r in complete if r["status"] == "UNKNOWN"]

    with open(results_dir / "threshold_distribution.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["category", "count"])
        w.writerow(["THRESHOLD_FOUND", len(found)])
        w.writerow(["NO_THRESHOLD_WITHIN_RANGE", len(no_thr)])
        w.writerow(["GEOMETRIC_INVALIDITY", len(invalid)])
        w.writerow(["UNKNOWN", len(unknown)])

    # --- Summary ---
    lines = []
    lines.append("exp_007 — K-3.1 extended instability boundary mapping")
    lines.append(f"Directions scanned (no threshold <= 0.260 in exp_006): {len(remaining)}")
    lines.append(f"Search range: 0.260 .. 1.000 m (bisection, resolution 0.001)")
    lines.append(f"Steps per simulation: {STEPS}")
    lines.append("")
    lines.append("Outcome distribution:")
    lines.append(f"  THRESHOLD_FOUND        = {len(found)}")
    lines.append(f"  NO_THRESHOLD_WITHIN_RANGE = {len(no_thr)}")
    lines.append(f"  GEOMETRIC_INVALIDITY   = {len(invalid)}")
    lines.append(f"  UNKNOWN                = {len(unknown)}")
    lines.append("")
    if found:
        thr_vals = [r["threshold_delta_d_m"] for r in found]
        lines.append("Extended thresholds found:")
        lines.append(f"  min = {min(thr_vals):.4f} m @ dir = {found[int(np.argmin(thr_vals))]['direction_deg']}")
        lines.append(f"  max = {max(thr_vals):.4f} m @ dir = {found[int(np.argmax(thr_vals))]['direction_deg']}")
        lines.append(f"  mean = {np.mean(thr_vals):.4f} m")
        lines.append(f"  std  = {np.std(thr_vals):.4f} m")
        lines.append("")
    if no_thr:
        lines.append(f"Directions with NO threshold within [0.260, 1.000] m: {len(no_thr)}")
        lines.append(f"  direction list: {[r['direction_deg'] for r in no_thr]}")
        lines.append("")
    if invalid:
        lines.append(f"Directions where GEOMETRIC_INVALIDITY reached before threshold: {len(invalid)}")
        for r in invalid[:10]:
            lines.append(f"  dir={r['direction_deg']}  (invalid at ~{r['threshold_delta_d_m']:.4f} m)" if r['threshold_delta_d_m'] else f"  dir={r['direction_deg']}")
        lines.append("")
    (results_dir / "extended_boundary_summary.txt").write_text("\n".join(lines))

    # --- Plot: complete boundary map ---
    dirs = [r["direction_deg"] for r in complete if r["status"] == "THRESHOLD_FOUND"]
    thrs = [r["threshold_delta_d_m"] for r in complete if r["status"] == "THRESHOLD_FOUND"]
    no_dirs = [r["direction_deg"] for r in complete if r["status"] == "NO_THRESHOLD_WITHIN_RANGE"]
    inv_dirs = [r["direction_deg"] for r in complete if r["status"] == "GEOMETRIC_INVALIDITY"]

    fig, ax = plt.subplots(figsize=(12, 5))
    if dirs:
        ax.scatter(dirs, thrs, c="navy", s=20, label=f"THRESHOLD_FOUND ({len(dirs)})")
    if no_dirs:
        ax.scatter(no_dirs, [1.05] * len(no_dirs), c="red", marker="x", s=40,
                   label=f"NO_THRESHOLD_WITHIN_RANGE ({len(no_dirs)})")
    if inv_dirs:
        ax.scatter(inv_dirs, [1.02] * len(inv_dirs), c="orange", marker="^", s=40,
                   label=f"GEOMETRIC_INVALIDITY ({len(inv_dirs)})")
    ax.set_xlabel("direction (deg)")
    ax.set_ylabel("threshold delta_d (m)")
    ax.set_title("exp_007 — complete angular boundary map (exp_006 + exp_007)")
    ax.set_xticks(np.arange(0, 361, 30))
    ax.set_ylim(0, 1.10)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "complete_boundary_map.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_007 completed.", flush=True)
    print(f"  extended directions scanned: {len(remaining)}", flush=True)
    print(f"  THRESHOLD_FOUND: {len(found)}", flush=True)
    print(f"  NO_THRESHOLD_WITHIN_RANGE: {len(no_thr)}", flush=True)
    print(f"  GEOMETRIC_INVALIDITY: {len(invalid)}", flush=True)
    if found:
        print(f"  extended threshold range: "
              f"{min(r['threshold_delta_d_m'] for r in found):.4f} .. "
              f"{max(r['threshold_delta_d_m'] for r in found):.4f} m", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
