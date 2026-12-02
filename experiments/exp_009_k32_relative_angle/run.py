"""
exp_009 — K-3.2 Relative Angle Change (isolated test, no K-3.1)
Baseline: nominal rover
Perturbation: one contact point rotated on circular arc around
              the centroid of the support triangle, radius = base_radius
Outputs: results/nominal.csv
         results/perturbed.csv
         results/summary.txt
         results/comparison.png
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim


def rotate_contact_around_centroid(rover, contact_index=0, delta_theta_deg=10.0):
    """
    Rotate one contact point around the centroid of the current triangle,
    preserving its distance to the centroid (= base_radius for equilateral).
    Returns a new rover dict with contact_points updated.
    """
    rover_p = {k: (v.copy() if hasattr(v, "copy") else v) for k, v in rover.items()}
    contacts = rover_p["contact_points"].copy()
    centroid = contacts.mean(axis=0)
    p = contacts[contact_index]
    r = np.linalg.norm(p - centroid)
    if r < 1e-12:
        raise ValueError("Contact point coincides with centroid.")
    theta0 = np.arctan2(p[1] - centroid[1], p[0] - centroid[0])
    theta_new = theta0 + np.deg2rad(delta_theta_deg)
    contacts[contact_index] = centroid + r * np.array(
        [np.cos(theta_new), np.sin(theta_new)])
    rover_p["contact_points"] = contacts
    rover_p["perturbation"] = {
        "type": "K-3.2 relative angle change",
        "contact_index": contact_index,
        "delta_theta_deg": delta_theta_deg,
        "rotation_radius_m": float(r),
    }
    return rover_p


def interior_angle_at(contacts, index=0):
    """Interior angle at vertex `index` of the polygon."""
    n = contacts.shape[0]
    v = contacts[index]
    a = contacts[(index - 1) % n] - v
    b = contacts[(index + 1) % n] - v
    cosang = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
    cosang = np.clip(cosang, -1.0, 1.0)
    return float(np.rad2deg(np.arccos(cosang)))


def side_lengths(contacts):
    n = contacts.shape[0]
    return [float(np.linalg.norm(contacts[(i + 1) % n] - contacts[i]))
            for i in range(n)]


def write_csv(path, rows, header):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    # --- Nominal baseline ---
    rover_nom = sim.build_rover(com_height=0.30, base_radius=0.25)

    # --- K-3.2 perturbed (isolated: no K-3.1) ---
    delta_theta = 20.0  # degrees, initial test value (adjustable)
    rover_pert = rotate_contact_around_centroid(
        rover_nom, contact_index=0, delta_theta_deg=delta_theta)

    steps = 200
    margins_nom = sim.run_simulation(rover_nom, steps=steps)
    margins_pert = sim.run_simulation(rover_pert, steps=steps)

    # --- CSV outputs ---
    header = ["step", "stability_margin_m"]
    write_csv(results_dir / "nominal.csv",
              [(k, f"{margins_nom[k]:.6f}") for k in range(steps)], header)
    write_csv(results_dir / "perturbed.csv",
              [(k, f"{margins_pert[k]:.6f}") for k in range(steps)], header)

    # --- Geometry comparison (recorded, not a variable) ---
    ang_nom = interior_angle_at(rover_nom["contact_points"], index=0)
    ang_pert = interior_angle_at(rover_pert["contact_points"], index=0)
    sides_nom = side_lengths(rover_nom["contact_points"])
    sides_pert = side_lengths(rover_pert["contact_points"])

    # --- Summary ---
    s_nom = sim.summarize(margins_nom)
    s_pert = sim.summarize(margins_pert)
    delta_min = s_pert["min"] - s_nom["min"]
    delta_mean = s_pert["mean"] - s_nom["mean"]

    lines = []
    lines.append("exp_009 — K-3.2 Relative Angle Change (isolated)")
    lines.append("Metric: minimum static stability margin (signed distance to support boundary, m)")
    lines.append("Model: 3-contact rover, equilateral support triangle, base_radius = 0.25 m")
    lines.append("Perturbation: one contact rotated on circular arc around centroid,")
    lines.append(f"              rotation radius = {rover_pert['perturbation']['rotation_radius_m']:.6f} m,")
    lines.append(f"              delta_theta = {delta_theta:.2f} deg (contact index 0)")
    lines.append("")
    lines.append("Geometry record (informational, not a tested variable):")
    lines.append(f"  interior angle at contact 0:")
    lines.append(f"    nominal  = {ang_nom:.4f} deg")
    lines.append(f"    perturbed= {ang_pert:.4f} deg  (change = {ang_pert - ang_nom:+.4f} deg)")
    lines.append(f"  side lengths:")
    for i, (a, b) in enumerate(zip(sides_nom, sides_pert)):
        lines.append(f"    side {i} : nominal={a:.6f} m, perturbed={b:.6f} m "
                     f"(delta = {b - a:+.6f} m)")
    lines.append("")
    for label, s in [("Nominal baseline", s_nom), ("K-3.2 perturbed", s_pert)]:
        lines.append(f"{label}:")
        lines.append(f"  min  = {s['min']:.6f} m")
        lines.append(f"  max  = {s['max']:.6f} m")
        lines.append(f"  mean = {s['mean']:.6f} m")
        lines.append(f"  std  = {s['std']:.6f} m")
        lines.append(f"  steps with negative margin = {s['n_negative']}")
        lines.append("")
    lines.append("Comparison:")
    lines.append(f"  delta(min)  = {delta_min:+.6f} m")
    lines.append(f"  delta(mean) = {delta_mean:+.6f} m")
    lines.append(f"  interpretation: "
                 f"{'margin decreased' if delta_min < 0 else 'margin unchanged or increased'}")
    (results_dir / "summary.txt").write_text("\n".join(lines))

    # --- Plot ---
    t = np.arange(steps)
    plt.figure(figsize=(8, 4))
    plt.plot(t, margins_nom, label="Nominal baseline")
    plt.plot(t, margins_pert, label=f"K-3.2 (delta_theta={delta_theta:.0f} deg)")
    plt.axhline(0.0, color="black", linewidth=0.8, linestyle="--")
    plt.xlabel("step")
    plt.ylabel("stability margin (m)")
    plt.title("exp_009 — K-3.2 relative angle change (isolated)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(results_dir / "comparison.png", dpi=120)
    plt.close()

    # --- Console ---
    print("exp_009 completed.")
    print(f"  delta_theta = {delta_theta:.2f} deg (contact 0 rotated around centroid)")
    print(f"  interior angle at contact 0: nominal={ang_nom:.4f} deg -> "
          f"perturbed={ang_pert:.4f} deg")
    print(f"  nominal   min={s_nom['min']:.6f} m  mean={s_nom['mean']:.6f} m")
    print(f"  perturbed min={s_pert['min']:.6f} m  mean={s_pert['mean']:.6f} m")
    print(f"  delta(min)={delta_min:+.6f} m  delta(mean)={delta_mean:+.6f} m")
    print(f"  outputs in: {results_dir.resolve()}")


if __name__ == "__main__":
    main()
