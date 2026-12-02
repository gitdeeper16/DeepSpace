"""
exp_031 — K-3.3 geometric symmetry verification of switching boundaries
Uses exp_030 continuous_switching_boundaries.csv.
- Extracts symmetry axis from nominal triangle (no assumed direction).
- Mirrors phi of V0-V1|V1-V2 boundaries about this axis.
- Matches against V1-V2|V2-V0 boundaries.
- Computes angular residuals.
- Tracks geometric branch persistence across delta_r.
Outputs:
  results/paired_boundary_coordinates.csv
  results/symmetry_residuals.csv
  results/boundary_branch_tracking.csv
  results/missing_active_boundaries.csv
  results/summary.json
  results/symmetry_residuals_hist.png
  results/branch_tracking.png
"""
import csv
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

EXP30_CSV = Path("../exp_030_k33_continuous_boundaries/results/continuous_switching_boundaries.csv")
TOL_DEG = 2.0  # tolerance for matching mirrored boundaries to actual ones


def extract_symmetry_axis_deg(contacts_nom):
    """
    For an equilateral triangle, the symmetry axis through V0 bisects V1-V2.
    The axis direction is from V0 to the midpoint of V1-V2.
    Returns the axis angle in degrees (world frame).
    """
    V0 = contacts_nom[0]
    V1 = contacts_nom[1]
    V2 = contacts_nom[2]
    midpoint = 0.5 * (V1 + V2)
    axis_vec = midpoint - V0
    return float(np.rad2deg(np.arctan2(axis_vec[1], axis_vec[0])) % 360.0)


