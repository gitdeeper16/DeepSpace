"""
exp_013 — K-3.2 stability response curve
delta_theta: 0 .. 40 deg, step 0.5 (81 values)
Rotation: V0 around original centroid, radius = 0.25
Reference: 0 deg (nominal)
Outputs:
  results/response_curve.csv
  results/response_summary.txt
  results/stability_margin_vs_angle.png
  results/margin_slope_vs_angle.png
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim


def rotate_contact_around_centroid(contacts, contact_index=0, delta_theta_deg=0.0):
    contacts = contacts.copy()
    centroid = contacts.mean(axis=0)
    p = contacts[contact_index]
    r = np.linalg.norm(p - centroid)
    theta0 = np.arctan2(p[1] - centroid[1], p[0] - centroid[0])
    theta_new = theta0 + np.deg2rad(delta_theta_deg)
    contacts[contact_index] = centroid + r * np.array(
        [np.cos(theta_new), np.sin(theta_new)])
    return contacts


def margin_at(base_rover, dt, steps=200):
    contacts = rotate_contact_around_centroid(
        base_rover["contact_points"], 0, float(dt))
    rover_p = {**base_rover, "contact_points": contacts}
    margins = sim.run_simulation(rover_p, steps=steps)
    return sim.summarize(margins)


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    steps = 200

    delta_thetas = np.arange(0.0, 40.0 + 1e-9, 0.5)
    n = len(delta_thetas)
    print(f"exp_013: scanning {n} angles (0..40 deg, step 0.5)...", flush=True)

    mins = np.empty(n, dtype=float)
    means = np.empty(n, dtype=float)
    for k, dt in enumerate(delta_thetas):
        s = margin_at(base_rover, dt, steps=steps)
        mins[k] = s["min"]
        means[k] = s["mean"]
        if (k + 1) % 10 == 0 or (k + 1) == n:
            print(f"  progress: {k+1}/{n}", flush=True)

    baseline_min = float(mins[0])
    baseline_mean = float(means[0])
    delta_min = mins - baseline_min
    delta_mean = means - baseline_mean

    # --- local slope (central difference interior, forward/backward at edges) ---
    slope = np.empty(n, dtype=float)
    for k in range(n):
        if k == 0:
            slope[k] = (mins[1] - mins[0]) / (delta_thetas[1] - delta_thetas[0])
        elif k == n - 1:
            slope[k] = (mins[k] - mins[k-1]) / (delta_thetas[k] - delta_thetas[k-1])
        else:
            slope[k] = (mins[k+1] - mins[k-1]) / (delta_thetas[k+1] - delta_thetas[k-1])

    # --- CSV ---
    with open(results_dir / "response_curve.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "min_margin_m", "mean_margin_m",
                    "delta_min_from_baseline_m", "delta_mean_from_baseline_m",
                    "local_slope_m_per_deg"])
        for k in range(n):
            w.writerow([f"{delta_thetas[k]:.1f}",
                        f"{mins[k]:.6f}", f"{means[k]:.6f}",
                        f"{delta_min[k]:+.6f}", f"{delta_mean[k]:+.6f}",
                        f"{slope[k]:+.6f}"])

    # --- Summary ---
    # Key checkpoints required by the user
    checkpoints = [30.0, 35.0, 36.0]
    cp_vals = []
    for cp in checkpoints:
        idx = np.argmin(np.abs(delta_thetas - cp))
        cp_vals.append((delta_thetas[idx], mins[idx], means[idx]))

    # Find all zero crossings (sign changes) of min_margin
    crossings = []
    for k in range(n - 1):
        if mins[k] > 0.0 and mins[k+1] <= 0.0:
            frac = mins[k] / (mins[k] - mins[k+1])
            theta_cross = delta_thetas[k] + frac * (delta_thetas[k+1] - delta_thetas[k])
            crossings.append(("positive_to_zero", theta_cross))
        elif mins[k] <= 0.0 and mins[k+1] > 0.0:
            frac = mins[k] / (mins[k] - mins[k+1])
            theta_cross = delta_thetas[k] + frac * (delta_thetas[k+1] - delta_thetas[k])
            crossings.append(("zero_to_positive", theta_cross))

    # Slope change analysis: is the response monotone, accelerating, decelerating?
    slope_at_5 = np.interp(5.0, delta_thetas, slope)
    slope_at_20 = np.interp(20.0, delta_thetas, slope)
    slope_at_35 = np.interp(35.0, delta_thetas, slope)
    slope_at_40 = np.interp(40.0, delta_thetas, slope)

    # Rough acceleration regions: where |slope change| > 30% of mean |slope|
    abs_slope = np.abs(slope)
    mean_abs = float(np.mean(abs_slope[1:-1]))
    large_change = (abs_slope > 1.5 * mean_abs)
    n_large = int(np.sum(large_change[1:-1]))

    lines = []
    lines.append("exp_013 — K-3.2 stability response curve")
    lines.append(f"delta_theta range: 0..40 deg, step 0.5 ({n} values)")
    lines.append(f"Baseline (0 deg): min={baseline_min:.6f} m, mean={baseline_mean:.6f} m")
    lines.append(f"Steps per simulation: {steps}")
    lines.append("")
    lines.append("Checkpoints:")
    for cp, m_min, m_mean in cp_vals:
        lines.append(f"  theta={cp:.1f} deg: min={m_min:.6f} m, mean={m_mean:.6f} m")
    lines.append("")
    lines.append("Local slope at selected angles (m per deg):")
    lines.append(f"  slope(5)  = {slope_at_5:+.6f}")
    lines.append(f"  slope(20) = {slope_at_20:+.6f}")
    lines.append(f"  slope(35) = {slope_at_35:+.6f}")
    lines.append(f"  slope(40) = {slope_at_40:+.6f}")
    lines.append("")
    lines.append("Zero crossings (min_margin sign change):")
    if crossings:
        for kind, th in crossings:
            lines.append(f"  {kind} near theta = {th:.3f} deg")
    else:
        lines.append("  none in [0, 40] deg.")
    lines.append("")
    lines.append(f"Regions of large |slope| change (>1.5x mean): {n_large} steps")
    lines.append("")
    lines.append("Interpretation guidance (no over-claiming):")
    lines.append("  - This curve shows the SHAPE of the response; it does not by itself")
    lines.append("    prove or disprove a sharp physical transition.")
    lines.append("  - The 0.1-deg threshold bracket from exp_012 is a resolution of")
    lines.append("    localization, not evidence of a discontinuity.")
    lines.append("  - Compare the shape to the triangle geometry evolution (exp_010/011).")
    lines.append("")
    (results_dir / "response_summary.txt").write_text("\n".join(lines))

    # --- Plot 1: stability margin vs angle ---
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(delta_thetas, mins, marker=".", color="navy", linewidth=1.2,
            label="min stability margin")
    ax.plot(delta_thetas, means, marker=".", color="darkgreen",
            linestyle="--", linewidth=1.0, alpha=0.6, label="mean stability margin")
    ax.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    for cp, m_min, _ in cp_vals:
        ax.axvline(cp, color="grey", linestyle=":", linewidth=0.6)
        ax.annotate(f"{cp:.0f}°\n{m_min:+.4f}", (cp, m_min),
                    textcoords="offset points", xytext=(6, 6), fontsize=7)
    if crossings:
        for kind, th in crossings:
            ax.axvline(th, color="red", linewidth=0.8,
                       label=f"zero crossing ~{th:.2f}°")
    ax.set_xlabel("delta_theta (deg)")
    ax.set_ylabel("stability margin (m)")
    ax.set_title("exp_013 — K-3.2 stability response curve")
    ax.set_xticks(np.arange(0, 41, 5))
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "stability_margin_vs_angle.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: slope vs angle ---
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(delta_thetas, slope, marker=".", color="crimson", linewidth=1.2,
            label="local slope d(min_margin)/d(theta)")
    ax.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    ax.set_xlabel("delta_theta (deg)")
    ax.set_ylabel("slope (m per deg)")
    ax.set_title("exp_013 — K-3.2 local slope of minimum stability margin")
    ax.set_xticks(np.arange(0, 41, 5))
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "margin_slope_vs_angle.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_013 completed.", flush=True)
    print(f"  baseline (0 deg): min={baseline_min:.6f} m", flush=True)
    for cp, m_min, _ in cp_vals:
        print(f"  theta={cp:.0f} deg: min={m_min:+.6f} m", flush=True)
    if crossings:
        for kind, th in crossings:
            print(f"  zero crossing ({kind}) near theta = {th:.3f} deg", flush=True)
    else:
        print("  no zero crossing in [0, 40] deg.", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
