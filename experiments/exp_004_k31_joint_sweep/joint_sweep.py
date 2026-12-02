"""
exp_004 — K-3.1 joint magnitude-direction sweep
delta_d  : 0.00 .. 0.20 m  (step 0.01, 21 values)
direction: 0 .. 360 deg    (step 5,   73 values)
Total states: 21 * 73 = 1533
Outputs: results/joint_sweep.csv
         results/joint_summary.txt
         results/stability_heatmap.png
         results/worst_case_profile.png
"""
import csv
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    delta_values = np.round(np.arange(0.00, 0.20 + 1e-9, 0.01), 4)
    directions = np.arange(0, 360 + 5, 5, dtype=float)  # 0,5,...,360
    steps = 200

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)

    n_d = len(delta_values)
    n_a = len(directions)
    total = n_d * n_a

    min_grid = np.full((n_d, n_a), np.nan, dtype=float)
    mean_grid = np.full((n_d, n_a), np.nan, dtype=float)
    neg_count_grid = np.zeros((n_d, n_a), dtype=int)

    csv_path = results_dir / "joint_sweep.csv"
    f = open(csv_path, "w", newline="")
    writer = csv.writer(f)
    writer.writerow(["delta_d_m", "direction_deg", "min_margin_m",
                     "mean_margin_m", "max_margin_m", "n_negative"])

    count = 0
    for i, d in enumerate(delta_values):
        for j, ang in enumerate(directions):
            rover_p = sim.apply_k31_perturbation(
                base_rover, delta_d=float(d), direction_deg=float(ang))
            margins = sim.run_simulation(rover_p, steps=steps)
            s = sim.summarize(margins)
            min_grid[i, j] = s["min"]
            mean_grid[i, j] = s["mean"]
            neg_count_grid[i, j] = s["n_negative"]
            writer.writerow([f"{d:.4f}", f"{ang:.1f}",
                             f"{s['min']:.6f}", f"{s['mean']:.6f}",
                             f"{s['max']:.6f}", s["n_negative"]])
            count += 1
            if count % 100 == 0 or count == total:
                f.flush()
                print(f"  progress: {count}/{total}", flush=True)
    f.close()

    # ---- Analysis ----
    # Exclude 360 column from min/max determination (duplicate of 0).
    j_max = n_a - 1  # index of 360 deg
    min_grid_core = min_grid[:, :j_max]      # 0..355 deg
    dirs_core = directions[:j_max]

    overall_min = float(np.nanmin(min_grid_core))
    idx = np.unravel_index(np.nanargmin(min_grid_core), min_grid_core.shape)
    worst_d = float(delta_values[idx[0]])
    worst_a = float(dirs_core[idx[1]])

    # Per-delta worst direction
    per_delta_worst = []
    for i, d in enumerate(delta_values):
        j = int(np.nanargmin(min_grid_core[i]))
        per_delta_worst.append({
            "delta_d_m": float(d),
            "worst_direction_deg": float(dirs_core[j]),
            "min_margin_m": float(min_grid_core[i, j]),
        })

    # Near-zero / negative states
    near_zero = min_grid_core <= 0.005     # within 5 mm of zero or below
    n_near_zero = int(np.sum(near_zero))
    n_negative = int(np.sum(min_grid_core < 0.0))

    # ---- Summary ----
    lines = []
    lines.append("exp_004 — K-3.1 joint magnitude-direction sweep")
    lines.append(f"delta_d range: {delta_values[0]:.2f} .. {delta_values[-1]:.2f} m "
                 f"(step {delta_values[1]-delta_values[0]:.2f}, {n_d} values)")
    lines.append(f"direction range: 0 .. 360 deg "
                 f"(step {directions[1]-directions[0]:.1f}, {n_a} values)")
    lines.append(f"total states: {total}  (steps per state: {steps})")
    lines.append("")
    lines.append("Overall minimum stability margin (over 0..355 deg):")
    lines.append(f"  min_margin = {overall_min:.6f} m")
    lines.append(f"  at delta_d = {worst_d:.2f} m, direction = {worst_a:.1f} deg")
    lines.append("")
    lines.append("States approaching or crossing zero:")
    lines.append(f"  n_negative (min < 0)     = {n_negative}")
    lines.append(f"  n_near_zero (min <= 5mm) = {n_near_zero}")
    if n_negative > 0:
        neg_ij = np.argwhere(min_grid_core < 0.0)
        first = neg_ij[np.lexsort((neg_ij[:,1], neg_ij[:,0]))[0]]
        lines.append(f"  first negative at delta_d = {delta_values[first[0]]:.2f} m, "
                     f"direction = {dirs_core[first[1]]:.1f} deg "
                     f"(min = {min_grid_core[first[0], first[1]]:.6f} m)")
    lines.append("")
    lines.append("Worst direction per delta_d:")
    for r in per_delta_worst:
        lines.append(f"  delta_d={r['delta_d_m']:.2f} m  "
                     f"worst_dir={r['worst_direction_deg']:6.1f} deg  "
                     f"min={r['min_margin_m']:+.6f} m")
    lines.append("")

    # Direction stability check: did worst direction change with delta?
    worst_dirs = np.array([r["worst_direction_deg"] for r in per_delta_worst])
    unique_worst = np.unique(worst_dirs)
    lines.append(f"Distinct worst directions across delta_d values: "
                 f"{len(unique_worst)} -> {list(unique_worst)}")
    if len(unique_worst) == 1:
        lines.append("  => worst direction is CONSTANT across all delta_d values.")
    else:
        lines.append("  => worst direction CHANGES with delta_d magnitude.")
    lines.append("")

    (results_dir / "joint_summary.txt").write_text("\n".join(lines))

    # ---- Heatmap ----
    fig, ax = plt.subplots(figsize=(10, 5))
    extent = [directions[0], directions[-1], delta_values[-1], delta_values[0]]
    im = ax.imshow(min_grid, aspect="auto", cmap="viridis",
                   extent=extent, origin="upper")
    ax.set_xlabel("direction (deg)")
    ax.set_ylabel("delta_d (m)")
    ax.set_title("exp_004 — K-3.1: minimum stability margin (m)")
    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label("min margin (m)")
    ax.plot(worst_a, worst_d, marker="x", color="red", markersize=10,
            markeredgewidth=2, label=f"global min: {overall_min*1000:.1f} mm "
                                     f"@ ({worst_a:.0f}°, {worst_d:.2f} m)")
    ax.legend(loc="upper right", fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "stability_heatmap.png", dpi=120)
    plt.close(fig)

    # ---- Worst-case profile ----
    worst_min_curve = [r["min_margin_m"] for r in per_delta_worst]
    worst_dir_curve = [r["worst_direction_deg"] for r in per_delta_worst]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    ax1.plot(delta_values, worst_min_curve, marker="o", color="crimson")
    ax1.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    ax1.set_ylabel("worst min margin (m)")
    ax1.set_title("exp_004 — worst-case profile across delta_d")
    ax1.grid(True, alpha=0.3)

    ax2.plot(delta_values, worst_dir_curve, marker="s", color="navy")
    ax2.set_xlabel("delta_d (m)")
    ax2.set_ylabel("worst direction (deg)")
    ax2.set_ylim(-10, 370)
    ax2.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(results_dir / "worst_case_profile.png", dpi=120)
    plt.close(fig)

    # ---- Console ----
    print("exp_004 completed.")
    print(f"  total states: {total}")
    print(f"  overall min_margin = {overall_min:.6f} m "
          f"@ delta_d={worst_d:.2f} m, direction={worst_a:.1f} deg")
    print(f"  n_negative = {n_negative}, n_near_zero (<=5mm) = {n_near_zero}")
    print(f"  distinct worst directions: {len(unique_worst)} -> {list(unique_worst)}")
    print(f"  outputs in: {results_dir.resolve()}")


if __name__ == "__main__":
    main()
