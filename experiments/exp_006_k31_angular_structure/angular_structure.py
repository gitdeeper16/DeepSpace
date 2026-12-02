"""
exp_006 — K-3.1 angular structure of the instability boundary
FAST version: bisection search per direction (target resolution 0.001 m)
direction: 0..360 deg (step 2, 181 values; 360 == 0)
Search range: 0.100 .. 0.260 m (covers exp_005 range + margin)
steps per simulation: 50 (down from 200) — sufficient for min_margin comparison
Resumable: reads existing angular_boundary.csv, skips completed directions.
"""
import csv
import os
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

STEPS = 50


def min_margin_at(base_rover, d, a):
    rover_p = sim.apply_k31_perturbation(
        base_rover, delta_d=float(d), direction_deg=float(a))
    margins = sim.run_simulation(rover_p, steps=STEPS)
    return float(np.min(margins))


def bisect_threshold(base_rover, a, lo=0.100, hi=0.260, tol=0.001):
    """Bisection: find first d with min_margin <= 0. Assumes monotone decreasing."""
    m_lo = min_margin_at(base_rover, lo, a)
    m_hi = min_margin_at(base_rover, hi, a)
    if m_lo <= 0.0:
        return lo, m_lo
    if m_hi > 0.0:
        return None, None
    # Bisection on interval [lo, hi]
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        m_mid = min_margin_at(base_rover, mid, a)
        if m_mid <= 0.0:
            hi = mid
        else:
            lo = mid
    # Final check: return first crossing (hi side)
    m_hi = min_margin_at(base_rover, hi, a)
    if m_hi <= 0.0:
        return round(hi, 3), m_hi
    return None, None


