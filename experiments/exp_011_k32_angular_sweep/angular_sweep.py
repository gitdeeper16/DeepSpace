"""
exp_011 — K-3.2 angular magnitude sweep
delta_theta: -180 .. +180 deg (step 2, 181 values)
Rotation: V0 around centroid of original triangle, radius = 0.25
Outputs:
  results/angular_sweep.csv
  results/geometric_sweep.csv
  results/angular_sweep_summary.txt
  results/stability_margin_vs_angle.png
  results/triangle_geometry_vs_angle.png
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


def interior_angles(contacts):
    n = contacts.shape[0]
    out = []
    for i in range(n):
        v = contacts[i]
        a = contacts[(i - 1) % n] - v
        b = contacts[(i + 1) % n] - v
        cosang = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
        cosang = np.clip(cosang, -1.0, 1.0)
        out.append(float(np.rad2deg(np.arccos(cosang))))
    return out


def side_lengths(contacts):
    n = contacts.shape[0]
    return [float(np.linalg.norm(contacts[(i + 1) % n] - contacts[i]))
            for i in range(n)]


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    delta_thetas = np.arange(-180, 180 + 2, 2, dtype=float)  # 181 values
    steps = 200
    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    contacts_nom = base_rover["contact_points"].copy()

    # --- Scan ---
    print(f"exp_011: scanning {len(delta_thetas)} angles...", flush=True)
    angular_rows = []
    geo_rows = []
    threshold_theta = None
    first_neg_index = None

    for k, dt in enumerate(delta_thetas):
        contacts_pert = rotate_contact_around_centroid(contacts_nom, 0, float(dt))
        rover_p = {**base_rover, "contact_points": contacts_pert}
        margins = sim.run_simulation(rover_p, steps=steps)
        s = sim.summarize(margins)
        ang = interior_angles(contacts_pert)
        sl = side_lengths(contacts_pert)

        angular_rows.append({
            "delta_theta_deg": float(dt),
            "min_margin_m": s["min"],
            "mean_margin_m": s["mean"],
            "max_margin_m": s["max"],
            "n_negative": s["n_negative"],
        })
        geo_rows.append({
            "delta_theta_deg": float(dt),
            "angle_V0_deg": ang[0], "angle_V1_deg": ang[1], "angle_V2_deg": ang[2],
            "side_S0_m": sl[0], "side_S1_m": sl[1], "side_S2_m": sl[2],
        })
        if first_neg_index is None and s["min"] <= 0.0:
            first_neg_index = k
            threshold_theta = float(dt)

        if (k + 1) % 20 == 0 or (k + 1) == len(delta_thetas):
            print(f"  progress: {k+1}/{len(delta_thetas)}", flush=True)

    # --- CSV: angular_sweep ---
    with open(results_dir / "angular_sweep.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "min_margin_m", "mean_margin_m",
                    "max_margin_m", "n_negative"])
        for r in angular_rows:
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        f"{r['min_margin_m']:.6f}", f"{r['mean_margin_m']:.6f}",
                        f"{r['max_margin_m']:.6f}", r["n_negative"]])

    # --- CSV: geometric_sweep ---
    with open(results_dir / "geometric_sweep.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg",
                    "angle_V0_deg", "angle_V1_deg", "angle_V2_deg",
                    "side_S0_m", "side_S1_m", "side_S2_m"])
        for r in geo_rows:
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        f"{r['angle_V0_deg']:.6f}", f"{r['angle_V1_deg']:.6f}",
                        f"{r['angle_V2_deg']:.6f}",
                        f"{r['side_S0_m']:.6f}", f"{r['side_S1_m']:.6f}",
                        f"{r['side_S2_m']:.6f}"])

    # --- Summary ---
    min_arr = np.array([r["min_margin_m"] for r in angular_rows])
    mean_arr = np.array([r["mean_margin_m"] for r in angular_rows])

    lines = []
    lines.append("exp_011 — K-3.2 angular magnitude sweep")
    lines.append(f"delta_theta range: {delta_thetas[0]:.0f} .. {delta_thetas[-1]:.0f} deg "
                 f"(step {delta_thetas[1]-delta_thetas[0]:.0f}, {len(delta_thetas)} values)")
    lines.append(f"Rotation: V0 around centroid, radius = 0.25 m")
    lines.append(f"Steps per simulation: {steps}")
    lines.append("")
    lines.append(f"Overall min stability margin: {np.min(min_arr):.6f} m @ "
                 f"delta_theta = {angular_rows[int(np.argmin(min_arr))]['delta_theta_deg']:.0f} deg")
    lines.append(f"Overall max stability margin: {np.max(min_arr):.6f} m @ "
                 f"delta_theta = {angular_rows[int(np.argmax(min_arr))]['delta_theta_deg']:.0f} deg")
    lines.append("")
    if threshold_theta is not None:
        lines.append(f"First instability threshold (min_margin <= 0):")
        lines.append(f"  delta_theta = {threshold_theta:+.0f} deg")
        lines.append(f"  min_margin at threshold = {angular_rows[first_neg_index]['min_margin_m']:.6f} m")
    else:
        lines.append("No instability threshold observed within [-180, +180] deg.")
        lines.append(f"  minimum margin over full sweep = {np.min(min_arr):.6f} m")
    lines.append("")
    n_neg = int(np.sum(min_arr <= 0.0))
    lines.append(f"States with margin <= 0: {n_neg}/{len(delta_thetas)}")
    lines.append("")
    # Symmetry check
    sym = min_arr - min_arr[::-1]
    lines.append("Symmetry check |min(dt) - min(-dt)|:")
    lines.append(f"  max  = {np.max(np.abs(sym)):.6f} m")
    lines.append(f"  mean = {np.mean(np.abs(sym)):.6f} m")
    lines.append("")
    (results_dir / "angular_sweep_summary.txt").write_text("\n".join(lines))

    # --- Plot 1: stability margin vs angle ---
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(delta_thetas, min_arr, marker=".", color="navy", linewidth=1.2,
            label="min stability margin (governing)")
    ax.plot(delta_thetas, mean_arr, marker=".", color="darkgreen",
            linestyle="--", linewidth=1.0, alpha=0.7, label="mean stability margin")
    ax.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    if threshold_theta is not None:
        ax.axvline(threshold_theta, color="red", linewidth=1.0,
                   label=f"first threshold = {threshold_theta:+.0f} deg")
    ax.set_xlabel("delta_theta (deg)")
    ax.set_ylabel("stability margin (m)")
    ax.set_title("exp_011 — K-3.2 stability margin vs angular perturbation")
    ax.set_xticks(np.arange(-180, 181, 30))
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "stability_margin_vs_angle.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: triangle geometry vs angle ---
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 8), sharex=True)
    ang_v0 = [r["angle_V0_deg"] for r in geo_rows]
    ang_v1 = [r["angle_V1_deg"] for r in geo_rows]
    ang_v2 = [r["angle_V2_deg"] for r in geo_rows]
    ax1.plot(delta_thetas, ang_v0, label="angle V0", color="navy")
    ax1.plot(delta_thetas, ang_v1, label="angle V1", color="crimson")
    ax1.plot(delta_thetas, ang_v2, label="angle V2", color="darkgreen")
    ax1.set_ylabel("interior angle (deg)")
    ax1.set_title("exp_011 — triangle interior angles vs delta_theta")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8)

    s0 = [r["side_S0_m"] for r in geo_rows]
    s1 = [r["side_S1_m"] for r in geo_rows]
    s2 = [r["side_S2_m"] for r in geo_rows]
    ax2.plot(delta_thetas, s0, label="side S0 (V0-V1)", color="navy")
    ax2.plot(delta_thetas, s1, label="side S1 (V1-V2)", color="crimson")
    ax2.plot(delta_thetas, s2, label="side S2 (V2-V0)", color="darkgreen")
    ax2.set_xlabel("delta_theta (deg)")
    ax2.set_ylabel("side length (m)")
    ax2.set_title("exp_011 — triangle side lengths vs delta_theta")
    ax2.set_xticks(np.arange(-180, 181, 30))
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=8)

    fig.tight_layout()
    fig.savefig(results_dir / "triangle_geometry_vs_angle.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_011 completed.", flush=True)
    print(f"  delta_theta values: {len(delta_thetas)} "
          f"({delta_thetas[0]:.0f}..{delta_thetas[-1]:.0f} deg)", flush=True)
    print(f"  overall min_margin: {np.min(min_arr):.6f} m @ "
          f"{angular_rows[int(np.argmin(min_arr))]['delta_theta_deg']:+.0f} deg",
          flush=True)
    if threshold_theta is not None:
        print(f"  first instability threshold: delta_theta = {threshold_theta:+.0f} deg",
              flush=True)
    else:
        print(f"  no threshold in [-180, +180] deg; min_margin = {np.min(min_arr):.6f} m",
              flush=True)
    print(f"  n_negative = {n_neg}/{len(delta_thetas)}", flush=True)
    print(f"  symmetry |max| = {np.max(np.abs(sym)):.6f} m", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
