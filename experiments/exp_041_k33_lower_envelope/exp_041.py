"""
exp_041 — K-3.3 lower-envelope crossover refinement
Refines the active crossovers (A: 80-100°, B: 140-160°, C: 20-40°, D: 265-275°)
and rebuilds the lower envelope from tracked local minima.
Path resolution: 800 and 1600 points, both tested for convergence.
No re-scan of the 36 directions; only the four refined ranges.
No use of rounded CSV values; direct computation at each theta.
Outputs:
  results/lower_envelope.csv
  results/crossover_refinement.csv
  results/triple_convergence.csv
  results/envelope_plot.png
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
BRANCH_TOL_DEG = 15.0

EDGES = [("V0", "V1"), ("V1", "V2"), ("V2", "V0")]
EDGE_LABELS = ["V0-V1", "V1-V2", "V2-V0"]

RANGES = {
    "A": (80.0, 100.0, 0.5),
    "B": (140.0, 160.0, 0.5),
    "C": (20.0, 40.0, 0.5),
    "D": (265.0, 275.0, 0.5),
}

# Seeds from exp_040 at theta near each range's start
SEEDS = {
    "A": [14.4, 149.4, 270.0],
    "B": [14.4, 149.4, 270.0],
    "C": [14.4, 149.4, 270.0],
    "D": [14.4, 149.4, 270.0],
}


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


def find_local_minima(contacts, com_xy, path_steps):
    margins = np.empty(path_steps)
    edges_at_step = []
    phis = np.empty(path_steps)
    for k in range(path_steps):
        t = 2.0 * np.pi * k / path_steps
        com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
        m = all_edge_margins(com_k, contacts)
        margins[k] = min(m.values())
        lim = min(m, key=m.get)
        edges_at_step.append(f"{lim[0]}-{lim[1]}")
        phis[k] = k * 360.0 / path_steps

    minima = []
    for k in range(path_steps):
        prev = margins[(k - 1) % path_steps]
        cur = margins[k]
        nxt = margins[(k + 1) % path_steps]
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


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()

    all_rows = []
    cross_rows = []
    triple_rows = []

    for res_label, path_steps in [("800", 800), ("1600", 1600)]:
        print(f"\n  === resolution {res_label} ===", flush=True)
        for range_label, (t_min, t_max, step) in RANGES.items():
            thetas = np.arange(t_min, t_max + 1e-9, step)
            print(f"  range {range_label}: theta {t_min:.0f}..{t_max:.0f}, "
                  f"{len(thetas)} values, resolution {path_steps}", flush=True)
            prev = {0: None, 1: None, 2: None}
            branch_phi = {0: None, 1: None, 2: None}
            for k, theta in enumerate(thetas):
                rover = apply_k33_direction(base_rover, DELTA_R, DELTA_ALPHA, float(theta))
                contacts = rover["contact_points"]
                minima = find_local_minima(contacts, com_xy, path_steps)

                current = {0: None, 1: None, 2: None}
                if k == 0:
                    for b, seed_phi in enumerate(SEEDS[range_label]):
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

                all_rows.append({
                    "range": range_label,
                    "resolution": int(path_steps),
                    "theta_alpha_deg": float(theta),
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
                })

                if range_label == "D":
                    triple_rows.append({
                        "resolution": int(path_steps),
                        "theta_alpha_deg": float(theta),
                        "M0": (current[0]["margin"] if current[0] else None),
                        "M1": (current[1]["margin"] if current[1] else None),
                        "M2": (current[2]["margin"] if current[2] else None),
                    })

                if (k + 1) % 10 == 0 or (k + 1) == len(thetas):
                    print(f"    progress: {k+1}/{len(thetas)}  "
                          f"theta={theta:.1f}  win={winning_b}  "
                          f"m={winning_m:.6f}", flush=True)

            # Detect crossovers in this range
            range_rows = [r for r in all_rows
                          if r["range"] == range_label
                          and r["resolution"] == int(path_steps)]
            for pair in [(0, 1), (0, 2), (1, 2)]:
                b1, b2 = pair
                for kk in range(len(range_rows) - 1):
                    r1 = range_rows[kk]
                    r2 = range_rows[kk + 1]
                    if r1[f"M{b1}"] is None or r2[f"M{b1}"] is None:
                        continue
                    if r1[f"M{b2}"] is None or r2[f"M{b2}"] is None:
                        continue
                    d1 = r1[f"M{b1}"] - r1[f"M{b2}"]
                    d2 = r2[f"M{b1}"] - r2[f"M{b2}"]
                    if d1 * d2 < 0:
                        frac = -d1 / (d2 - d1)
                        theta_cross = r1["theta_alpha_deg"] + frac * (
                            r2["theta_alpha_deg"] - r1["theta_alpha_deg"])
                        cross_rows.append({
                            "range": range_label,
                            "resolution": int(path_steps),
                            "branch_i": b1,
                            "branch_j": b2,
                            "theta_cross_deg": float(theta_cross),
                            "margin_at_cross": float(
                                r1[f"M{b1}"] + frac * (r2[f"M{b1}"] - r1[f"M{b1}"])),
                        })
                        break

    # --- CSVs ---
    with open(results_dir / "lower_envelope.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["range", "resolution", "theta_alpha_deg",
                    "M0", "M1", "M2", "phi0", "phi1", "phi2",
                    "winning_branch", "winning_margin", "winning_edge", "gap"])
        for r in all_rows:
            w.writerow([r["range"], r["resolution"],
                        f"{r['theta_alpha_deg']:.2f}",
                        f"{r['M0']:+.6f}" if r["M0"] is not None else "",
                        f"{r['M1']:+.6f}" if r["M1"] is not None else "",
                        f"{r['M2']:+.6f}" if r["M2"] is not None else "",
                        f"{r['phi0']:.2f}" if r["phi0"] is not None else "",
                        f"{r['phi1']:.2f}" if r["phi1"] is not None else "",
                        f"{r['phi2']:.2f}" if r["phi2"] is not None else "",
                        r["winning_branch"],
                        f"{r['winning_margin']:+.6f}",
                        r["winning_edge"],
                        f"{r['gap']:.6e}" if r["gap"] is not None else ""])

    with open(results_dir / "crossover_refinement.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["range", "resolution", "branch_i", "branch_j",
                    "theta_cross_deg", "margin_at_cross"])
        for r in cross_rows:
            w.writerow([r["range"], r["resolution"], r["branch_i"], r["branch_j"],
                        f"{r['theta_cross_deg']:.4f}",
                        f"{r['margin_at_cross']:+.9f}"])

    with open(results_dir / "triple_convergence.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["resolution", "theta_alpha_deg", "M0", "M1", "M2",
                    "spread_M0_M2", "spread_M1_M2"])
        for r in triple_rows:
            if r["M0"] is not None and r["M1"] is not None and r["M2"] is not None:
                spread0 = r["M0"] - r["M2"]
                spread1 = r["M1"] - r["M2"]
            else:
                spread0 = ""
                spread1 = ""
            w.writerow([r["resolution"], f"{r['theta_alpha_deg']:.2f}",
                        f"{r['M0']:+.9f}" if r["M0"] is not None else "",
                        f"{r['M1']:+.9f}" if r["M1"] is not None else "",
                        f"{r['M2']:+.9f}" if r["M2"] is not None else "",
                        f"{spread0:+.6e}" if spread0 != "" else "",
                        f"{spread1:+.6e}" if spread1 != "" else ""])

    # --- Summary ---
    summary = {
        "ranges": {k: {"min": v[0], "max": v[1], "step": v[2]} for k, v in RANGES.items()},
        "resolutions": [800, 1600],
        "crossover_convergence": {},
        "triple_spread_at_270": {},
    }
    for range_label in RANGES:
        summary["crossover_convergence"][range_label] = {}
        for pair in [(0, 1), (0, 2), (1, 2)]:
            for res in [800, 1600]:
                matches = [r for r in cross_rows
                           if r["range"] == range_label
                           and r["resolution"] == res
                           and (r["branch_i"], r["branch_j"]) == pair]
                if matches:
                    summary["crossover_convergence"][range_label][f"{pair[0]}-{pair[1]}_res{res}"] = {
                        "theta": matches[0]["theta_cross_deg"],
                        "margin": matches[0]["margin_at_cross"],
                    }
    for res in [800, 1600]:
        match = next((r for r in triple_rows
                     if r["resolution"] == res
                     and abs(r["theta_alpha_deg"] - 270.0) < 0.01), None)
        if match:
            summary["triple_spread_at_270"][f"res{res}"] = {
                "M0": match["M0"], "M1": match["M1"], "M2": match["M2"],
                "spread_M0_M2": (match["M0"] - match["M2"]) if match["M0"] and match["M2"] else None,
                "spread_M1_M2": (match["M1"] - match["M2"]) if match["M1"] and match["M2"] else None,
            }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot ---
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    axes = axes.flatten()
    for idx, range_label in enumerate(["A", "B", "C", "D"]):
        ax = axes[idx]
        rows_800 = [r for r in all_rows
                    if r["range"] == range_label and r["resolution"] == 800]
        if not rows_800:
            continue
        ts = np.array([r["theta_alpha_deg"] for r in rows_800])
        m0 = np.array([r["M0"] if r["M0"] is not None else np.nan for r in rows_800])
        m1 = np.array([r["M1"] if r["M1"] is not None else np.nan for r in rows_800])
        m2 = np.array([r["M2"] if r["M2"] is not None else np.nan for r in rows_800])
        ax.plot(ts, m0 * 1000, label="M0 (V2-V0)", color="navy", marker=".", markersize=3)
        ax.plot(ts, m1 * 1000, label="M1 (V0-V1)", color="darkgreen", marker=".", markersize=3)
        ax.plot(ts, m2 * 1000, label="M2 (V1-V2)", color="crimson", marker=".", markersize=3)
        ax.set_xlabel("theta_alpha (deg)")
        ax.set_ylabel("margin (mm)")
        ax.set_title(f"range {range_label}")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=7)
    fig.suptitle("exp_041 — lower envelope near active crossovers (800 pts)")
    fig.tight_layout()
    fig.savefig(results_dir / "envelope_plot.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("\nexp_041 completed.", flush=True)
    print(f"  crossover convergence:", flush=True)
    for k, v in summary["crossover_convergence"].items():
        print(f"    {k}: {v}", flush=True)
    print(f"  triple spread at 270:", flush=True)
    for k, v in summary["triple_spread_at_270"].items():
        print(f"    {k}: {v}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