def local_extrema(values, indices, mode="min"):
    out = []
    n = len(values)
    for k in range(1, n - 1):
        if mode == "min" and values[k] < values[k-1] and values[k] < values[k+1]:
            out.append(int(indices[k]))
        elif mode == "max" and values[k] > values[k-1] and values[k] > values[k+1]:
            out.append(int(indices[k]))
    return out


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)
    csv_path = results_dir / "angular_boundary.csv"

    directions = list(range(0, 361, 2))  # 0,2,...,360

    # Resumable: read existing results
    done = {}
    if csv_path.exists():
        with open(csv_path) as f:
            r = csv.DictReader(f)
            for row in r:
                try:
                    a = int(row["direction_deg"])
                    t = float(row["threshold_delta_d_m"]) if row["threshold_delta_d_m"] else None
                    m = float(row["min_margin_at_threshold_m"]) if row["min_margin_at_threshold_m"] else None
                    done[a] = (t, m)
                except (ValueError, KeyError):
                    continue
        print(f"Resuming: {len(done)} directions already done.", flush=True)
    else:
        with open(csv_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["direction_deg", "threshold_delta_d_m",
                        "min_margin_at_threshold_m", "threshold_found_within_0.260m"])
        print(f"Starting fresh: {len(directions)} directions to scan.", flush=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)

    # Open file in append mode
    f = open(csv_path, "a", newline="")
    w = csv.writer(f)

    todo = [a for a in directions if a not in done]
    print(f"Directions remaining: {len(todo)}", flush=True)

    for k, a in enumerate(todo):
        thr, m = bisect_threshold(base_rover, int(a))
        done[a] = (thr, m)
        w.writerow([int(a),
                    f"{thr:.4f}" if thr is not None else "",
                    f"{m:.6f}" if m is not None else "",
                    "yes" if thr is not None else "no"])
        f.flush()
        if (k + 1) % 10 == 0 or (k + 1) == len(todo):
            print(f"  progress: {k+1}/{len(todo)}  (dir={a})", flush=True)
    f.close()

    # --- Assemble arrays ---
    dirs = np.array(sorted(done.keys()), dtype=int)
    thr_arr = np.array([done[a][0] if done[a][0] is not None else np.nan
                        for a in dirs], dtype=float)
    finite_mask = ~np.isnan(thr_arr)
    core_mask = finite_mask & (dirs < 360)
    core_dirs = dirs[core_mask]
    core_thr = thr_arr[core_mask]

    print(f"Total directions scanned: {len(dirs)}", flush=True)
    print(f"Thresholds found (0..358): {int(core_mask.sum())}", flush=True)

    # --- Extrema ---
    idx_min = local_extrema(core_thr, core_dirs, mode="min")
    idx_max = local_extrema(core_thr, core_dirs, mode="max")

    with open(results_dir / "boundary_extrema.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["type", "direction_deg", "threshold_delta_d_m"])
        for a in idx_min:
            j = np.where(core_dirs == a)[0][0]
            w.writerow(["local_min", int(a), f"{core_thr[j]:.4f}"])
        for a in idx_max:
            j = np.where(core_dirs == a)[0][0]
            w.writerow(["local_max", int(a), f"{core_thr[j]:.4f}"])

    # --- Summary ---
    lines = []
    lines.append("exp_006 — K-3.1 angular structure of the instability boundary")
    lines.append(f"Directions scanned: {len(dirs)} (0..360 deg, step 2)")
    lines.append(f"Method: bisection (resolution 0.001 m, range 0.100..0.260 m)")
    lines.append(f"Steps per simulation: {STEPS}")
    lines.append(f"Directions with threshold found: {int(core_mask.sum())}/{len(core_dirs)}")
    lines.append("")
    residuals = None
    if len(core_thr) > 0:
        lines.append(f"Core (0..358 deg) threshold statistics:")
        lines.append(f"  min  = {np.min(core_thr):.4f} m @ dir = {core_dirs[np.argmin(core_thr)]}")
        lines.append(f"  max  = {np.max(core_thr):.4f} m @ dir = {core_dirs[np.argmax(core_thr)]}")
        lines.append(f"  mean = {np.mean(core_thr):.4f} m")
        lines.append(f"  std  = {np.std(core_thr):.4f} m")
        lines.append("")
        lines.append(f"Local minima ({len(idx_min)}):")
        for a in idx_min:
            j = np.where(core_dirs == a)[0][0]
            lines.append(f"  dir={a:3d} deg  threshold={core_thr[j]:.4f} m")
        lines.append(f"Local maxima ({len(idx_max)}):")
        for a in idx_max:
            j = np.where(core_dirs == a)[0][0]
            lines.append(f"  dir={a:3d} deg  threshold={core_thr[j]:.4f} m")
        lines.append("")
        # Periodicity residuals
        lines.append("Periodicity analysis (shift 120 deg):")
        res_list = []
        for k in range(len(core_dirs)):
            target = (core_dirs[k] + 120) % 360
            j = np.where(core_dirs == target)[0]
            if len(j) > 0:
                res_list.append(core_thr[k] - core_thr[j[0]])
        if res_list:
            residuals = np.array(res_list)
            lines.append(f"  120-deg residual: mean={residuals.mean():+.4f} m, "
                         f"std={residuals.std():.4f} m, "
                         f"|max|={np.max(np.abs(residuals)):.4f} m")
    lines.append("")
    (results_dir / "angular_boundary_summary.txt").write_text("\n".join(lines))

    # --- Plots ---
    if len(core_thr) > 0:
        fig, ax = plt.subplots(figsize=(11, 5))
        ax.plot(core_dirs, core_thr, marker=".", color="navy", linewidth=1.2,
                label="threshold delta_d (bisection)")
        if idx_min:
            ax.scatter([a for a in idx_min],
                       [core_thr[np.where(core_dirs == a)[0][0]] for a in idx_min],
                       color="green", zorder=5, s=60,
                       label=f"local minima ({len(idx_min)})")
        if idx_max:
            ax.scatter([a for a in idx_max],
                       [core_thr[np.where(core_dirs == a)[0][0]] for a in idx_max],
                       color="darkorange", zorder=5, s=60,
                       label=f"local maxima ({len(idx_max)})")
        ax.set_xlabel("direction (deg)")
        ax.set_ylabel("threshold delta_d (m)")
        ax.set_title("exp_006 — K-3.1 angular structure of instability boundary")
        ax.set_xticks(np.arange(0, 361, 30))
        ax.grid(True, alpha=0.3)
        ax.legend()
        fig.tight_layout()
        fig.savefig(results_dir / "angular_boundary_plot.png", dpi=120)
        plt.close(fig)

        fig, ax = plt.subplots(figsize=(11, 5))
        ax.plot(core_dirs, core_thr, marker=".", color="navy", label="original")
        for shift, col, mk in [(120, "crimson", "x"), (240, "darkgreen", "^")]:
            sd = (core_dirs + shift) % 360
            order = np.argsort(sd)
            ax.plot(sd[order], core_thr[order], marker=mk,
                    color=col, linestyle="--", alpha=0.6,
                    label=f"shifted by {shift} deg")
        ax.set_xlabel("direction (deg)")
        ax.set_ylabel("threshold delta_d (m)")
        ax.set_title("exp_006 — 120-deg periodicity test")
        ax.set_xticks(np.arange(0, 361, 30))
        ax.grid(True, alpha=0.3)
        ax.legend()
        fig.tight_layout()
        fig.savefig(results_dir / "boundary_periodicity_analysis.png", dpi=120)
        plt.close(fig)

    # --- Console summary ---
    print("exp_006 completed.", flush=True)
    print(f"  directions with threshold: {int(core_mask.sum())}/{len(core_dirs)}", flush=True)
    if len(core_thr) > 0:
        print(f"  core threshold range: {np.min(core_thr):.4f} .. "
              f"{np.max(core_thr):.4f} m", flush=True)
        print(f"  min @ dir={core_dirs[np.argmin(core_thr)]}, "
              f"max @ dir={core_dirs[np.argmax(core_thr)]}", flush=True)
        print(f"  local minima: {len(idx_min)}, local maxima: {len(idx_max)}", flush=True)
        if residuals is not None:
            print(f"  120-deg residual |max| = {np.max(np.abs(residuals)):.4f} m",
                  flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
