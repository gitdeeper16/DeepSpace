"""
exp_043 — K-3.3 perturbation magnitude dependence
delta_r = 0.10 m, delta_alpha in {0, 0.02, 0.05, 0.10, 0.15, 0.20} m
Angular step: 2 deg (180 directions for non-zero; 1 direction for zero)
Path resolution: 1600 points
Tracks local minima without assuming the number of branches.
Zero case: computed ONCE, marked as direction N/A.
Outputs:
  results/magnitude_dependence.csv
  results/boundary_vs_magnitude.csv
  results/envelope_by_magnitude.png
  results/summary.json
"""
import csv
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

DELTA_R = 0.10
PATH_AMPLITUDE = 0.05
PATH_STEPS = 1600
BRANCH_TOL_DEG = 15.0

DELTA_ALPHAS = [0.0, 0.02, 0.05, 0.10, 0.15, 0.20]
ANGULAR_STEP = 2.0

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
    return {**rover, "contact_points": contacts}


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


def find_local_minima(contacts, com_xy):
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
    return minima


def circ_dist(a, b):
    d = abs(a - b)
    return min(d, 360.0 - d)


def track_branch(minima, prev_phi, tol=BRANCH_TOL_DEG):
    if not minima:
        return None
    best = min(minima, key=lambda m: circ_dist(m["phi_deg"], prev_phi))
    if circ_dist(best["phi_deg"], prev_phi) < tol:
        return best
    return None


def run_zero_case(base_rover, com_xy):
    """Single computation for delta_alpha = 0."""
    rover = apply_k33_direction(base_rover, DELTA_R, 0.0, 0.0)
    contacts = rover["contact_points"]
    minima = find_local_minima(contacts, com_xy)
    if not minima:
        return {
            "delta_alpha": 0.0,
            "theta": None,
            "n_minima": 0,
            "branches": [],
            "winning_branch": None,
            "winning_margin": None,
            "winning_edge": None,
            "gap": None,
            "branches_tracked": 0,
        }
    sorted_minima = sorted(minima, key=lambda m: m["margin"])
    win = sorted_minima[0]
    second = sorted_minima[1] if len(sorted_minima) > 1 else None
    gap = (second["margin"] - win["margin"]) if second else None
    return {
        "delta_alpha": 0.0,
        "theta": None,
        "n_minima": len(minima),
        "branches": [{"phi_deg": m["phi_deg"],
                      "margin": m["margin"],
                      "edge": m["edge"]} for m in sorted_minima],
        "winning_branch": 0,
        "winning_margin": win["margin"],
        "winning_edge": win["edge"],
        "gap": gap,
        "branches_tracked": len(minima),
    }


def run_nonzero(base_rover, com_xy, delta_alpha):
    thetas = np.arange(0, 360, ANGULAR_STEP, dtype=float)
    rows = []
    branch_phi = {}
    branch_count = 0
    for k, theta in enumerate(thetas):
        rover = apply_k33_direction(base_rover, DELTA_R, delta_alpha, float(theta))
        contacts = rover["contact_points"]
        minima = find_local_minima(contacts, com_xy)

        current = {}
        if k == 0:
            for b, m in enumerate(minima):
                current[b] = m
                branch_phi[b] = m["phi_deg"]
            branch_count = len(minima)
        else:
            for b in range(branch_count):
                if b in branch_phi:
                    current[b] = track_branch(minima, branch_phi[b])
            for b in range(branch_count):
                if b in current and current[b] is not None:
                    branch_phi[b] = current[b]["phi_deg"]

        m_vals = [(b, current[b]["margin"], current[b]["edge"])
                  for b in current if current[b] is not None]
        if not m_vals:
            continue
        sorted_vals = sorted(m_vals, key=lambda x: x[1])
        win_b, win_m, win_edge = sorted_vals[0]
        second_m = sorted_vals[1][1] if len(sorted_vals) > 1 else None
        gap = (second_m - win_m) if second_m is not None else None

        rows.append({
            "delta_alpha": delta_alpha,
            "theta": float(theta),
            "n_minima": len(minima),
            "branches": [{"phi_deg": current[b]["phi_deg"],
                          "margin": current[b]["margin"],
                          "edge": current[b]["edge"]}
                         for b in sorted(current) if current[b] is not None],
            "winning_branch": win_b,
            "winning_margin": win_m,
            "winning_edge": win_edge,
            "gap": gap,
            "branches_tracked": len(m_vals),
        })
    return rows


