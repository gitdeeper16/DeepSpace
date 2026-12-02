"""
exp_040 — K-3.3 perturbation direction dependence
delta_r = 0.10 m, delta_alpha = 0.10 m, theta_alpha = 0..350 deg (step 10, 36 values)
Path: 200 points, amplitude 0.05.
Tracks local minima across directions, detects crossovers between branches.
Outputs:
  results/direction_dependence.csv
  results/local_minima_by_direction.csv
  results/crossover_by_direction.csv
  results/summary.json
  results/direction_map.png
  results/critical_location_map.png
  results/residual_vs_direction.png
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
DELTA_R = 0.10
DELTA_ALPHA = 0.10
AXIS_DEG = 270.0
BRANCH_TOL_DEG = 15.0

EDGES = [("V0", "V1"), ("V1", "V2"), ("V2", "V0")]
EDGE_LABELS = ["V0-V1", "V1-V2", "V2-V0"]


def apply_k33_direction(rover, delta_r, delta_alpha, theta_alpha_deg, contact_index=0):
    com = rover["com_xy"].copy()
    p0 = rover["contact_points"][contact_index].copy()
    v0 = p0 - com
    r0 = np.linalg.norm(v0)
    u0 = v0 / r0
    theta = np.deg2rad(theta_alpha_deg)
    lateral = delta_alpha * np.array([np.cos(theta), np.sin(theta)])
    p_new = com + (r0 + delta_r) * u0 + lateral
    contacts = rover["contact_points"].copy()
    contacts[contact_index] = p_new
    return {**rover, "contact_points": contacts,
            "perturbation": {"delta_r": delta_r, "delta_alpha": delta_alpha,
                             "theta_alpha_deg": theta_alpha_deg}}


def all_edge_margins(com_k, contacts):
    x, y = contacts[:, 0], contacts[:, 1]
    signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
    flip = 1.0 if signed_area > 0 else -1.0
    out = {}
    for i, lab in enumerate(EDGES):
        a = contacts[i]
        b = contacts[(i + 1) % 3]
        out[lab] = flip * sim._signed_distance_point_to_edge(com_k, a, b)
    return out


def local_minima_over_path(contacts, com_xy):
    margins = np.empty(PATH_STEPS)
    edges_at_step = []
    phis = np.empty(PATH_STEPS)
    for k in range(PATH_STEPS):
        t = 2.0 * np.pi * k / PATH_STEPS
        com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
        m = all_edge_margins(com_k, contacts)
        margins[k] = min(m.values())
        lim = min(m, key=m.get)
        edges_at_step.append(f"{lim[0]}-{lim[1]}")
        phis[k] = k * 360.0 / PATH_STEPS

    minima = []
    for k in range(PATH_STEPS):
        prev = margins[(k - 1) % PATH_STEPS]
        cur = margins[k]
        nxt = margins[(k + 1) % PATH_STEPS]
        if cur <= prev and cur <= nxt:
            minima.append({"phi_deg": float(phis[k]),
                           "margin": float(cur),
                           "edge": edges_at_step[k]})
    return minima, margins, phis


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()

    thetas = np.arange(0, 360, 10, dtype=float)

    print(f"exp_040: {len(thetas)} directions, {PATH_STEPS} path points", flush=True)

    direction_rows = []
    minima_rows = []
    direction_minima = {}
    consistency_errors = []

    for k, theta in enumerate(thetas):
        rover = apply_k33_direction(base_rover, DELTA_R, DELTA_ALPHA, float(theta))
        contacts = rover["contact_points"]

        minima, margins, phis = local_minima_over_path(contacts, com_xy)

        # Cross-check stability_margin vs min(all_edge_margins)
        for step in range(0, PATH_STEPS, 50):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            direct = sim.stability_margin(com_k, contacts)
            by_edges = min(all_edge_margins(com_k, contacts).values())
            if abs(direct - by_edges) > 1e-10:
                consistency_errors.append((float(theta), step, direct, by_edges))

        gm_step = int(np.argmin(margins))
        gm_val = float(margins[gm_step])
        gm_phi = float(phis[gm_step])
        # edge at global min step
        t_gm = 2.0 * np.pi * gm_step / PATH_STEPS
        com_gm = com_xy + PATH_AMPLITUDE * np.array([np.cos(t_gm), np.sin(t_gm)])
        m_gm = all_edge_margins(com_gm, contacts)
        gm_edge = min(m_gm, key=m_gm.get)
        gm_edge_label = f"{gm_edge[0]}-{gm_edge[1]}"

        direction_minima[float(theta)] = minima
        direction_rows.append({
            "theta_alpha_deg": float(theta),
            "n_local_minima": len(minima),
            "global_min_margin": gm_val,
            "global_min_phi": gm_phi,
            "global_min_edge": gm_edge_label,
        })

        for m in minima:
            minima_rows.append({
                "theta_alpha_deg": float(theta),
                "phi_deg": m["phi_deg"],
                "margin": m["margin"],
                "edge": m["edge"],
            })

        if (k + 1) % 6 == 0 or (k + 1) == len(thetas):
            print(f"  progress: {k+1}/{len(thetas)}  theta={theta:.0f}  "
                  f"n_min={len(minima)}  gm={gm_val:.6f}  "
                  f"phi={gm_phi:.1f}  edge={gm_edge_label}", flush=True)

    # --- Branch tracking ---
    branches = []
    for theta in thetas:
        for m in direction_minima[float(theta)]:
            placed = False
            for b in branches:
                if b["last_theta"] == float(theta) - 10.0:
                    if abs(m["phi_deg"] - b["last_phi"]) < BRANCH_TOL_DEG:
                        b["points"].append({"theta": float(theta),
                                            "phi": m["phi_deg"],
                                            "margin": m["margin"],
                                            "edge": m["edge"]})
                        b["last_theta"] = float(theta)
                        b["last_phi"] = m["phi_deg"]
                        placed = True
                        break
            if not placed:
                branches.append({
                    "id": len(branches),
                    "points": [{"theta": float(theta),
                                "phi": m["phi_deg"],
                                "margin": m["margin"],
                                "edge": m["edge"]}],
                    "last_theta": float(theta),
                    "last_phi": m["phi_deg"],
                })

    # --- Crossover detection ---
    crossover_rows = []
    for i in range(len(branches)):
        for j in range(i + 1, len(branches)):
            si = {p["theta"]: p["margin"] for p in branches[i]["points"]}
            sj = {p["theta"]: p["margin"] for p in branches[j]["points"]}
            common = sorted(set(si.keys()) & set(sj.keys()))
            for k in range(len(common) - 1):
                t1, t2 = common[k], common[k + 1]
                if abs(t2 - t1 - 10.0) > 1e-6:
                    continue
                d1 = si[t1] - sj[t1]
                d2 = si[t2] - sj[t2]
                if d1 * d2 < 0:
                    frac = -d1 / (d2 - d1) if d2 != d1 else 0.5
                    theta_cross = t1 + frac * 10.0
                    crossover_rows.append({
                        "branch_i": i,
                        "branch_j": j,
                        "theta_cross_deg": float(theta_cross),
                        "margin_at_cross": float(si[t1] + frac * (si[t2] - si[t1])),
                    })

    # --- Write CSVs ---
    with open(results_dir / "direction_dependence.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["theta_alpha_deg", "n_local_minima", "global_min_margin",
                    "global_min_phi", "global_min_edge"])
        for r in direction_rows:
            w.writerow([f"{r['theta_alpha_deg']:.1f}",
                        r["n_local_minima"],
                        f"{r['global_min_margin']:+.6f}",
                        f"{r['global_min_phi']:.2f}",
                        r["global_min_edge"]])

    with open(results_dir / "local_minima_by_direction.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["theta_alpha_deg", "phi_deg", "margin", "edge"])
        for r in minima_rows:
            w.writerow([f"{r['theta_alpha_deg']:.1f}", f"{r['phi_deg']:.2f}",
                        f"{r['margin']:+.6f}", r["edge"]])

    with open(results_dir / "crossover_by_direction.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["branch_i", "branch_j", "theta_cross_deg", "margin_at_cross"])
        for r in crossover_rows:
            w.writerow([r["branch_i"], r["branch_j"],
                        f"{r['theta_cross_deg']:.2f}",
                        f"{r['margin_at_cross']:+.6f}"])

    # --- Summary ---
    summary = {
        "delta_r": DELTA_R,
        "delta_alpha": DELTA_ALPHA,
        "n_directions": len(thetas),
        "path_steps": PATH_STEPS,
        "n_local_minima_per_direction": {
            f"{float(t):.0f}": len(direction_minima[float(t)]) for t in thetas
        },
        "n_branches": len(branches),
        "n_crossovers": len(crossover_rows),
        "consistency_errors": len(consistency_errors),
        "global_min_range": [
            float(min(r["global_min_margin"] for r in direction_rows)),
            float(max(r["global_min_margin"] for r in direction_rows)),
        ],
        "global_min_edge_set": sorted(set(r["global_min_edge"]
                                           for r in direction_rows)),
        "theta_0_check": {
            "global_min": next((r["global_min_margin"] for r in direction_rows
                                if r["theta_alpha_deg"] == 0.0), None),
            "exp_039_global_min_at_0": 0.075000,
        },
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: global min vs theta ---
    thetas_arr = np.array([r["theta_alpha_deg"] for r in direction_rows])
    gm_arr = np.array([r["global_min_margin"] for r in direction_rows])
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(thetas_arr, gm_arr * 1000, marker="o", color="navy")
    ax.set_xlabel("theta_alpha (deg)")
    ax.set_ylabel("global min margin (mm)")
    ax.set_title("exp_040 — global min margin vs perturbation direction")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(results_dir / "direction_map.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: critical phi vs theta ---
    gm_phi_arr = np.array([r["global_min_phi"] for r in direction_rows])
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(thetas_arr, gm_phi_arr, marker="s", color="darkgreen")
    for i, t in enumerate(thetas_arr):
        ax.annotate(direction_rows[i]["global_min_edge"],
                    (t, gm_phi_arr[i]), textcoords="offset points",
                    xytext=(3, 3), fontsize=5)
    ax.set_xlabel("theta_alpha (deg)")
    ax.set_ylabel("phi of global min (deg)")
    ax.set_title("exp_040 — critical location vs perturbation direction")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(results_dir / "critical_location_map.png", dpi=120)
    plt.close(fig)

    # --- Plot 3: residual vs theta ---
    residuals = []
    for r in direction_rows:
        d = abs(r["global_min_phi"] - AXIS_DEG)
        residuals.append(min(d, 360.0 - d))
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(thetas_arr, residuals, marker="d", color="crimson")
    ax.set_xlabel("theta_alpha (deg)")
    ax.set_ylabel("residual from axis 270 (deg)")
    ax.set_title("exp_040 — residual vs perturbation direction")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(results_dir / "residual_vs_direction.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_040 completed.", flush=True)
    print(f"  n_branches: {len(branches)}", flush=True)
    print(f"  n_crossovers: {len(crossover_rows)}", flush=True)
    print(f"  consistency_errors: {len(consistency_errors)}", flush=True)
    print(f"  global_min range: {summary['global_min_range']}", flush=True)
    print(f"  global edges: {summary['global_min_edge_set']}", flush=True)
    print(f"  theta=0 check: {summary['theta_0_check']}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
