"""
exp_002 — K-3.1 parametric sweep on delta_d (direction fixed at 45 deg)
Outputs: results/parametric_sweep.csv
         results/threshold_summary.txt
         results/stability_margin_vs_delta.png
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
    direction_deg = 45.0
    delta_values = np.round(np.arange(0.00, 0.20 + 1e-9, 0.01), 4)
    steps = 200

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)

    rows = []
    threshold_delta = None
    threshold_index = None

    for i, d in enumerate(delta_values):
        rover_p = sim.apply_k31_perturbation(
            base_rover, delta_d=float(d), direction_deg=direction_deg)
        margins = sim.run_simulation(rover_p, steps=steps)
        s = sim.summarize(margins)
        rows.append({
            "index": i,
            "delta_d_m": float(d),
            "direction_deg": direction_deg,
            "min_margin_m": s["min"],
            "mean_margin_m": s["mean"],
            "max_margin_m": s["max"],
            "n_negative": s["n_negative"],
        })
        if threshold_delta is None and s["min"] < 0.0:
            threshold_delta = float(d)
            threshold_index = i

    # --- CSV ---
    header = ["index", "delta_d_m", "direction_deg",
              "min_margin_m", "mean_margin_m", "max_margin_m", "n_negative"]
    with open(results_dir / "parametric_sweep.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow([r["index"], f"{r['delta_d_m']:.4f}", f"{r['direction_deg']:.1f}",
                        f"{r['min_margin_m']:.6f}", f"{r['mean_margin_m']:.6f}",
                        f"{r['max_margin_m']:.6f}", r["n_negative"]])

    # --- Summary ---
    lines = []
    lines.append("exp_002 — K-3.1 parametric sweep on delta_d")
    lines.append("Direction fixed at 45 deg; steps = 200 per delta_d value")
    lines.append(f"delta_d range: {delta_values[0]:.2f} .. {delta_values[-1]:.2f} m "
                 f"(step {delta_values[1] - delta_values[0]:.2f} m, {len(delta_values)} values)")
    lines.append("")
    lines.append("Governing indicator: minimum stability margin")
    lines.append("Descriptive indicator: mean stability margin")
    lines.append("")
    if threshold_delta is not None:
        lines.append(f"Instability threshold observed:")
        lines.append(f"  first delta_d with min_margin < 0 = {threshold_delta:.4f} m")
        lines.append(f"  index = {threshold_index}")
        r = rows[threshold_index]
        lines.append(f"  min_margin at threshold = {r['min_margin_m']:.6f} m")
        lines.append(f"  mean_margin at threshold = {r['mean_margin_m']:.6f} m")
        prev = rows[threshold_index - 1] if threshold_index > 0 else None
        if prev is not None:
            lines.append(f"  previous delta_d = {prev['delta_d_m']:.4f} m "
                         f"(min_margin = {prev['min_margin_m']:.6f} m)")
    else:
        lines.append("No instability threshold observed within tested range.")
        lines.append(f"  max delta_d tested = {delta_values[-1]:.4f} m")
        lines.append(f"  min_margin at max delta_d = {rows[-1]['min_margin_m']:.6f} m")
    lines.append("")
    lines.append("Trend (min_margin as function of delta_d):")
    for r in rows:
        lines.append(f"  delta_d={r['delta_d_m']:.2f} m  "
                     f"min={r['min_margin_m']:+.6f}  mean={r['mean_margin_m']:+.6f}  "
                     f"n_neg={r['n_negative']}")
    (results_dir / "threshold_summary.txt").write_text("\n".join(lines))

    # --- Plot ---
    d_arr = np.array([r["delta_d_m"] for r in rows])
    min_arr = np.array([r["min_margin_m"] for r in rows])
    mean_arr = np.array([r["mean_margin_m"] for r in rows])

    plt.figure(figsize=(8, 4.5))
    plt.plot(d_arr, min_arr, marker="o", label="minimum margin (governing)")
    plt.plot(d_arr, mean_arr, marker="s", linestyle="--", label="mean margin (descriptive)")
    plt.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    if threshold_delta is not None:
        plt.axvline(threshold_delta, color="red", linewidth=1.0, linestyle="-",
                    label=f"threshold = {threshold_delta:.2f} m")
    plt.xlabel("delta_d (m)")
    plt.ylabel("stability margin (m)")
    plt.title("exp_002 — K-3.1: stability margin vs delta_d (direction = 45 deg)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(results_dir / "stability_margin_vs_delta.png", dpi=120)
    plt.close()

    # --- Console ---
    print("exp_002 completed.")
    print(f"  delta_d values tested: {len(delta_values)} "
          f"({delta_values[0]:.2f} .. {delta_values[-1]:.2f} m)")
    if threshold_delta is not None:
        print(f"  instability threshold: delta_d = {threshold_delta:.4f} m "
              f"(min_margin = {rows[threshold_index]['min_margin_m']:.6f} m)")
    else:
        print("  no instability threshold observed within tested range.")
        print(f"  min_margin at max delta_d = {rows[-1]['min_margin_m']:.6f} m")
    print(f"  outputs in: {results_dir.resolve()}")


if __name__ == "__main__":
    main()