def detect_active_crossovers(rows):
    crossovers = []
    for k in range(len(rows) - 1):
        r1 = rows[k]
        r2 = rows[k + 1]
        if r1["winning_branch"] == r2["winning_branch"]:
            continue
        b_prev = r1["winning_branch"]
        b_next = r2["winning_branch"]
        # find margins of these branches in each row
        def get_margin(row, b):
            for br in row["branches"]:
                pass
            # branch index b corresponds to sorted position; we stored winning_branch
            # as index in the sorted-by-phi branch list; use full list position
            if b < len(row["branches"]):
                return row["branches"][b]["margin"]
            return None
        m1p = get_margin(r1, b_prev)
        m1n = get_margin(r2, b_prev)
        m2p = get_margin(r1, b_next)
        m2n = get_margin(r2, b_next)
        if any(x is None for x in [m1p, m1n, m2p, m2n]):
            continue
        d1 = m1p - m2p
        d2 = m1n - m2n
        if d1 * d2 < 0:
            frac = -d1 / (d2 - d1)
            theta_cross = r1["theta"] + frac * (r2["theta"] - r1["theta"])
            crossovers.append({
                "delta_alpha": r1["delta_alpha"],
                "branch_prev": b_prev,
                "branch_next": b_next,
                "theta_cross": theta_cross,
            })
    return crossovers


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()

    all_rows = []
    summary = {"delta_alphas": DELTA_ALPHAS,
               "angular_step": ANGULAR_STEP,
               "path_steps": PATH_STEPS,
               "per_alpha": {}}

    # --- Zero case ---
    print("=== delta_alpha = 0.0 (reference, single computation) ===", flush=True)
    zero_row = run_zero_case(base_rover, com_xy)
    all_rows.append(zero_row)
    summary["per_alpha"]["0.0"] = {
        "direction": "N/A",
        "n_minima": zero_row["n_minima"],
        "winning_margin": zero_row["winning_margin"],
        "winning_edge": zero_row["winning_edge"],
        "branches_tracked": zero_row["branches_tracked"],
        "n_crossovers": 0,
    }
    print(f"  n_minima={zero_row['n_minima']}, "
          f"winning_margin={zero_row['winning_margin']:.6f}, "
          f"winning_edge={zero_row['winning_edge']}", flush=True)

    # --- Non-zero cases ---
    for da in DELTA_ALPHAS:
        if da == 0.0:
            continue
        print(f"\n=== delta_alpha = {da} ===", flush=True)
        rows = run_nonzero(base_rover, com_xy, da)
        crossovers = detect_active_crossovers(rows)
        all_rows.extend(rows)

        n_min_set = sorted(set(r["n_minima"] for r in rows))
        tracked_set = sorted(set(r["branches_tracked"] for r in rows))
        winning_edges = sorted(set(r["winning_edge"] for r in rows))

        summary["per_alpha"][f"{da}"] = {
            "n_thetas": len(rows),
            "n_minima_set": n_min_set,
            "branches_tracked_set": tracked_set,
            "n_crossovers": len(crossovers),
            "crossover_thetas": [round(c["theta_cross"], 2) for c in crossovers],
            "winning_edges": winning_edges,
            "winning_margin_range": [
                float(min(r["winning_margin"] for r in rows)),
                float(max(r["winning_margin"] for r in rows)),
            ],
        }
        print(f"  thetas={len(rows)}, n_minima={n_min_set}, "
              f"branches_tracked={tracked_set}", flush=True)
        print(f"  winning_edges={winning_edges}", flush=True)
        print(f"  crossovers={len(crossovers)}", flush=True)
        for c in crossovers:
            print(f"    theta={c['theta_cross']:.2f}  "
                  f"{c['branch_prev']}->{c['branch_next']}", flush=True)

    # --- CSV 1: magnitude_dependence ---
    with open(results_dir / "magnitude_dependence.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha", "theta", "n_minima",
                    "branches_json", "winning_branch",
                    "winning_margin", "winning_edge", "gap", "branches_tracked"])
        for r in all_rows:
            w.writerow([f"{r['delta_alpha']:.2f}",
                        f"{r['theta']:.2f}" if r["theta"] is not None else "N/A",
                        r["n_minima"],
                        json.dumps(r["branches"]),
                        r["winning_branch"] if r["winning_branch"] is not None else "",
                        f"{r['winning_margin']:+.6f}" if r["winning_margin"] is not None else "",
                        r["winning_edge"] if r["winning_edge"] else "",
                        f"{r['gap']:.6e}" if r["gap"] is not None else "",
                        r["branches_tracked"]])

    # --- CSV 2: boundary_vs_magnitude ---
    with open(results_dir / "boundary_vs_magnitude.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha", "n_crossovers", "crossover_thetas",
                    "n_minima_set", "winning_edges"])
        for da in DELTA_ALPHAS:
            key = f"{da}"
            if key in summary["per_alpha"]:
                d = summary["per_alpha"][key]
                w.writerow([f"{da:.2f}",
                            d.get("n_crossovers", 0),
                            json.dumps(d.get("crossover_thetas", [])),
                            json.dumps(d.get("n_minima_set", [])),
                            json.dumps(d.get("winning_edges", []))])

    # --- Summary ---
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot: envelope per magnitude ---
    nz = [da for da in DELTA_ALPHAS if da > 0]
    fig, axes = plt.subplots(1, len(nz), figsize=(4 * len(nz), 4.5), sharey=True)
    if len(nz) == 1:
        axes = [axes]
    for ax, da in zip(axes, nz):
        rows = [r for r in all_rows if abs(r["delta_alpha"] - da) < 1e-9
                and r["theta"] is not None]
        ts = np.array([r["theta"] for r in rows])
        # plot each branch if tracked
        branch_colors = ["navy", "darkgreen", "crimson", "orange", "purple"]
        for b_idx in range(5):
            margin_arr = []
            for r in rows:
                if b_idx < len(r["branches"]):
                    margin_arr.append(r["branches"][b_idx]["margin"])
                else:
                    margin_arr.append(np.nan)
            margin_arr = np.array(margin_arr)
            if not np.all(np.isnan(margin_arr)):
                ax.plot(ts, margin_arr * 1000,
                        label=f"branch {b_idx}",
                        color=branch_colors[b_idx % len(branch_colors)],
                        marker=".", markersize=2)
        ax.set_xlabel("theta (deg)")
        ax.set_title(f"delta_alpha = {da}")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=6)
    axes[0].set_ylabel("margin (mm)")
    fig.suptitle("exp_043 — lower envelope vs perturbation magnitude")
    fig.tight_layout()
    fig.savefig(results_dir / "envelope_by_magnitude.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("\nexp_043 completed.", flush=True)
    for da in DELTA_ALPHAS:
        key = f"{da}"
        d = summary["per_alpha"].get(key, {})
        if "n_crossovers" in d:
            print(f"  delta_alpha={da:.2f}: n_minima={d.get('n_minima_set')}, "
                  f"n_crossovers={d['n_crossovers']}, "
                  f"winning_edges={d.get('winning_edges')}", flush=True)
        else:
            print(f"  delta_alpha={da:.2f}: {d}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
