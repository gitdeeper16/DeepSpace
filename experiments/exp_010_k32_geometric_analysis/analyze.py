"""
exp_010 — K-3.2 geometric response analysis
No simulation. Pure geometry of nominal vs perturbed triangles.
Nominal: equilateral, base_radius=0.25
Perturbed: one contact rotated 20 deg around centroid (K-3.2, exp_009)
Outputs:
  results/angle_comparison.csv
  results/side_length_comparison.csv
  results/geometric_response_summary.txt
  results/geometric_response.png
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim


def rotate_contact_around_centroid(contacts, contact_index=0, delta_theta_deg=20.0):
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
    out = []
    for i in range(n):
        out.append(float(np.linalg.norm(contacts[(i + 1) % n] - contacts[i])))
    return out


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    rover_nom = sim.build_rover(com_height=0.30, base_radius=0.25)
    contacts_nom = rover_nom["contact_points"].copy()
    contacts_pert = rotate_contact_around_centroid(
        contacts_nom, contact_index=0, delta_theta_deg=20.0)

    angles_nom = interior_angles(contacts_nom)
    angles_pert = interior_angles(contacts_pert)
    sides_nom = side_lengths(contacts_nom)
    sides_pert = side_lengths(contacts_pert)

    # --- angle_comparison.csv ---
    with open(results_dir / "angle_comparison.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["vertex", "nominal_deg", "perturbed_deg", "change_deg"])
        for i in range(3):
            w.writerow([i, f"{angles_nom[i]:.6f}",
                        f"{angles_pert[i]:.6f}",
                        f"{angles_pert[i]-angles_nom[i]:+.6f}"])

    # --- side_length_comparison.csv ---
    with open(results_dir / "side_length_comparison.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["side", "nominal_m", "perturbed_m", "change_m", "relative_change_pct"])
        for i in range(3):
            rel = 100.0 * (sides_pert[i] - sides_nom[i]) / sides_nom[i] if sides_nom[i] > 0 else 0.0
            w.writerow([i, f"{sides_nom[i]:.6f}", f"{sides_pert[i]:.6f}",
                        f"{sides_pert[i]-sides_nom[i]:+.6f}", f"{rel:+.6f}"])

    # --- summary ---
    sum_angles_nom = sum(angles_nom)
    sum_angles_pert = sum(angles_pert)
    lines = []
    lines.append("exp_010 — K-3.2 geometric response analysis (no simulation)")
    lines.append("Nominal: equilateral, base_radius=0.25 m, side=0.433013 m (approx)")
    lines.append("Perturbed: contact 0 rotated 20 deg around centroid (K-3.2)")
    lines.append("")
    lines.append("Interior angles (deg):")
    lines.append(f"  vertex  nominal   perturbed   change")
    for i in range(3):
        lines.append(f"  {i:>4}   {angles_nom[i]:.4f}    {angles_pert[i]:.4f}    {angles_pert[i]-angles_nom[i]:+.4f}")
    lines.append(f"  sum    {sum_angles_nom:.4f}    {sum_angles_pert:.4f}    {sum_angles_pert-sum_angles_nom:+.4f}")
    lines.append("  (sum of interior angles should be 180 deg for any triangle)")
    lines.append("")
    lines.append("Side lengths (m):")
    lines.append(f"  side  nominal   perturbed   change       rel_change")
    for i in range(3):
        rel = 100.0 * (sides_pert[i] - sides_nom[i]) / sides_nom[i]
        lines.append(f"  {i:>3}   {sides_nom[i]:.6f}  {sides_pert[i]:.6f}  {sides_pert[i]-sides_nom[i]:+.6f}  {rel:+.4f}%")
    lines.append("")
    lines.append("Interpretation of the angle-stability relation:")
    lines.append("  - Interior angle at vertex 0 is unchanged (60 deg) because all three")
    lines.append("    vertices lie on the same circle (base_radius) and vertices 1,2 fixed.")
    lines.append("    This is a geometric consequence, NOT stability invariance.")
    lines.append("  - The stability margin depends on the shape of the whole polygon, not")
    lines.append("    on a single angle. The COM projection distance to each edge changes.")
    lines.append("  - The side-length changes (recorded above) are the direct cause of")
    lines.append("    the shift in the support polygon's boundary and hence of the")
    lines.append("    observed decrease in minimum stability margin.")
    lines.append("")
    (results_dir / "geometric_response_summary.txt").write_text("\n".join(lines))

    # --- plot: two triangles side-by-side with vertices labeled ---
    fig, ax = plt.subplots(figsize=(7, 7))
    for contacts, color, label in [(contacts_nom, "navy", "nominal"),
                                    (contacts_pert, "crimson", "perturbed (K-3.2)")]:
        closed = np.vstack([contacts, contacts[:1]])
        ax.plot(closed[:, 0], closed[:, 1], color=color, label=label, linewidth=1.5)
        ax.scatter(contacts[:, 0], contacts[:, 1], color=color, s=60, zorder=5)
    for i, c in enumerate(contacts_nom):
        ax.annotate(f"V{i} nom", c, textcoords="offset points", xytext=(6, 6),
                    fontsize=8, color="navy")
    for i, c in enumerate(contacts_pert):
        ax.annotate(f"V{i} pert", c, textcoords="offset points", xytext=(6, -12),
                    fontsize=8, color="crimson")
    # Draw base circle
    theta = np.linspace(0, 2 * np.pi, 300)
    r = 0.25
    ax.plot(r * np.cos(theta), r * np.sin(theta), color="grey",
            linestyle=":", linewidth=0.8, label="rotation circle (r=0.25)")
    ax.set_aspect("equal")
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.set_title("exp_010 — nominal vs K-3.2 perturbed support triangle")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "geometric_response.png", dpi=120)
    plt.close(fig)

    # --- console ---
    print("exp_010 completed (analysis only, no simulation).")
    print(f"  angle changes: V0={angles_pert[0]-angles_nom[0]:+.4f} deg, "
          f"V1={angles_pert[1]-angles_nom[1]:+.4f} deg, "
          f"V2={angles_pert[2]-angles_nom[2]:+.4f} deg")
    print(f"  side rel. changes: "
          + ", ".join(f"S{i}={100*(sides_pert[i]-sides_nom[i])/sides_nom[i]:+.3f}%"
                      for i in range(3)))
    print(f"  outputs in: {results_dir.resolve()}")


if __name__ == "__main__":
    main()
