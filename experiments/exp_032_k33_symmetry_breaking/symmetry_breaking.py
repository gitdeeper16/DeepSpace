"""
exp_032 — K-3.3 symmetry-breaking perturbation
Base: K-3.3 radial at delta_r = 0.10 m.
Add lateral offset delta_alpha of V0 perpendicular to axis (270 deg).
Measure: symmetry residual, branch count, limiting-edge distribution, min_margin.
Outputs:
  results/symmetry_residual_vs_alpha.csv
  results/branch_count_vs_alpha.csv
  results/limiting_edge_vs_alpha.csv
  results/min_margin_vs_alpha.csv
  results/summary.json
  results/symmetry_residual_plot.png
  results/edge_distribution_plot.png
"""
import csv
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

PATH_AMPLITUDE = 0.05
PATH_STEPS = 200
DELTA_R_BASE = 0.10
AXIS_DEG = 270.0

EDGES = [("V0", "V1"), ("V1", "V2"), ("V2", "V0")]
EDGE_LABELS = ["V0-V1", "V1-V2", "V2-V0"]


def apply_k33_radial(rover, delta_r=0.0, contact_index=0):
    rover_p = {k: (v.copy() if hasattr(v, "copy") else v) for k, v in rover.items()}
    contacts = rover_p["contact_points"].copy()
    com = rover_p["com_xy"].copy()
    p = contacts[contact_index]
    v = p - com
    r = np.linalg.norm(v)
    contacts[contact_index] = com + v * (1.0 + delta_r / r)
    rover_p["contact_points"] = contacts
    return rover_p


def apply_lateral_offset(rover, delta_alpha, contact_index=0):
    """
    Shift contact V0 laterally by delta_alpha along the direction perpendicular
    to the symmetry axis (270 deg). Perpendicular to 270 is 0 deg (i.e., +x).
    """
    rover_p = {k: (v.copy() if hasattr(v, "copy") else v) for k, v in rover.items()}
    contacts = rover_p["contact_points"].copy()
    # axis = 270 deg, perpendicular = 0 deg -> direction (1, 0)
    perp_deg = (AXIS_DEG + 90.0) % 360.0
    theta = np.deg2rad(perp_deg)
    shift = delta_alpha * np.array([np.cos(theta), np.sin(theta)])
    contacts[contact_index] = contacts[contact_index] + shift
    rover_p["contact_points"] = contacts
    return rover_p


def signed_distance(point, a, b):
    ab = b - a
    ap = point - a
    cross = ab[0] * ap[1] - ab[1] * ap[0]
    norm = np.linalg.norm(ab)
    return float(cross / norm) if norm > 0 else 0.0


def all_edge_margins(com_k, contacts):
    x, y = contacts[:, 0], contacts[:, 1]
    signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
    flip = 1.0 if signed_area > 0 else -1.0
    out = {}
    for i, lab in enumerate(EDGES):
        a = contacts[i]
        b = contacts[(i + 1) % 3]
        out[lab] = flip * signed_distance(com_k, a, b)
    return out


def find_boundaries(contacts, com_xy, pair, n_scan=360):
    i, j = pair
    phis = np.linspace(0, 2 * np.pi, n_scan, endpoint=False)
    diffs = np.empty(n_scan)
    for k, phi in enumerate(phis):
        com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(phi), np.sin(phi)])
        m = all_edge_margins(com_k, contacts)
        diffs[k] = m[i] - m[j]
    roots = []
    for k in range(n_scan):
        k2 = (k + 1) % n_scan
        d1, d2 = diffs[k], diffs[k2]
        if d1 * d2 < 0:
            lo, hi = phis[k], phis[k2]
            if hi < lo:
                hi += 2 * np.pi
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(mid), np.sin(mid)])
                mm = all_edge_margins(com_k, contacts)
                dm = mm[i] - mm[j]
                if d1 * dm <= 0:
                    hi = mid
                else:
                    lo = mid
                    d1 = dm
            phi_r = 0.5 * (lo + hi) % (2 * np.pi)
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(phi_r), np.sin(phi_r)])
            m = all_edge_margins(com_k, contacts)
            vals = sorted(m.values())
            active = (abs(m[i] - vals[0]) < 1e-12) or (abs(m[j] - vals[0]) < 1e-12)
            roots.append({"phi_deg": float(np.rad2deg(phi_r)), "active": active})
    return roots


