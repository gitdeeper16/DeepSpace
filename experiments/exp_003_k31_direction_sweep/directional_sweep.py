"""
exp_003 — K-3.1 directional sensitivity
delta_d fixed at 0.10 m; direction swept 0..360 deg (step 15 deg)
Outputs: results/directional_sweep.csv
         results/directional_summary.txt
         results/stability_margin_vs_direction.png
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    # Fixed configuration
    delta_d = 0.10
    directions = np.arange(0, 360 + 15, 15, dtype=float)  # 0,15,...,360
    steps = 200

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)

    rows = []
    for i, ang in enumerate(directions):
        rover_p = sim.apply_k31_perturbation(
            base_rover, delta_d=delta_d, direction_deg=float(ang))
        margins = sim.run_simulation(rover_p, steps=steps)
        s = sim.summarize(margins)
        rows.append({
            "index": i,
            "direction_deg": float(ang),
            "delta_d_m": delta_d,
            "min_margin_m": s["min"],
            "mean_margin_m": s["mean"],
            "max_margin_m": s["max"],
            "n_negative": s["n_negative"],
        })

    # --- CSV ---
    header = ["index", "direction_deg", "delta_d_m",
              "min_margin_m", "mean_margin_m", "max_margin_m", "n_negative"]
    with open(results_dir / "directional_sweep.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow([r["index"], f"{r['direction_deg']:.1f}", f"{r['delta_d_m']:.4f}",
                        f"{r['min_margin_m']:.6f}", f"{r['mean_margin_m']:.6f}",
                        f"{r['max_margin_m']:.6f}", r["n_negative"]])

    # --- Summary ---
    min_arr = np.array([r["min_margin_m"] for r in rows])
    mean_arr = np.array([r["mean_margin_m"] for r in rows])
    dir_arr = np.array([r["direction_deg"] for r in rows])

    # Exclude 360 from min/max determination (duplicate of 0).
    idx_0_359 = np.where(dir_arr < 360)[0]
    worst_i = idx_0_359[np.argmin(min_arr[idx_0_359])]
    best_i = idx_0_359[np.argmax(min_arr[idx_0_359])]

    # Check periodicity: value at 0 vs 360
    periodicity_diff = float(abs(min_arr[0] - min_arr[-1]))

    lines = []
    lines.append("exp_003 — K-3.1 directional sensitivity")
    lines.append(f"delta_d fixed at {delta_d:.2f} m; steps = {steps} per direction")
    lines.append(f"direction range: 0 .. 360 deg (step 15 deg, {len(directions)} values)")
    lines.append("")
    lines.append("Governing indicator: minimum stability margin")
    lines.append("Descriptive indicator: mean stability margin")
    lines.append("")
    lines.append("Worst direction (smallest minimum margin):")
    lines.append(f"  direction = {dir_arr[worst_i]:.1f} deg")
    lines.append(f"  min_margin = {min_arr[worst_i]:.6f} m")
    lines.append(f"  mean_margin = {mean_arr[worst_i]:.6f} m")
    lines.append("")
    lines.append("Best direction (largest minimum margin):")
    lines.append(f"  direction = {dir_arr[best_i]:.1f} deg")
    lines.append(f"  min_margin = {min_arr[best_i]:.6f} m")
    lines.append(f"  mean_margin = {mean_arr[best_i]:.6f} m")
    lines.append("")
    lines.append(f"Spread (max - min of minimum margin): "
                 f"{min_arr[best_i] - min_arr[worst_i]:.6f} m")
    lines.append(f"Periodicity check |min(0) - min(360)|: {periodicity_diff:.6e} m")
    lines.append("")
    lines.append("Any direction with negative margin: "
                 f"{'YES' if np.any(min_arr < 0.0) else 'NO'}")
    lines.append("")
    lines.append("Full table:")
    for r in rows:
        lines.append(f"  dir={r['direction_deg']:6.1f} deg  "
                     f"min={r['min_margin_m']:+.6f}  mean={r['mean_margin_m']:+.6f}  "
                     f"n_neg={r['n_negative']}")
    (results_dir / "directional_summary.txt").write_text("\n".join(lines))

    # --- Plot (polar) ---
    theta = np.deg2rad(dir_arr)
    plt.figure(figsize=(7, 7))
    ax = plt.subplot(111, projection="polar")
    ax.plot(theta, min_arr, marker="o", label="minimum margin (governing)")
    ax.plot(theta, mean_arr, marker="s", linestyle="--", label="mean margin (descriptive)")
    ax.set_title(f"exp_003 — K-3.1: margin vs direction (delta_d = {delta_d:.2f} m)",
                 pad=20)
    ax.set_theta_zero_location("E")
    ax.set_theta_direction(1)
    ax.legend(loc="upper right", bbox_to_anchor=(1.15, 1.1))
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(results_dir / "stability_margin_vs_direction.png", dpi=120)
    plt.close()

    # --- Console ---
    print("exp_003 completed.")
    print(f"  delta_d = {delta_d:.2f} m, directions tested = {len(directions)}")
    print(f"  worst direction: {dir_arr[worst_i]:.1f} deg "
          f"(min_margin = {min_arr[worst_i]:.6f} m)")
    print(f"  best direction : {dir_arr[best_i]:.1f} deg "
          f"(min_margin = {min_arr[best_i]:.6f} m)")
    print(f"  spread         : {min_arr[best_i] - min_arr[worst_i]:.6f} m")
    print(f"  any negative   : {'YES' if np.any(min_arr < 0.0) else 'NO'}")
    print(f"  outputs in: {results_dir.resolve()}")


if __name__ == "__main__":
    main()
