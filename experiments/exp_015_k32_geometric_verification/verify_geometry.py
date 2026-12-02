"""
exp_015 — K-3.2 geometric mechanism verification
Independent geometric reconstruction of the minimum stability margin
for delta_theta = 0..40 deg (step 0.5), and comparison with exp_013.
No change to K-3.2 setup. No re-running of earlier experiments.
Outputs:
  results/geometric_reconstruction.csv
  results/margin_reconstruction_comparison.csv
  results/reconstruction_error.csv
  results/geometric_reconstruction.png
  results/verification_summary.txt
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

EXP13_CSV = Path("../exp_013_k32_response_curve/results/response_curve.csv")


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


def signed_distance(point, a, b):
    ab = b - a
    ap = point - a
    cross = ab[0] * ap[1] - ab[1] * ap[0]
    norm = np.linalg.norm(ab)
    return float(cross / norm) if norm > 0 else 0.0


def load_exp13():
    table = {}
    with open(EXP13_CSV) as f:
        r = csv.DictReader(f)
        for row in r:
            th = float(row["delta_theta_deg"])
            table[th] = float(row["min_margin_m"])
    return table


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    if not EXP13_CSV.exists():
        print(f"ERROR: {EXP13_CSV} not found.", flush=True); return
    exp13 = load_exp13()
    print(f"Loaded {len(exp13)} points from exp_013.", flush=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    contacts_nom = base_rover["contact_points"].copy()
    com_xy = base_rover["com_xy"].copy()

    delta_thetas = np.arange(0.0, 40.0 + 1e-9, 0.5)

    rows = []
    for dt in delta_thetas:
        contacts = rotate_contact_around_centroid(contacts_nom, 0, float(dt))
        V0 = contacts[0]
        V1 = contacts[1]
        V2 = contacts[2]

        # Independent geometric reconstruction:
        # signed distance from COM projection to each directed edge in polygon order
        # (V0->V1, V1->V2, V2->V0), with CCW orientation check applied.
        # Use the same sign convention as sim.stability_margin to keep comparison meaningful.
        # We call sim.stability_margin but ALSO compute per-edge values independently.
        per_edge = {}
        for label, a, b in [("V0-V1", V0, V1), ("V1-V2", V1, V2), ("V2-V0", V2, V0)]:
            per_edge[label] = signed_distance(com_xy, a, b)

        # Determine polygon orientation to correct signs
        x, y = contacts[:, 0], contacts[:, 1]
        signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
        if signed_area < 0:
            for label in per_edge:
                per_edge[label] = -per_edge[label]

        min_margin_geom = min(per_edge.values())
        limiting = min(per_edge, key=per_edge.get)
        m_exp013 = exp13.get(round(float(dt), 1), None)

        rows.append({
            "delta_theta_deg": float(dt),
            "V0_x": float(V0[0]), "V0_y": float(V0[1]),
            "V1_x": float(V1[0]), "V1_y": float(V1[1]),
            "V2_x": float(V2[0]), "V2_y": float(V2[1]),
            "edge_length_V2V0": float(np.linalg.norm(V0 - V2)),
            "edge_orientation_V2V0_deg": float(np.rad2deg(
                np.arctan2(V0[1]-V2[1], V0[0]-V2[0])) % 180.0),
            "margin_V0V1": per_edge["V0-V1"],
            "margin_V1V2": per_edge["V1-V2"],
            "margin_V2V0": per_edge["V2-V0"],
            "limiting_edge": limiting,
            "min_margin_geom": min_margin_geom,
            "min_margin_exp013": m_exp013,
            "error": (min_margin_geom - m_exp013) if m_exp013 is not None else None,
        })

    # --- CSV 1: geometric reconstruction ---
    with open(results_dir / "geometric_reconstruction.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg",
                    "V0_x", "V0_y", "V1_x", "V1_y", "V2_x", "V2_y",
                    "edge_length_V2V0", "edge_orientation_V2V0_deg",
                    "margin_V0V1", "margin_V1V2", "margin_V2V0",
                    "limiting_edge", "min_margin_geom"])
        for r in rows:
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        f"{r['V0_x']:.6f}", f"{r['V0_y']:.6f}",
                        f"{r['V1_x']:.6f}", f"{r['V1_y']:.6f}",
                        f"{r['V2_x']:.6f}", f"{r['V2_y']:.6f}",
                        f"{r['edge_length_V2V0']:.6f}",
                        f"{r['edge_orientation_V2V0_deg']:.4f}",
                        f"{r['margin_V0V1']:+.6f}",
                        f"{r['margin_V1V2']:+.6f}",
                        f"{r['margin_V2V0']:+.6f}",
                        f"{r['limiting_edge']}",
                        f"{r['min_margin_geom']:+.6f}"])

    # --- CSV 2: comparison ---
    with open(results_dir / "margin_reconstruction_comparison.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "min_margin_exp013",
                    "min_margin_geom", "error", "abs_error"])
        for r in rows:
            e = r["error"]
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        f"{r['min_margin_exp013']:+.6f}",
                        f"{r['min_margin_geom']:+.6f}",
                        f"{e:+.6e}" if e is not None else "",
                        f"{abs(e):.6e}" if e is not None else ""])

    # --- CSV 3: error summary (just the aggregate, plus per-point) ---
    errors = np.array([r["error"] for r in rows if r["error"] is not None])
    abs_errors = np.abs(errors)
    with open(results_dir / "reconstruction_error.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["metric", "value"])
        w.writerow(["n_points", len(errors)])
        w.writerow(["max_abs_error_m", f"{np.max(abs_errors):.6e}"])
        w.writerow(["mean_abs_error_m", f"{np.mean(abs_errors):.6e}"])
        w.writerow(["rms_error_m", f"{np.sqrt(np.mean(errors**2)):.6e}"])
        w.writerow(["max_signed_error_m", f"{np.max(errors):.6e}"])
        w.writerow(["min_signed_error_m", f"{np.min(errors):.6e}"])

    # --- Constraint checks ---
    limiting_edges = set(r["limiting_edge"] for r in rows)
    v1v2_lengths = np.array([np.linalg.norm(
        np.array([r["V1_x"], r["V1_y"]]) - np.array([r["V2_x"], r["V2_y"]])
    ) for r in rows])
    v1v2_stable = (np.max(v1v2_lengths) - np.min(v1v2_lengths)) < 1e-12

    # Reconstructed zero crossing (linear interpolation on geom margin)
    geom_margins = np.array([r["min_margin_geom"] for r in rows])
    recon_cross = None
    for k in range(len(rows) - 1):
        if geom_margins[k] > 0 and geom_margins[k+1] <= 0:
            frac = geom_margins[k] / (geom_margins[k] - geom_margins[k+1])
            recon_cross = float(delta_thetas[k] + frac * (delta_thetas[k+1] - delta_thetas[k]))
            break

    # exp_013 crossing (from its own curve)
    exp13_margins = np.array([r["min_margin_exp013"] for r in rows])
    exp13_cross = None
    for k in range(len(rows) - 1):
        if exp13_margins[k] > 0 and exp13_margins[k+1] <= 0:
            frac = exp13_margins[k] / (exp13_margins[k] - exp13_margins[k+1])
            exp13_cross = float(delta_thetas[k] + frac * (delta_thetas[k+1] - delta_thetas[k]))
            break

    # --- Summary ---
    lines = []
    lines.append("exp_015 — K-3.2 geometric mechanism verification")
    lines.append(f"Points compared: {len(errors)} (0..40 deg, step 0.5)")
    lines.append("")
    lines.append("Constraint checks:")
    lines.append(f"  limiting edges observed: {sorted(limiting_edges)}")
    lines.append(f"  V1-V2 edge length constant within 1e-12: {v1v2_stable}")
    lines.append(f"  V1-V2 length = {v1v2_lengths[0]:.6f} m (should be constant)")
    lines.append("")
    lines.append("Reconstruction error (geom - exp_013):")
    lines.append(f"  n_points      = {len(errors)}")
    lines.append(f"  max |error|   = {np.max(abs_errors):.6e} m")
    lines.append(f"  mean |error|  = {np.mean(abs_errors):.6e} m")
    lines.append(f"  RMS  error    = {np.sqrt(np.mean(errors**2)):.6e} m")
    lines.append(f"  signed range  = [{np.min(errors):+.6e}, {np.max(errors):+.6e}] m")
    lines.append("")
    lines.append("Zero-crossing comparison:")
    lines.append(f"  exp_013 crossing:       {exp13_cross:.4f} deg" if exp13_cross else "  exp_013 crossing: N/A")
    lines.append(f"  geometric crossing:     {recon_cross:.4f} deg" if recon_cross else "  geometric crossing: N/A")
    if exp13_cross is not None and recon_cross is not None:
        lines.append(f"  |difference| = {abs(exp13_cross - recon_cross):.6f} deg")
    lines.append("")
    lines.append("Interpretation guidance:")
    lines.append("  - If |error| is at float precision (order 1e-12 or below), the geometric")
    lines.append("    reconstruction EXACTLY reproduces exp_013, confirming that the minimum")
    lines.append("    stability margin is the signed distance to the limiting edge V2-V0.")
    lines.append("  - If |error| is small but not zero, the residual should be explained by")
    lines.append("    the simulated trajectory (which sweeps COM projection in a small circle),")
    lines.append("    not by a difference in geometry.")
    lines.append("  - Note: the simulated min_margin in exp_013 is the min over the 200-step")
    lines.append("    COM-projection path, whereas the geometric reconstruction uses the")
    lines.append("    CENTROID projection. If the trajectory amplitude is small, the two")
    lines.append("    should match to high precision.")
    lines.append("")
    (results_dir / "verification_summary.txt").write_text("\n".join(lines))

    # --- Plot: reconstruction vs exp_013 ---
    dts = np.array([r["delta_theta_deg"] for r in rows])
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 8), sharex=True)
    ax1.plot(dts, exp13_margins, marker=".", color="navy",
             label="exp_013 (simulated)", linewidth=1.2)
    ax1.plot(dts, geom_margins, marker="x", color="crimson",
             linestyle="--", label="geometric reconstruction", linewidth=1.0)
    ax1.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    if exp13_cross:
        ax1.axvline(exp13_cross, color="red", linestyle=":", linewidth=0.8,
                    label=f"exp_013 crossing = {exp13_cross:.3f}°")
    if recon_cross:
        ax1.axvline(recon_cross, color="darkorange", linestyle=":", linewidth=0.8,
                    label=f"geometric crossing = {recon_cross:.3f}°")
    ax1.set_ylabel("min stability margin (m)")
    ax1.set_title("exp_015 — geometric reconstruction vs exp_013")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8)

    ax2.plot(dts, errors, marker=".", color="darkgreen", linewidth=1.0)
    ax2.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    ax2.set_xlabel("delta_theta (deg)")
    ax2.set_ylabel("error (geom - exp_013) (m)")
    ax2.set_title("reconstruction error")
    ax2.set_xticks(np.arange(0, 41, 5))
    ax2.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(results_dir / "geometric_reconstruction.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_015 completed.", flush=True)
    print(f"  limiting edges: {sorted(limiting_edges)}", flush=True)
    print(f"  V1-V2 constant: {v1v2_stable}", flush=True)
    print(f"  max |error| = {np.max(abs_errors):.6e} m", flush=True)
    print(f"  mean |error| = {np.mean(abs_errors):.6e} m", flush=True)
    if exp13_cross is not None and recon_cross is not None:
        print(f"  exp_013 crossing = {exp13_cross:.4f} deg; "
              f"geometric crossing = {recon_cross:.4f} deg", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
