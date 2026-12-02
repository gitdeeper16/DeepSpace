"""
exp_005 — K-3.1 instability boundary localization
Stage A: extract critical direction ranges + coarse thresholds from exp_004
Stage B: refine thresholds at 0.001 m step around coarse thresholds,
         at 1 deg step within critical direction ranges only.
Outputs:
  results/instability_boundary.csv
  results/critical_thresholds.csv
  results/boundary_summary.txt
  results/stability_boundary_map.png
"""
import csv
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

EXP4_CSV = Path("../exp_004_k31_joint_sweep/results/joint_sweep.csv")


def load_exp4():
    """Return dict: (round(delta,2), int(round(angle))) -> (min, mean)."""
    table = {}
    with open(EXP4_CSV) as f:
        r = csv.DictReader(f)
        for row in r:
            d = round(float(row["delta_d_m"]), 4)
            a = int(round(float(row["direction_deg"])))
            table[(d, a)] = (float(row["min_margin_m"]), float(row["mean_margin_m"]))
    return table


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    if not EXP4_CSV.exists():
        print(f"ERROR: {EXP4_CSV} not found.")
        sys.exit(1)

    print("Loading exp_004 results...", flush=True)
    table = load_exp4()
    print(f"  loaded {len(table)} (delta, angle) pairs", flush=True)

    deltas_004 = sorted({d for (d, a) in table})
    angles_004 = sorted({a for (d, a) in table if a < 360})  # exclude 360 duplicate

    # --- Stage A: critical directions + coarse thresholds ---
    print("Stage A: extracting critical directions and coarse thresholds...", flush=True)
    coarse = {}  # angle -> (coarse_threshold_delta or None, min_value)
    for a in angles_004:
        first_neg = None
        min_val = +1e9
        for d in deltas_004:
            m, _ = table[(d, a)]
            if m < min_val:
                min_val = m
            if first_neg is None and m < 0.0:
                first_neg = d
        coarse[a] = (first_neg, min_val)

    critical_angles = sorted([a for a in angles_004 if coarse[a][0] is not None])
    print(f"  critical directions (any negative in exp_004): {len(critical_angles)}")
    if critical_angles:
        print(f"  range: {critical_angles[0]}..{critical_angles[-1]} deg "
              f"({len(critical_angles)} values)", flush=True)

    # --- Stage B: refine at 0.001 m step, 1 deg step (all critical angles) ---
    print("Stage B: refining thresholds at 0.001 m step...", flush=True)
    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    steps = 200

    refined = {}  # angle -> (refined_threshold or None, min_margin_at_threshold, min_value)
    total = len(critical_angles)
    for k, a in enumerate(critical_angles):
        coarse_t = coarse[a][0]
        # Search window: [coarse_t - 0.02, coarse_t + 0.02], clipped to [0, 0.20]
        lo = max(0.0, coarse_t - 0.02)
        hi = min(0.20, coarse_t + 0.02)
        d_grid = np.round(np.arange(lo, hi + 1e-9, 0.001), 3)
        first_neg = None
        first_neg_margin = None
        min_val = +1e9
        for d in d_grid:
            rover_p = sim.apply_k31_perturbation(
                base_rover, delta_d=float(d), direction_deg=float(a))
            margins = sim.run_simulation(rover_p, steps=steps)
            m = float(np.min(margins))
            if m < min_val:
                min_val = m
            if first_neg is None and m < 0.0:
                first_neg = float(d)
                first_neg_margin = m
                # We can stop refining at the first crossing.
                break
        refined[a] = (first_neg, first_neg_margin, min_val)
        if (k + 1) % 20 == 0 or (k + 1) == total:
            print(f"  refined {k+1}/{total} critical angles", flush=True)

    # --- Write instability_boundary.csv (full refined map) ---
    with open(results_dir / "instability_boundary.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["direction_deg", "coarse_threshold_m",
                    "refined_threshold_m", "min_margin_at_threshold_m",
                    "note"])
        for a in angles_004:
            c = coarse[a][0]
            if a in refined:
                r, rm, _ = refined[a]
                note = "refined" if r is not None else "no crossing in search window"
                w.writerow([a, f"{c:.4f}" if c is not None else "",
                            f"{r:.4f}" if r is not None else "",
                            f"{rm:.6f}" if rm is not None else "", note])
            else:
                w.writerow([a, "", "", "",
                            "no negative in exp_004 (not refined)"])

    # --- critical_thresholds.csv (only critical directions, refined) ---
    with open(results_dir / "critical_thresholds.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["direction_deg", "coarse_threshold_m",
                    "refined_threshold_m", "min_margin_at_threshold_m"])
        for a in critical_angles:
            c = coarse[a][0]
            r, rm, _ = refined[a]
            w.writerow([a, f"{c:.4f}",
                        f"{r:.4f}" if r is not None else "",
                        f"{rm:.6f}" if rm is not None else ""])

    # --- boundary_summary.txt ---
    lines = []
    lines.append("exp_005 — K-3.1 instability boundary localization")
    lines.append(f"Source: exp_004 joint_sweep.csv ({len(table)} states)")
    lines.append(f"Critical directions (any negative in exp_004): {len(critical_angles)}")
    if critical_angles:
        lines.append(f"Critical direction range: {critical_angles[0]}..{critical_angles[-1]} deg")
    lines.append(f"Refinement step: 0.001 m; search window: +/-0.02 m around coarse threshold")
    lines.append("")
    lines.append("Refined thresholds (direction -> first delta_d with min_margin <= 0):")
    n_refined = 0
    for a in critical_angles:
        r, rm, _ = refined[a]
        if r is not None:
            n_refined += 1
            lines.append(f"  dir={a:3d} deg  coarse={coarse[a][0]:.4f} m  "
                         f"refined={r:.4f} m  min_at_thr={rm:+.6f} m")
        else:
            lines.append(f"  dir={a:3d} deg  coarse={coarse[a][0]:.4f} m  "
                         f"NO REFINED CROSSING in search window")
    lines.append("")
    lines.append(f"Directions with refined threshold: {n_refined}/{len(critical_angles)}")
    if critical_angles and n_refined > 0:
        thr_vals = [refined[a][0] for a in critical_angles if refined[a][0] is not None]
        lines.append(f"Threshold range: {min(thr_vals):.4f} .. {max(thr_vals):.4f} m")
        min_thr_dir = min([a for a in critical_angles if refined[a][0] is not None],
                         key=lambda a: refined[a][0])
        lines.append(f"Most sensitive direction (smallest threshold): "
                     f"{min_thr_dir} deg @ {refined[min_thr_dir][0]:.4f} m")
    lines.append("")
    (results_dir / "boundary_summary.txt").write_text("\n".join(lines))

    # --- Plot: stability boundary map ---
    if critical_angles:
        thr_for_plot = []
        for a in critical_angles:
            r = refined[a][0]
            thr_for_plot.append(r if r is not None else 0.20)
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(critical_angles, thr_for_plot, marker="o", color="crimson",
                label="refined threshold (first min_margin <= 0)")
        ax.axhline(0.20, color="grey", linestyle="--", linewidth=0.8,
                   label="upper bound of exp_004 range (0.20 m)")
        ax.set_xlabel("direction (deg)")
        ax.set_ylabel("threshold delta_d (m)")
        ax.set_title("exp_005 — K-3.1 instability boundary map")
        ax.set_ylim(0, 0.22)
        ax.grid(True, alpha=0.3)
        ax.legend()
        fig.tight_layout()
        fig.savefig(results_dir / "stability_boundary_map.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_005 completed.")
    print(f"  critical directions: {len(critical_angles)}")
    if critical_angles and n_refined > 0:
        thr_vals = [refined[a][0] for a in critical_angles if refined[a][0] is not None]
        print(f"  refined threshold range: {min(thr_vals):.4f} .. {max(thr_vals):.4f} m")
        min_thr_dir = min([a for a in critical_angles if refined[a][0] is not None],
                         key=lambda a: refined[a][0])
        print(f"  most sensitive direction: {min_thr_dir} deg @ "
              f"{refined[min_thr_dir][0]:.4f} m")
    print(f"  outputs in: {results_dir.resolve()}")


if __name__ == "__main__":
    main()
