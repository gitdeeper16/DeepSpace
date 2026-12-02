"""
exp_042 — K-3.3 lower-envelope structural verification
Tests the stability of the lower envelope's branch-control boundaries
(around 30, 150, 270 deg) under changes in the ANGULAR scan resolution
(10, 5, 2 deg), with path resolution fixed at 1600 points.
Outputs:
  results/envelope_stability.csv
  results/crossover_stability.csv
  results/envelope_by_resolution.png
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
DELTA_ALPHA = 0.10
PATH_AMPLITUDE = 0.05
PATH_STEPS = 1600
BRANCH_TOL_DEG = 15.0

EDGES = [("V0", "V1"), ("V1", "V2"), ("V2", "V0")]
EDGE_LABELS = ["V0-V1", "V1-V2", "V2-V0"]

ANGULAR_RESOLUTIONS = [10, 5, 2]
SEEDS = [14.4, 149.4, 270.0]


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


def run_for_resolution(base_rover, com_xy, step_deg):
    thetas = np.arange(0, 360, step_deg, dtype=float)
    rows = []
    branch_phi = {0: None, 1: None, 2: None}
    for k, theta in enumerate(thetas):
        rover = apply_k33_direction(base_rover, DELTA_R, DELTA_ALPHA, float(theta))
        contacts = rover["contact_points"]
        minima = find_local_minima(contacts, com_xy)

        current = {0: None, 1: None, 2: None}
        if k == 0:
            for b, seed_phi in enumerate(SEEDS):
                if minima:
                    best = min(minima, key=lambda m: circ_dist(m["phi_deg"], seed_phi))
                    current[b] = best
        else:
            for b in range(3):
                if branch_phi[b] is not None:
                    current[b] = track_branch(minima, branch_phi[b])

        for b in range(3):
            if current[b] is not None:
                branch_phi[b] = current[b]["phi_deg"]

        m_vals = [(b, current[b]["margin"], current[b]["edge"])
                  for b in range(3) if current[b] is not None]
        if not m_vals:
            continue
        sorted_vals = sorted(m_vals, key=lambda x: x[1])
        winning_b, winning_m, winning_edge = sorted_vals[0]
        second_m = sorted_vals[1][1] if len(sorted_vals) > 1 else None
        gap = (second_m - winning_m) if second_m is not None else None

        rows.append({
            "step_deg": step_deg,
            "theta": float(theta),
            "n_minima": len(minima),
            "M0": (current[0]["margin"] if current[0] else None),
            "M1": (current[1]["margin"] if current[1] else None),
            "M2": (current[2]["margin"] if current[2] else None),
            "phi0": (current[0]["phi_deg"] if current[0] else None),
            "phi1": (current[1]["phi_deg"] if current[1] else None),
            "phi2": (current[2]["phi_deg"] if current[2] else None),
            "winning_branch": winning_b,
            "winning_margin": winning_m,
            "winning_edge": winning_edge,
            "gap": gap,
            "branches_tracked": sum(1 for b in range(3) if current[b] is not None),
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
        m_prev_1 = r1[f"M{b_prev}"]
        m_next_1 = r2[f"M{b_prev}"]
        m_prev_2 = r1[f"M{b_next}"]
        m_next_2 = r2[f"M{b_next}"]
        if any(x is None for x in [m_prev_1, m_next_1, m_prev_2, m_next_2]):
            continue
        d1 = m_prev_1 - m_prev_2
        d2 = m_next_1 - m_next_2
        if d1 * d2 < 0:
            frac = -d1 / (d2 - d1)
            theta_cross = r1["theta"] + frac * (r2["theta"] - r1["theta"])
            crossovers.append({
                "step_deg": r1["step_deg"],
                "branch_prev": b_prev,
                "branch_next": b_next,
                "theta_prev": r1["theta"],
                "theta_next": r2["theta"],
                "theta_cross": theta_cross,
                "margin_prev_at_prev": m_prev_1,
                "margin_next_at_prev": m_prev_2,
                "margin_prev_at_next": m_next_1,
                "margin_next_at_next": m_next_2,
            })
    return crossovers


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()

    all_rows = []
    all_crossovers = []
    summary_data = {}

    for step_deg in ANGULAR_RESOLUTIONS:
        print(f"\n=== angular resolution {step_deg} deg ===", flush=True)
        rows = run_for_resolution(base_rover, com_xy, step_deg)
        crossovers = detect_active_crossovers(rows)
        all_rows.extend(rows)
        all_crossovers.extend(crossovers)
        summary_data[str(step_deg)] = {
            "n_thetas": len(rows),
            "n_crossovers": len(crossovers),
            "n_minima_set": sorted(set(r["n_minima"] for r in rows)),
            "branches_tracked_set": sorted(set(r["branches_tracked"] for r in rows)),
            "crossover_thetas": [round(c["theta_cross"], 3) for c in crossovers],
        }
        print(f"  thetas: {len(rows)}, crossovers: {len(crossovers)}", flush=True)
        for c in crossovers:
            print(f"    theta={c['theta_cross']:.3f}  "
                  f"{c['branch_prev']}->{c['branch_next']}", flush=True)

    with open(results_dir / "envelope_stability.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["step_deg", "theta_alpha_deg", "n_minima",
                    "M0", "M1", "M2",
                    "winning_branch", "winning_margin", "winning_edge",
                    "gap", "branches_tracked"])
        for r in all_rows:
            w.writerow([r["step_deg"], f"{r['theta']:.2f}", r["n_minima"],
                        f"{r['M0']:+.6f}" if r["M0"] is not None else "",
                        f"{r['M1']:+.6f}" if r["M1"] is not None else "",
                        f"{r['M2']:+.6f}" if r["M2"] is not None else "",
                        r["winning_branch"],
                        f"{r['winning_margin']:+.6f}", r["winning_edge"],
                        f"{r['gap']:.6e}" if r["gap"] is not None else "",
                        r["branches_tracked"]])

    with open(results_dir / "crossover_stability.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["step_deg", "branch_prev", "branch_next",
                    "theta_prev", "theta_next", "theta_cross",
                    "margin_prev_at_prev", "margin_next_at_prev",
                    "margin_prev_at_next", "margin_next_at_next"])
        for c in all_crossovers:
            w.writerow([c["step_deg"], c["branch_prev"], c["branch_next"],
                        f"{c['theta_prev']:.2f}", f"{c['theta_next']:.2f}",
                        f"{c['theta_cross']:.4f}",
                        f"{c['margin_prev_at_prev']:+.9f}",
                        f"{c['margin_next_at_prev']:+.9f}",
                        f"{c['margin_prev_at_next']:+.9f}",
                        f"{c['margin_next_at_next']:+.9f}"])

    summary = {
        "angular_resolutions": ANGULAR_RESOLUTIONS,
        "path_steps": PATH_STEPS,
        "per_resolution": summary_data,
        "expected_boundaries": {"0-2": 30.0, "2-1": 150.0, "1-0": 270.0},
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5), sharey=True)
    for ax, step_deg in zip(axes, ANGULAR_RESOLUTIONS):
        rows = [r for r in all_rows if r["step_deg"] == step_deg]
        ts = np.array([r["theta"] for r in rows])
        m0 = np.array([r["M0"] if r["M0"] is not None else np.nan for r in rows])
        m1 = np.array([r["M1"] if r["M1"] is not None else np.nan for r in rows])
        m2 = np.array([r["M2"] if r["M2"] is not None else np.nan for r in rows])
        ax.plot(ts, m0 * 1000, label="M0 (V2-V0)", color="navy", marker=".", markersize=2)
        ax.plot(ts, m1 * 1000, label="M1 (V0-V1)", color="darkgreen", marker=".", markersize=2)
        ax.plot(ts, m2 * 1000, label="M2 (V1-V2)", color="crimson", marker=".", markersize=2)
        ax.set_xlabel("theta (deg)")
        ax.set_title(f"angular step {step_deg} deg")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=7)
    axes[0].set_ylabel("margin (mm)")
    fig.suptitle("exp_042 — lower envelope vs angular resolution")
    fig.tight_layout()
    fig.savefig(results_dir / "envelope_by_resolution.png", dpi=120)
    plt.close(fig)

    print("\nexp_042 completed.", flush=True)
    for step_deg in ANGULAR_RESOLUTIONS:
        sd = summary_data[str(step_deg)]
        print(f"  step {step_deg} deg: {sd['n_crossovers']} crossovers, "
              f"n_minima set = {sd['n_minima_set']}, "
              f"branches tracked = {sd['branches_tracked_set']}", flush=True)
        print(f"    crossover thetas: {sd['crossover_thetas']}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