def mirror_phi(phi, axis):
    return (2.0 * axis - phi) % 360.0


def angular_dist(a, b):
    d = abs(a - b)
    return min(d, 360.0 - d)


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()

    delta_alphas = np.round(np.arange(0.0, 0.10 + 1e-9, 0.01), 3)
    print(f"exp_032: {len(delta_alphas)} alpha values", flush=True)

    residual_rows = []
    branch_rows = []
    edge_rows = []
    margin_rows = []

    for k, da in enumerate(delta_alphas):
        rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
        rover = apply_lateral_offset(rover, delta_alpha=float(da), contact_index=0)
        contacts = rover["contact_points"]

        # Boundaries for pair A: V0-V1 | V1-V2
        pair_A = (EDGES[0], EDGES[1])
        pair_B = (EDGES[1], EDGES[2])
        pair_AB = (EDGES[0], EDGES[2])

        roots_A = find_boundaries(contacts, com_xy, pair_A)
        roots_B = find_boundaries(contacts, com_xy, pair_B)
        roots_AB = find_boundaries(contacts, com_xy, pair_AB)

        A_active = [r["phi_deg"] for r in roots_A if r["active"]]
        B_active = [r["phi_deg"] for r in roots_B if r["active"]]
        AB_active = [r["phi_deg"] for r in roots_AB if r["active"]]

        # Symmetry residuals: mirror A about axis, match to B
        residuals = []
        for phi_a in A_active:
            phi_a_m = mirror_phi(phi_a, AXIS_DEG)
            if B_active:
                nearest_b = min(B_active, key=lambda x: angular_dist(phi_a_m, x))
                residuals.append(angular_dist(phi_a_m, nearest_b))
        if residuals:
            mean_res = float(np.mean(residuals))
            max_res = float(np.max(residuals))
        else:
            mean_res = None
            max_res = None

        residual_rows.append((f"{da:.3f}",
                              f"{mean_res:.4f}" if mean_res is not None else "",
                              f"{max_res:.4f}" if max_res is not None else ""))

        # Branch counts
        branch_rows.append((f"{da:.3f}", len(A_active), len(B_active), len(AB_active)))

        # Limiting-edge distribution over path
        argmin_counts = {lab: 0 for lab in EDGE_LABELS}
        margins_arr = np.empty(PATH_STEPS)
        for step in range(PATH_STEPS):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = all_edge_margins(com_k, contacts)
            j = int(np.argmin([m[lab] for lab in EDGES]))
            argmin_counts[EDGE_LABELS[j]] += 1
            margins_arr[step] = min(m.values())

        edge_rows.append((f"{da:.3f}",
                          argmin_counts["V0-V1"],
                          argmin_counts["V1-V2"],
                          argmin_counts["V2-V0"]))

        s = sim.summarize(margins_arr)
        margin_rows.append((f"{da:.3f}",
                            f"{s['min']:+.6f}",
                            f"{s['mean']:+.6f}"))

        if (k + 1) % 2 == 0 or (k + 1) == len(delta_alphas):
            print(f"  progress: {k+1}/{len(delta_alphas)}", flush=True)

    # --- CSV 1: symmetry_residual_vs_alpha ---
    with open(results_dir / "symmetry_residual_vs_alpha.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "mean_residual_deg", "max_residual_deg"])
        for r in residual_rows:
            w.writerow(r)

    # --- CSV 2: branch_count_vs_alpha ---
    with open(results_dir / "branch_count_vs_alpha.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "branch_A", "branch_B", "branch_AB"])
        for r in branch_rows:
            w.writerow(r)

    # --- CSV 3: limiting_edge_vs_alpha ---
    with open(results_dir / "limiting_edge_vs_alpha.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "count_V0V1", "count_V1V2", "count_V2V0"])
        for r in edge_rows:
            w.writerow(r)

    # --- CSV 4: min_margin_vs_alpha ---
    with open(results_dir / "min_margin_vs_alpha.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "min_margin", "mean_margin"])
        for r in margin_rows:
            w.writerow(r)

    # --- summary.json ---
    valid_res = [float(r[1]) for r in residual_rows if r[1]]
    valid_maxres = [float(r[2]) for r in residual_rows if r[2]]
    summary = {
        "delta_r_base": DELTA_R_BASE,
        "axis_deg": AXIS_DEG,
        "delta_alpha_values": [float(x) for x in delta_alphas],
        "symmetry_residual": {
            "mean_of_means": float(np.mean(valid_res)) if valid_res else None,
            "max_of_means": float(np.max(valid_res)) if valid_res else None,
            "mean_of_maxes": float(np.mean(valid_maxres)) if valid_maxres else None,
            "max_of_maxes": float(np.max(valid_maxres)) if valid_maxres else None,
        },
        "branch_A_range": [min(r[1] for r in branch_rows),
                            max(r[1] for r in branch_rows)],
        "branch_B_range": [min(r[2] for r in branch_rows),
                            max(r[2] for r in branch_rows)],
        "branch_AB_range": [min(r[3] for r in branch_rows),
                             max(r[3] for r in branch_rows)],
        "min_margin_first": float(margin_rows[0][1]),
        "min_margin_last": float(margin_rows[-1][1]),
        "mean_margin_first": float(margin_rows[0][2]),
        "mean_margin_last": float(margin_rows[-1][2]),
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: symmetry residual vs alpha ---
    da_arr = np.array([float(r[0]) for r in residual_rows])
    mean_res_arr = np.array([float(r[1]) if r[1] else np.nan for r in residual_rows])
    max_res_arr = np.array([float(r[2]) if r[2] else np.nan for r in residual_rows])

    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(da_arr, mean_res_arr, marker="o", label="mean residual", color="navy")
    ax.plot(da_arr, max_res_arr, marker="s", linestyle="--", label="max residual", color="crimson")
    ax.set_xlabel("delta_alpha (m)")
    ax.set_ylabel("symmetry residual (deg)")
    ax.set_title("exp_032 — symmetry residual vs lateral offset")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "symmetry_residual_plot.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: edge distribution vs alpha ---
    fig, ax = plt.subplots(figsize=(10, 4.5))
    counts = np.array([[float(r[1]), float(r[2]), float(r[3])] for r in edge_rows])
    ax.stackplot(da_arr, counts.T,
                 labels=["V0-V1", "V1-V2", "V2-V0"],
                 colors=["navy", "darkgreen", "crimson"], alpha=0.6)
    ax.set_xlabel("delta_alpha (m)")
    ax.set_ylabel("argmin count (out of 200)")
    ax.set_title("exp_032 — limiting-edge distribution vs lateral offset")
    ax.legend(fontsize=8, loc="upper right")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(results_dir / "edge_distribution_plot.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_032 completed.", flush=True)
    print(f"  delta_r base: {DELTA_R_BASE:.2f} m, axis: {AXIS_DEG:.1f} deg", flush=True)
    print(f"  mean-of-means residual: {summary['symmetry_residual']['mean_of_means']:.4f} deg",
          flush=True)
    print(f"  max-of-means residual: {summary['symmetry_residual']['max_of_means']:.4f} deg",
          flush=True)
    print(f"  min_margin: {summary['min_margin_first']:.6f} -> "
          f"{summary['min_margin_last']:.6f} m", flush=True)
    print(f"  mean_margin: {summary['mean_margin_first']:.6f} -> "
          f"{summary['mean_margin_last']:.6f} m", flush=True)
    print(f"  branch_A range: {summary['branch_A_range']}", flush=True)
    print(f"  branch_AB range: {summary['branch_AB_range']}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
