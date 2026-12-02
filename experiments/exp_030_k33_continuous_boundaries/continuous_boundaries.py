"""
exp_030 — K-3.3 continuous switching boundary reconstruction
For each delta_r and each edge pair (i,j), find phi where m_i == m_j
on the circular path (bisection). A boundary point is "active" if the
corresponding edge is the argmin at that phi.
Rebuilds per-edge margins (not just argmin) from the same model geometry.
Outputs:
  results/continuous_switching_boundaries.csv
  results/boundary_persistence.csv
  results/switching_symmetry_analysis.csv
  results/summary.json
  results/boundaries_map.png
  results/persistence_histogram.png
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
DELTA_R_CRIT = 0.34307
TIE_TOL = 1e-6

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


def margin_at_phi(contacts, com_xy, phi_rad):
    com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(phi_rad), np.sin(phi_rad)])
    return all_edge_margins(com_k, contacts)


def find_boundaries_for_pair(contacts, com_xy, pair, n_scan=360):
    """Scan phi in [0, 2pi) for sign changes of m_i - m_j, bisect."""
    i, j = pair
    phis = np.linspace(0, 2 * np.pi, n_scan, endpoint=False)
    diffs = np.empty(n_scan)
    for k, phi in enumerate(phis):
        m = margin_at_phi(contacts, com_xy, phi)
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
                mm = margin_at_phi(contacts, com_xy, mid)
                dm = mm[i] - mm[j]
                if d1 * dm <= 0:
                    hi = mid
                else:
                    lo = mid
                    d1 = dm
            phi_r = 0.5 * (lo + hi) % (2 * np.pi)
            m = margin_at_phi(contacts, com_xy, phi_r)
            vals = sorted(m.values())
            gap = vals[1] - vals[0]
            # Active if the two edges meeting are the two smallest
            active = (abs(m[i] - vals[0]) < 1e-12) or (abs(m[j] - vals[0]) < 1e-12)
            roots.append({
                "phi_rad": phi_r,
                "phi_deg": float(np.rad2deg(phi_r)),
                "m_i": m[i], "m_j": m[j],
                "gap": gap,
                "active": bool(active),
            })
    return roots


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()
    delta_r_values = np.round(np.arange(0.0, DELTA_R_CRIT + 1e-9, 0.005), 4)

    print(f"exp_030: {len(delta_r_values)} delta_r values x 3 edge pairs", flush=True)

    boundary_rows = []
    persistence = {}  # key: (pair, round(phi_deg, 1)) -> list of delta_r

    for k, d in enumerate(delta_r_values):
        contacts = apply_k33_radial(base_rover, float(d))["contact_points"]
        for pair in [(EDGES[0], EDGES[1]), (EDGES[1], EDGES[2]), (EDGES[0], EDGES[2])]:
            roots = find_boundaries_for_pair(contacts, com_xy, pair)
            for r in roots:
                pair_label = f"{pair[0][0]}-{pair[0][1]}|{pair[1][0]}-{pair[1][1]}"
                boundary_rows.append((f"{d:.4f}", f"{pair_label}",
                                      f"{r['phi_deg']:.4f}",
                                      f"{r['gap']:.6e}",
                                      "yes" if r["active"] else "no"))
                if r["active"]:
                    key = (pair_label, round(r["phi_deg"], 0))
                    persistence.setdefault(key, []).append(float(d))
        if (k + 1) % 10 == 0 or (k + 1) == len(delta_r_values):
            print(f"  progress: {k+1}/{len(delta_r_values)}", flush=True)

    # --- CSV 1: continuous_switching_boundaries ---
    with open(results_dir / "continuous_switching_boundaries.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "pair", "phi_deg", "gap_m", "active"])
        for r in boundary_rows:
            w.writerow(r)

    # --- CSV 2: boundary_persistence ---
    pers_rows = []
    for (pair_label, phi_round), dr_list in sorted(persistence.items()):
        dr_sorted = sorted(dr_list)
        # find consecutive runs
        runs = []
        if dr_sorted:
            run_start = dr_sorted[0]
            prev = dr_sorted[0]
            run_len = 1
            for dd in dr_sorted[1:]:
                if abs(dd - prev - 0.005) < 1e-6:
                    run_len += 1
                    prev = dd
                else:
                    runs.append((run_start, prev, run_len))
                    run_start = dd
                    prev = dd
                    run_len = 1
            runs.append((run_start, prev, run_len))
        max_run = max(r[2] for r in runs)
        pers_rows.append((pair_label, f"{phi_round:.0f}",
                          len(dr_sorted), max_run,
                          f"{runs[0][0]:.3f}" if runs else "",
                          f"{runs[-1][1]:.3f}" if runs else ""))
    with open(results_dir / "boundary_persistence.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pair", "phi_deg_rounded", "n_delta_r_appearances",
                    "max_consecutive_run", "first_delta_r", "last_delta_r"])
        for r in pers_rows:
            w.writerow(r)

    # --- CSV 3: switching_symmetry_analysis ---
    # Compare the phi distributions of the three pairs (active boundaries only)
    active_boundaries = {p: [] for p in
                         [f"{EDGES[0][0]}-{EDGES[0][1]}|{EDGES[1][0]}-{EDGES[1][1]}",
                          f"{EDGES[1][0]}-{EDGES[1][1]}|{EDGES[2][0]}-{EDGES[2][1]}",
                          f"{EDGES[0][0]}-{EDGES[0][1]}|{EDGES[2][0]}-{EDGES[2][1]}"]}
    for r in boundary_rows:
        if r[4] == "yes":
            active_boundaries[r[1]].append(float(r[2]))

    sym_rows = []
    for p, vals in active_boundaries.items():
        if vals:
            sym_rows.append((p, len(vals),
                             f"{np.min(vals):.2f}", f"{np.max(vals):.2f}",
                             f"{np.mean(vals):.2f}", f"{np.std(vals):.2f}"))
        else:
            sym_rows.append((p, 0, "", "", "", ""))
    with open(results_dir / "switching_symmetry_analysis.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pair", "n_active_boundaries", "phi_min", "phi_max",
                    "phi_mean", "phi_std"])
        for r in sym_rows:
            w.writerow(r)

    # --- summary.json ---
    total_boundaries = len([r for r in boundary_rows if r[4] == "yes"])
    all_active_dr = sorted(set(float(r[0]) for r in boundary_rows if r[4] == "yes"))
    summary = {
        "total_boundary_points_all": len(boundary_rows),
        "total_boundary_points_active": total_boundaries,
        "delta_r_values_with_active_boundary": len(all_active_dr),
        "n_unique_persistent_keys": len(persistence),
        "max_persistence_run": max((r[3] for r in pers_rows), default=0),
        "active_per_pair": {p: len(vals) for p, vals in active_boundaries.items()},
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: boundary map in (delta_r, phi) ---
    fig, ax = plt.subplots(figsize=(10, 5))
    colors = {list(active_boundaries.keys())[0]: "navy",
              list(active_boundaries.keys())[1]: "darkgreen",
              list(active_boundaries.keys())[2]: "crimson"}
    for p, vals in active_boundaries.items():
        if not vals:
            continue
        # match each boundary point's delta_r and phi
        xs, ys = [], []
        for r in boundary_rows:
            if r[4] == "yes" and r[1] == p:
                xs.append(float(r[0]))
                ys.append(float(r[2]))
        ax.scatter(xs, ys, s=4, alpha=0.3, color=colors.get(p, "grey"),
                   label=p)
    ax.set_xlabel("delta_r (m)")
    ax.set_ylabel("phi on path (deg)")
    ax.set_title("exp_030 — continuous switching boundaries in (delta_r, phi)")
    ax.set_yticks(np.arange(0, 361, 45))
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=7, loc="upper right")
    fig.tight_layout()
    fig.savefig(results_dir / "boundaries_map.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: persistence histogram ---
    if pers_rows:
        runs = [r[3] for r in pers_rows]
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.hist(runs, bins=20, color="darkgreen", alpha=0.7, edgecolor="black")
        ax.set_xlabel("max consecutive run length (delta_r steps)")
        ax.set_ylabel("number of boundary keys")
        ax.set_title("exp_030 — boundary persistence histogram")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(results_dir / "persistence_histogram.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_030 completed.", flush=True)
    print(f"  total boundary points (all): {len(boundary_rows)}", flush=True)
    print(f"  active boundaries: {total_boundaries}", flush=True)
    print(f"  unique persistent keys: {len(persistence)}", flush=True)
    print(f"  max persistence run: {max((r[3] for r in pers_rows), default=0)}",
          flush=True)
    print("  active per pair:", flush=True)
    for p, vals in active_boundaries.items():
        print(f"    {p}: {len(vals)}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