def load_boundaries(path):
    rows = []
    with open(path) as f:
        r = csv.DictReader(f)
        for row in r:
            rows.append({
                "delta_r": float(row["delta_r_m"]),
                "pair": row["pair"],
                "phi_deg": float(row["phi_deg"]),
                "gap": float(row["gap_m"]),
                "active": row["active"] == "yes",
            })
    return rows


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    if not EXP30_CSV.exists():
        print(f"ERROR: {EXP30_CSV} not found.", flush=True); return

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    contacts_nom = base_rover["contact_points"]
    axis_deg = extract_symmetry_axis_deg(contacts_nom)
    print(f"Symmetry axis extracted from nominal triangle: {axis_deg:.4f} deg",
          flush=True)

    rows = load_boundaries(EXP30_CSV)
    print(f"Loaded {len(rows)} boundary points from exp_030.", flush=True)

    pair_a = "V0-V1|V1-V2"
    pair_b = "V1-V2|V2-V0"
    pair_ab = "V0-V1|V2-V0"

    # Group active boundaries by delta_r
    by_dr = {}
    for r in rows:
        if not r["active"]:
            continue
        d = round(r["delta_r"], 4)
        by_dr.setdefault(d, {"A": [], "B": [], "AB": []})
        if r["pair"] == pair_a:
            by_dr[d]["A"].append(r["phi_deg"])
        elif r["pair"] == pair_b:
            by_dr[d]["B"].append(r["phi_deg"])
        elif r["pair"] == pair_ab:
            by_dr[d]["AB"].append(r["phi_deg"])

    # Mirror phi of A about axis_deg
    def mirror_phi(phi, axis):
        """Reflect phi about axis: phi' = 2*axis - phi (mod 360)."""
        return (2.0 * axis - phi) % 360.0

    def angular_dist(a, b):
        d = abs(a - b)
        return min(d, 360.0 - d)

    # --- Pair A mirrored vs B for each delta_r ---
    paired_rows = []
    residual_rows = []
    missing_rows = []
    residuals_all = []

    for d in sorted(by_dr.keys()):
        A = by_dr[d]["A"]
        B = by_dr[d]["B"]
        AB = by_dr[d]["AB"]

        # For each A, mirror and match nearest B
        for phi_a in A:
            phi_a_mirror = mirror_phi(phi_a, axis_deg)
            if B:
                nearest_b = min(B, key=lambda x: angular_dist(phi_a_mirror, x))
                residual = angular_dist(phi_a_mirror, nearest_b)
                paired_rows.append((f"{d:.4f}", f"{phi_a:.4f}",
                                    f"{phi_a_mirror:.4f}", f"{nearest_b:.4f}",
                                    f"{residual:.4f}"))
                residual_rows.append((f"{d:.4f}", f"{residual:.4f}"))
                residuals_all.append(residual)

        # Check missing AB boundaries
        if len(AB) == 0:
            missing_rows.append((f"{d:.4f}", "AB_missing",
                                 f"{len(A)}", f"{len(B)}", "0"))

    with open(results_dir / "paired_boundary_coordinates.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "phi_A_deg", "phi_A_mirrored_deg",
                    "nearest_B_deg", "residual_deg"])
        for r in paired_rows:
            w.writerow(r)

    with open(results_dir / "symmetry_residuals.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "residual_deg"])
        for r in residual_rows:
            w.writerow(r)

    with open(results_dir / "missing_active_boundaries.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "event", "n_A", "n_B", "n_AB"])
        for r in missing_rows:
            w.writerow(r)

    # --- Branch tracking: persistent phi bands across delta_r ---
    # For each pair, collect active phi values per delta_r, cluster by proximity.
    def track_branches(pair_key):
        bands = []  # list of dicts: {phi_center, appearances: [(d, phi)]}
        for d in sorted(by_dr.keys()):
            phis = by_dr[d][pair_key]
            for phi in phis:
                placed = False
                for band in bands:
                    if angular_dist(phi, band["phi_center"]) < 5.0:
                        band["appearances"].append((d, phi))
                        band["phi_center"] = np.mean([p for _, p in band["appearances"]])
                        placed = True
                        break
                if not placed:
                    bands.append({"phi_center": phi, "appearances": [(d, phi)]})
        return bands

    branch_rows = []
    for pair_label, key in [(pair_a, "A"), (pair_b, "B"), (pair_ab, "AB")]:
        bands = track_branches(key)
        for i, band in enumerate(bands):
            apps = band["appearances"]
            dr_vals = [a[0] for a in apps]
            branch_rows.append((pair_label, i,
                                f"{band['phi_center']:.2f}",
                                len(apps),
                                f"{min(dr_vals):.3f}",
                                f"{max(dr_vals):.3f}",
                                f"{max(dr_vals) - min(dr_vals):.3f}"))
    with open(results_dir / "boundary_branch_tracking.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pair", "branch_id", "phi_center_deg",
                    "n_appearances", "delta_r_min", "delta_r_max", "delta_r_span"])
        for r in branch_rows:
            w.writerow(r)

    # --- summary.json ---
    res_arr = np.array(residuals_all) if residuals_all else np.array([0.0])
    summary = {
        "symmetry_axis_deg": axis_deg,
        "n_paired": len(paired_rows),
        "n_missing_AB": len(missing_rows),
        "residuals_deg": {
            "min": float(np.min(res_arr)),
            "max": float(np.max(res_arr)),
            "mean": float(np.mean(res_arr)),
            "std": float(np.std(res_arr)),
            "within_1deg": int(np.sum(res_arr <= 1.0)),
            "within_2deg": int(np.sum(res_arr <= 2.0)),
        },
        "n_branches": {
            "A": len([b for b in branch_rows if b[0] == pair_a]),
            "B": len([b for b in branch_rows if b[0] == pair_b]),
            "AB": len([b for b in branch_rows if b[0] == pair_ab]),
        },
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: residual histogram ---
    if residuals_all:
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.hist(res_arr, bins=30, color="navy", alpha=0.7, edgecolor="black")
        ax.axvline(np.mean(res_arr), color="red", linestyle="--",
                   label=f"mean = {np.mean(res_arr):.3f}°")
        ax.set_xlabel("angular residual (deg)")
        ax.set_ylabel("count")
        ax.set_title("exp_031 — symmetry residuals (mirrored A vs B)")
        ax.legend(fontsize=8)
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(results_dir / "symmetry_residuals_hist.png", dpi=120)
        plt.close(fig)

    # --- Plot 2: branch tracking (phi centers vs span) ---
    if branch_rows:
        fig, ax = plt.subplots(figsize=(10, 5))
        colors = {pair_a: "navy", pair_b: "darkgreen", pair_ab: "crimson"}
        for pair_label in [pair_a, pair_b, pair_ab]:
            xs, ys = [], []
            for r in branch_rows:
                if r[0] == pair_label:
                    xs.append(float(r[2]))
                    ys.append(float(r[6]))
            if xs:
                ax.scatter(xs, ys, s=30, color=colors[pair_label], label=pair_label)
        ax.set_xlabel("branch phi center (deg)")
        ax.set_ylabel("delta_r span (m)")
        ax.set_title("exp_031 — geometric branch persistence")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "branch_tracking.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_031 completed.", flush=True)
    print(f"  symmetry axis: {axis_deg:.4f} deg", flush=True)
    print(f"  paired boundaries: {len(paired_rows)}", flush=True)
    print(f"  missing AB boundaries (per delta_r): {len(missing_rows)}", flush=True)
    print(f"  residuals (deg): min={np.min(res_arr):.4f}  "
          f"mean={np.mean(res_arr):.4f}  max={np.max(res_arr):.4f}", flush=True)
    print(f"  within 1 deg: {int(np.sum(res_arr <= 1.0))}/{len(res_arr)}", flush=True)
    print(f"  within 2 deg: {int(np.sum(res_arr <= 2.0))}/{len(res_arr)}", flush=True)
    print(f"  branches (A/B/AB): "
          f"{summary['n_branches']['A']}/{summary['n_branches']['B']}/"
          f"{summary['n_branches']['AB']}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
