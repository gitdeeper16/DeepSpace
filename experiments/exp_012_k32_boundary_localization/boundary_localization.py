"""
exp_012 — K-3.2 stability boundary localization
Direction: positive only (0 to +50 deg)
Coarse sweep: 1 deg step
Refinement: 0.1 deg step around first zero crossing
Outputs:
  results/boundary_sweep.csv
  results/boundary_refinement.csv
  results/boundary_summary.txt
  results/stability_margin_vs_angle.png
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

    # --- Coarse sweep: 0..50 deg, step 1 ---
    print("Coarse sweep: 0..50 deg, step 1...", flush=True)
    coarse = []
    first_neg_coarse = None
    for dt in range(0, 51, 1):
        s = margin_at(base_rover, dt, steps=steps)
        coarse.append({
            "delta_theta_deg": float(dt),
            "min_margin_m": s["min"],
            "mean_margin_m": s["mean"],
        })
        if first_neg_coarse is None and s["min"] <= 0.0:
            first_neg_coarse = float(dt)
    print(f"  coarse done: first negative at {first_neg_coarse} deg", flush=True)

    with open(results_dir / "boundary_sweep.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "min_margin_m", "mean_margin_m"])
        for r in coarse:
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        f"{r['min_margin_m']:.6f}",
                        f"{r['mean_margin_m']:.6f}"])

    # --- Refinement: 0.1 deg around first crossing ---
    if first_neg_coarse is None:
        print("  no coarse crossing found; refinement skipped.", flush=True)
        refine_lo, refine_hi = 0.0, 0.0
    else:
        refine_lo = max(0.0, first_neg_coarse - 2.0)
        refine_hi = min(50.0, first_neg_coarse + 1.0)

    print(f"Refinement: {refine_lo:.1f}..{refine_hi:.1f} deg, step 0.1...", flush=True)
    refined = []
    last_stable = None
    first_unstable = None
    for dt_tenths in np.arange(int(refine_lo * 10), int(refine_hi * 10) + 1, 1):
        dt = dt_tenths / 10.0
        s = margin_at(base_rover, dt, steps=steps)
        refined.append({
            "delta_theta_deg": float(dt),
            "min_margin_m": s["min"],
            "mean_margin_m": s["mean"],
        })
        if s["min"] > 0.0:
            last_stable = float(dt)
        elif first_unstable is None:
            first_unstable = float(dt)
    print(f"  refined: last_stable={last_stable}, first_unstable={first_unstable}",
          flush=True)

    with open(results_dir / "boundary_refinement.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "min_margin_m", "mean_margin_m"])
        for r in refined:
            w.writerow([f"{r['delta_theta_deg']:.2f}",
                        f"{r['min_margin_m']:.6f}",
                        f"{r['mean_margin_m']:.6f}"])

    # --- Summary ---
    lines = []
    lines.append("exp_012 — K-3.2 stability boundary localization")
    lines.append("Direction: positive only (0..+50 deg); symmetry covers negative side")
    lines.append(f"Steps per simulation: {steps}")
    lines.append("")
    lines.append("Coarse sweep (step 1 deg, 0..50):")
    if first_neg_coarse is not None:
        lines.append(f"  first coarse negative: {first_neg_coarse:.1f} deg")
    else:
        lines.append("  no coarse negative found.")
    lines.append("")
    lines.append("Refinement (step 0.1 deg):")
    if last_stable is not None:
        lines.append(f"  last stable angle (min_margin > 0): {last_stable:.1f} deg")
    else:
        lines.append("  no stable angle in refinement range.")
    if first_unstable is not None:
        lines.append(f"  first unstable angle (min_margin <= 0): {first_unstable:.1f} deg")
    else:
        lines.append("  no unstable angle in refinement range.")
    if last_stable is not None and first_unstable is not None:
        bracket = 0.5 * (last_stable + first_unstable)
        lines.append(f"  threshold bracket: [{last_stable:.1f}, {first_unstable:.1f}] deg")
        lines.append(f"  midpoint estimate: {bracket:.2f} deg")
        lines.append(f"  negative-side symmetric estimate: {-bracket:.2f} deg "
                     f"(from symmetry, exp_011)")
    lines.append("")
    # Symmetry note
    lines.append("Symmetry note:")
    lines.append("  exp_011 confirmed |min(+dt) - min(-dt)| = 0.000000 m across the full sweep.")
    lines.append("  Therefore the negative-side threshold is taken as the additive inverse")
    lines.append("  of the positive-side threshold; NOT an independent measurement.")
    lines.append("")
    (results_dir / "boundary_summary.txt").write_text("\n".join(lines))

    # --- Plot ---
    coarse_dt = np.array([r["delta_theta_deg"] for r in coarse])
    coarse_min = np.array([r["min_margin_m"] for r in coarse])
    coarse_mean = np.array([r["mean_margin_m"] for r in coarse])

    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(coarse_dt, coarse_min, marker=".", color="navy", linewidth=1.2,
            label="coarse (1 deg)")
    ax.plot(coarse_dt, coarse_mean, marker=".", color="darkgreen",
            linestyle="--", linewidth=1.0, alpha=0.6, label="mean margin")
    if refined:
        ref_dt = np.array([r["delta_theta_deg"] for r in refined])
        ref_min = np.array([r["min_margin_m"] for r in refined])
        ax.plot(ref_dt, ref_min, marker="x", color="crimson", linewidth=1.0,
                label="refined (0.1 deg)")
    ax.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    if last_stable is not None and first_unstable is not None:
        ax.axvspan(last_stable, first_unstable, alpha=0.2, color="orange",
                   label=f"threshold bracket [{last_stable:.1f}, {first_unstable:.1f}]")
    ax.set_xlabel("delta_theta (deg)")
    ax.set_ylabel("stability margin (m)")
    ax.set_title("exp_012 — K-3.2 stability boundary (positive side)")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "stability_margin_vs_angle.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_012 completed.", flush=True)
    if last_stable is not None:
        print(f"  last stable angle:  {last_stable:.1f} deg", flush=True)
    if first_unstable is not None:
        print(f"  first unstable:     {first_unstable:.1f} deg", flush=True)
    if last_stable is not None and first_unstable is not None:
        print(f"  threshold bracket:  [{last_stable:.1f}, {first_unstable:.1f}] deg", flush=True)
        print(f"  midpoint estimate:  {0.5*(last_stable+first_unstable):.2f} deg", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
