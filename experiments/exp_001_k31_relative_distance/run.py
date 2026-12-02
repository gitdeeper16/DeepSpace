"""
exp_001 — K-3.1 Relative Distance Perturbation
Runner: produces results/nominal.csv, results/perturbed.csv,
        results/summary.txt, results/comparison.png
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim


def write_csv(path, rows, header):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    # Baseline rover
    rover_nom = sim.build_rover(com_height=0.30, base_radius=0.25)

    # K-3.1 perturbed rover: shift reference contact by 0.08 m at 45 deg
    rover_pert = sim.apply_k31_perturbation(
        rover_nom, delta_d=0.08, direction_deg=45.0)

    steps = 200
    margins_nom = sim.run_simulation(rover_nom, steps=steps)
    margins_pert = sim.run_simulation(rover_pert, steps=steps)

    # --- CSV outputs ---
    header = ["step", "stability_margin_m"]
    write_csv(results_dir / "nominal.csv",
              [(k, f"{margins_nom[k]:.6f}") for k in range(steps)],
              header)
    write_csv(results_dir / "perturbed.csv",
              [(k, f"{margins_pert[k]:.6f}") for k in range(steps)],
              header)

    # --- Summary ---
    s_nom = sim.summarize(margins_nom)
    s_pert = sim.summarize(margins_pert)
    delta_min = s_pert["min"] - s_nom["min"]
    delta_mean = s_pert["mean"] - s_nom["mean"]

    summary_lines = []
    summary_lines.append("exp_001 — K-3.1 Relative Distance Perturbation")
    summary_lines.append("Metric: Static Stability Margin (signed distance to support boundary, m)")
    summary_lines.append("Model: 3-contact rover, equilateral support triangle, base_radius=0.25 m")
    summary_lines.append("Perturbation: K-3.1, reference contact shifted 0.08 m at 45 deg")
    summary_lines.append("")
    for label, s in [("Nominal baseline", s_nom), ("K-3.1 perturbed", s_pert)]:
        summary_lines.append(f"{label}:")
        summary_lines.append(f"  min  = {s['min']:.6f} m")
        summary_lines.append(f"  max  = {s['max']:.6f} m")
        summary_lines.append(f"  mean = {s['mean']:.6f} m")
        summary_lines.append(f"  std  = {s['std']:.6f} m")
        summary_lines.append(f"  steps with negative margin = {s['n_negative']}")
        summary_lines.append("")
    summary_lines.append("Comparison:")
    summary_lines.append(f"  delta(min)  = {delta_min:.6f} m")
    summary_lines.append(f"  delta(mean) = {delta_mean:.6f} m")
    summary_lines.append(f"  interpretation: "
                         f"{'margin decreased' if delta_min < 0 else 'margin increased/stable'}")
    summary_lines.append("")
    summary_lines.append("Files: nominal.csv, perturbed.csv, summary.txt, comparison.png")
    (results_dir / "summary.txt").write_text("\n".join(summary_lines))

    # --- Plot ---
    t = np.arange(steps)
    plt.figure(figsize=(8, 4))
    plt.plot(t, margins_nom, label="Nominal baseline")
    plt.plot(t, margins_pert, label="K-3.1 perturbed")
    plt.axhline(0.0, color="black", linewidth=0.8, linestyle="--")
    plt.xlabel("step")
    plt.ylabel("stability margin (m)")
    plt.title("exp_001 — K-3.1 relative-distance perturbation")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(results_dir / "comparison.png", dpi=120)
    plt.close()

    print("exp_001 completed.")
    print(f"  nominal   min={s_nom['min']:.6f} m  mean={s_nom['mean']:.6f} m")
    print(f"  perturbed min={s_pert['min']:.6f} m  mean={s_pert['mean']:.6f} m")
    print(f"  delta(min)={delta_min:.6f} m  delta(mean)={delta_mean:.6f} m")
    print(f"  outputs in: {results_dir.resolve()}")


if __name__ == "__main__":
    main()
