"""
exp_021 — K-3.3 radial relative position perturbation
A = V0 (contact point 0), B = COM projection.
Perturbation: radial change of V0 relative to COM projection,
keeping the angular position of V0 fixed.
Variables: delta_r (m).
Metric: min static stability margin + actual delta_r.
Baseline: delta_r = 0.
Validity: polygon area > 0, min edge > 1e-6, max edge < 3*base_radius.
Outputs:
  results/nominal.csv
  results/perturbed.csv
  results/radial_sweep.csv
  results/summary.txt
  results/comparison.png
  results/margin_vs_delta_r.png
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim


def polygon_metrics(contacts):
    pts = np.asarray(contacts, dtype=float)[:, :2]
    n = pts.shape[0]
    x, y = pts[:, 0], pts[:, 1]
    signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
    edges = [np.linalg.norm(pts[(i + 1) % n] - pts[i]) for i in range(n)]
    return float(signed_area), float(min(edges)), float(max(edges))


def is_geometrically_valid(contacts, base_radius=0.25):
    area, emin, emax = polygon_metrics(contacts)
    if area <= 1e-9:
        return False
    if emin <= 1e-6:
        return False
    if emax > 3.0 * base_radius:
        return False
    return True


def apply_k33_radial(rover, delta_r=0.0, contact_index=0):
    """
    K-3.3: radial relative position change of one contact point
    with respect to the COM projection (2D).
    The angular position of the contact point is preserved.
    Internal configuration (the other contacts) is preserved.
    """
    rover_p = {k: (v.copy() if hasattr(v, "copy") else v) for k, v in rover.items()}
    contacts = rover_p["contact_points"].copy()
    com = rover_p["com_xy"].copy()

    p = contacts[contact_index]
    v = p - com
    r = np.linalg.norm(v)
    if r < 1e-12:
        raise ValueError("Contact point coincides with COM projection.")
    p_new = com + v * (1.0 + delta_r / r)
    contacts[contact_index] = p_new
    rover_p["contact_points"] = contacts
    rover_p["perturbation"] = {
        "type": "K-3.3 radial relative position",
        "contact_index": contact_index,
        "delta_r": float(delta_r),
        "initial_distance": float(r),
    }
    return rover_p


def write_csv(path, rows, header):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    steps = 200

    # --- Single-point comparison: nominal vs delta_r = +0.08 m ---
    delta_r_single = 0.08
    rover_pert = apply_k33_radial(base_rover, delta_r=delta_r_single, contact_index=0)
    if not is_geometrically_valid(rover_pert["contact_points"]):
        print(f"WARNING: perturbed geometry invalid at delta_r={delta_r_single}",
              flush=True)

    margins_nom = sim.run_simulation(base_rover, steps=steps)
    margins_pert = sim.run_simulation(rover_pert, steps=steps)

    write_csv(results_dir / "nominal.csv",
              [(k, f"{margins_nom[k]:.6f}") for k in range(steps)],
              ["step", "stability_margin_m"])
    write_csv(results_dir / "perturbed.csv",
              [(k, f"{margins_pert[k]:.6f}") for k in range(steps)],
              ["step", "stability_margin_m"])

    # --- Radial sweep ---
    delta_r_values = np.round(np.arange(0.0, 0.20 + 1e-9, 0.01), 3)
    sweep_rows = []
    first_invalid = None
    first_negative = None

    for d in delta_r_values:
        try:
            rover_p = apply_k33_radial(base_rover, delta_r=float(d), contact_index=0)
        except ValueError:
            sweep_rows.append((f"{d:.3f}", "ERROR", "", ""))
            continue
        valid = is_geometrically_valid(rover_p["contact_points"])
        if not valid:
            if first_invalid is None:
                first_invalid = float(d)
            sweep_rows.append((f"{d:.3f}", "INVALID", "", ""))
            continue
        margins = sim.run_simulation(rover_p, steps=steps)
        s = sim.summarize(margins)
        if first_negative is None and s["min"] <= 0.0:
            first_negative = float(d)
        sweep_rows.append((f"{d:.3f}", "OK",
                           f"{s['min']:+.6f}", f"{s['mean']:+.6f}"))

    write_csv(results_dir / "radial_sweep.csv",
              sweep_rows,
              ["delta_r_m", "status", "min_margin_m", "mean_margin_m"])

    # --- Summary ---
    s_nom = sim.summarize(margins_nom)
    s_pert = sim.summarize(margins_pert)
    delta_min = s_pert["min"] - s_nom["min"]
    delta_mean = s_pert["mean"] - s_nom["mean"]

    lines = []
    lines.append("exp_021 — K-3.3 radial relative position perturbation")
    lines.append("A = V0 (contact 0), B = COM projection")
    lines.append(f"Single-point test: delta_r = {delta_r_single:+.3f} m (radial)")
    lines.append(f"Steps per simulation: {steps}")
    lines.append("")
    lines.append("Single-point comparison:")
    lines.append(f"  nominal:   min={s_nom['min']:+.6f}  mean={s_nom['mean']:+.6f}")
    lines.append(f"  perturbed: min={s_pert['min']:+.6f}  mean={s_pert['mean']:+.6f}")
    lines.append(f"  delta(min)={delta_min:+.6f}  delta(mean)={delta_mean:+.6f}")
    lines.append("")
    lines.append("Radial sweep (delta_r from 0 to 0.20, step 0.01):")
    for row in sweep_rows:
        lines.append(f"  delta_r={row[0]}  {row[1]:8s}  "
                     f"min={row[2]:>10s}  mean={row[3]:>10s}")
    lines.append("")
    if first_invalid is not None:
        lines.append(f"First geometric invalidity at delta_r = {first_invalid:.3f} m")
    else:
        lines.append("No geometric invalidity within [0, 0.20] m")
    if first_negative is not None:
        lines.append(f"First negative min_margin at delta_r = {first_negative:.3f} m")
    else:
        lines.append("No negative min_margin within [0, 0.20] m")
    (results_dir / "summary.txt").write_text("\n".join(lines))

    # --- Plot 1: nominal vs perturbed ---
    t = np.arange(steps)
    plt.figure(figsize=(9, 4))
    plt.plot(t, margins_nom, label="nominal (delta_r = 0)")
    plt.plot(t, margins_pert, label=f"perturbed (delta_r = {delta_r_single:+.2f} m)")
    plt.axhline(0.0, color="black", linewidth=0.8, linestyle="--")
    plt.xlabel("step")
    plt.ylabel("stability margin (m)")
    plt.title("exp_021 — K-3.3 radial perturbation (single point)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(results_dir / "comparison.png", dpi=120)
    plt.close()

    # --- Plot 2: margin vs delta_r ---
    ok = [(float(r[0]), float(r[2]), float(r[3])) for r in sweep_rows if r[1] == "OK"]
    if ok:
        ds = [x[0] for x in ok]
        mins = [x[1] for x in ok]
        means = [x[2] for x in ok]
        plt.figure(figsize=(9, 4))
        plt.plot(ds, mins, marker="o", label="min margin (governing)")
        plt.plot(ds, means, marker="s", linestyle="--", label="mean margin")
        plt.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
        plt.xlabel("delta_r (m)")
        plt.ylabel("stability margin (m)")
        plt.title("exp_021 — K-3.3: margin vs radial perturbation")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(results_dir / "margin_vs_delta_r.png", dpi=120)
        plt.close()

    # --- Console ---
    print("exp_021 completed.", flush=True)
    print(f"  nominal   min={s_nom['min']:+.6f}  mean={s_nom['mean']:+.6f}", flush=True)
    print(f"  perturbed min={s_pert['min']:+.6f}  mean={s_pert['mean']:+.6f}", flush=True)
    print(f"  delta(min)={delta_min:+.6f}  delta(mean)={delta_mean:+.6f}", flush=True)
    if first_invalid is not None:
        print(f"  first geometric invalidity: delta_r = {first_invalid:.3f} m", flush=True)
    if first_negative is not None:
        print(f"  first negative min_margin: delta_r = {first_negative:.3f} m", flush=True)
    else:
        print("  no negative min_margin within [0, 0.20] m", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
