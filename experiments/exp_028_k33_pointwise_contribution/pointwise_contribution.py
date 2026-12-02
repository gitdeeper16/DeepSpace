"""
exp_028 — K-3.3 pointwise limiting-edge contribution analysis
Rebuild 200 path points per delta_r, record:
- per-edge margins at each point
- argmin edge at each point
- contribution of each edge to the change of mean_margin from baseline
- switching map: points where argmin changes with delta_r
Outputs:
  results/pointwise_edge_margins.csv
  results/active_edge_distribution.csv
  results/mean_margin_contributions.csv
  results/edge_switching_map.csv
  results/summary.json
  results/contribution_bar.png
  results/switching_map.png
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


def collect_margins(contacts, com_xy):
    """Return matrix M[step][edge_idx] of margins and argmin index per step."""
    M = np.empty((PATH_STEPS, 3), dtype=float)
    argmin = np.empty(PATH_STEPS, dtype=int)
    for k in range(PATH_STEPS):
        t = 2.0 * np.pi * k / PATH_STEPS
        com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
        m = all_edge_margins(com_k, contacts)
        for j, lab in enumerate(EDGES):
            M[k, j] = m[lab]
        argmin[k] = int(np.argmin(M[k]))
    return M, argmin


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()
    delta_r_values = np.round(np.arange(0.0, DELTA_R_CRIT + 1e-9, 0.005), 4)

    print(f"exp_028: {len(delta_r_values)} delta_r values x {PATH_STEPS} points",
          flush=True)

    # Baseline
    contacts0 = apply_k33_radial(base_rover, 0.0)["contact_points"]
    M0, argmin0 = collect_margins(contacts0, com_xy)
    min0 = np.min(M0, axis=1)
    mean0 = float(np.mean(min0))

    # Per-point contributions dictionary for each delta_r
    contribution_rows = []
    active_edge_rows = []
    switching_rows = []
    pointwise_rows = []

    for k, d in enumerate(delta_r_values):
        if float(d) == 0.0:
            M = M0.copy()
            argmin = argmin0.copy()
        else:
            contacts = apply_k33_radial(base_rover, float(d))["contact_points"]
            M, argmin = collect_margins(contacts, com_xy)
        min_m = np.min(M, axis=1)
        mean_m = float(np.mean(min_m))

        # Active edge counts
        cnts = [int(np.sum(argmin == j)) for j in range(3)]
        active_edge_rows.append((f"{d:.4f}", cnts[0], cnts[1], cnts[2]))

        # Contribution decomposition:
        # total change in mean_margin = (1/N) * sum over steps of (min_m[k] - min0[k])
        # We attribute the per-step change to the edge that is argmin at k in either state.
        # Rule: if argmin0[k] != argmin[k], we split by which edge "dominates" the change:
        # attribute to the edge with the larger improvement at that step.
        step_change = min_m - min0
        contrib = np.zeros(3, dtype=float)
        for step in range(PATH_STEPS):
            if step_change[step] == 0.0:
                continue
            j0 = argmin0[step]
            j1 = argmin[step]
            if j0 == j1:
                contrib[j0] += step_change[step]
            else:
                # Attribute to the edge whose margin changed more (most negative improvement)
                d0 = M[step, j0] - M0[step, j0]
                d1 = M[step, j1] - M0[step, j1]
                # Whichever is larger (more positive) drives the min change
                if d1 >= d0:
                    contrib[j1] += step_change[step]
                else:
                    contrib[j0] += step_change[step]
        mean_contrib = contrib / PATH_STEPS
        contribution_rows.append((f"{d:.4f}",
                                  f"{mean_contrib[0]:+.6f}",
                                  f"{mean_contrib[1]:+.6f}",
                                  f"{mean_contrib[2]:+.6f}",
                                  f"{mean_m:.6f}"))

        # Switching map: points where argmin changes relative to baseline
        for step in range(PATH_STEPS):
            if argmin[step] != argmin0[step]:
                switching_rows.append((f"{d:.4f}", step,
                                       EDGE_LABELS[argmin0[step]],
                                       EDGE_LABELS[argmin[step]],
                                       f"{min0[step]:+.6f}",
                                       f"{min_m[step]:+.6f}"))

        # Pointwise margins (first and last only, to keep file size sane)
        if k == 0 or k == len(delta_r_values) - 1:
            for step in range(PATH_STEPS):
                pointwise_rows.append((f"{d:.4f}", step,
                                       f"{M[step, 0]:+.6f}",
                                       f"{M[step, 1]:+.6f}",
                                       f"{M[step, 2]:+.6f}",
                                       EDGE_LABELS[argmin[step]],
                                       f"{min_m[step]:+.6f}"))

        if (k + 1) % 10 == 0 or (k + 1) == len(delta_r_values):
            print(f"  progress: {k+1}/{len(delta_r_values)}", flush=True)

    # --- CSV 1: pointwise_edge_margins (first + last delta_r only) ---
    with open(results_dir / "pointwise_edge_margins.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "step", "margin_V0V1", "margin_V1V2",
                    "margin_V2V0", "active_edge", "min_margin"])
        for r in pointwise_rows:
            w.writerow(r)

    # --- CSV 2: active_edge_distribution ---
    with open(results_dir / "active_edge_distribution.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "count_V0V1", "count_V1V2", "count_V2V0"])
        for r in active_edge_rows:
            w.writerow(r)

    # --- CSV 3: mean_margin_contributions ---
    with open(results_dir / "mean_margin_contributions.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "contrib_V0V1", "contrib_V1V2", "contrib_V2V0",
                    "mean_margin_check"])
        for r in contribution_rows:
            w.writerow(r)

    # --- CSV 4: edge_switching_map ---
    with open(results_dir / "edge_switching_map.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "step", "edge_at_0", "edge_at_delta",
                    "min_at_0", "min_at_delta"])
        for r in switching_rows:
            w.writerow(r)

    # --- summary.json ---
    final_contrib = contribution_rows[-1] if contribution_rows else None
    summary = {
        "n_delta_r": len(delta_r_values),
        "path_steps": PATH_STEPS,
        "baseline_mean_margin": mean0,
        "final_delta_r": float(delta_r_values[-1]),
        "final_mean_margin": float(contribution_rows[-1][4]) if contribution_rows else None,
        "total_change": float(contribution_rows[-1][4]) - mean0 if contribution_rows else None,
        "final_contributions_m": {
            "V0-V1": float(contribution_rows[-1][1]) if contribution_rows else None,
            "V1-V2": float(contribution_rows[-1][2]) if contribution_rows else None,
            "V2-V0": float(contribution_rows[-1][3]) if contribution_rows else None,
        },
        "switching_events_total": len(switching_rows),
        "switching_events_first_delta_nonzero": len(set(
            r[0] for r in switching_rows)),
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: contribution vs delta_r ---
    valid = [r for r in contribution_rows]
    if valid:
        ds = np.array([float(r[0]) for r in valid])
        c0 = np.array([float(r[1]) for r in valid])
        c1 = np.array([float(r[2]) for r in valid])
        c2 = np.array([float(r[3]) for r in valid])
        total = np.array([float(r[4]) - mean0 for r in valid])

        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(ds, c0 * 1000, label="V0-V1 contribution", color="navy")
        ax.plot(ds, c1 * 1000, label="V1-V2 contribution", color="darkgreen")
        ax.plot(ds, c2 * 1000, label="V2-V0 contribution", color="crimson")
        ax.plot(ds, total * 1000, label="total delta mean", color="black",
                linewidth=2, linestyle="--")
        ax.axhline(0, color="black", linewidth=0.6, linestyle=":")
        ax.set_xlabel("delta_r (m)")
        ax.set_ylabel("contribution to delta mean_margin (mm)")
        ax.set_title("exp_028 — per-edge contribution to mean_margin change")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "contribution_bar.png", dpi=120)
        plt.close(fig)

    # --- Plot 2: switching map ---
    if switching_rows:
        # Count switching events per delta_r
        sw_per_delta = {}
        for r in switching_rows:
            d = float(r[0])
            sw_per_delta[d] = sw_per_delta.get(d, 0) + 1
        ds_sw = np.array(sorted(sw_per_delta.keys()))
        counts_sw = np.array([sw_per_delta[d] for d in ds_sw])

        fig, ax = plt.subplots(figsize=(10, 4))
        ax.bar(ds_sw, counts_sw, width=0.003, color="purple")
        ax.set_xlabel("delta_r (m)")
        ax.set_ylabel("points where argmin changes vs baseline")
        ax.set_title("exp_028 — active-edge switching count vs delta_r")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(results_dir / "switching_map.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_028 completed.", flush=True)
    print(f"  baseline mean_margin: {mean0:.6f} m", flush=True)
    if contribution_rows:
        print(f"  final mean_margin: {contribution_rows[-1][4]} m", flush=True)
        print(f"  final contributions (mm):", flush=True)
        print(f"    V0-V1: {float(contribution_rows[-1][1])*1000:+.3f}", flush=True)
        print(f"    V1-V2: {float(contribution_rows[-1][2])*1000:+.3f}", flush=True)
        print(f"    V2-V0: {float(contribution_rows[-1][3])*1000:+.3f}", flush=True)
    print(f"  switching events total: {len(switching_rows)}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
