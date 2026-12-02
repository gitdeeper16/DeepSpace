"""
exp_036 — K-3.3 global-minimum attribution near the transition
delta_alpha: 0.055 to 0.061 m, step 0.001 (7 values)
For each alpha, find the global minimum over the path:
  - its phi position
  - which edge produces it
  - the second-lowest margin and its edge
  - the gap between them
Outputs:
  results/global_min_attribution.csv
  results/phi_shift_analysis.csv
  results/summary.json
  results/global_min_vs_alpha.png
  results/phi_of_global_min.png
  results/margin_profiles.png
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
    rover_p = {k: (v.copy() if hasattr(v, "copy") else v) for k, v in rover.items()}
    contacts = rover_p["contact_points"].copy()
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


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()
    delta_alphas = np.round(np.arange(0.055, 0.061 + 1e-9, 0.001), 4)

    print(f"exp_036: {len(delta_alphas)} alphas x {PATH_STEPS} path points",
          flush=True)

    attribution_rows = []
    phi_shift_rows = []
    profile_data = {}  # for plotting margin profiles

    for k, da in enumerate(delta_alphas):
        rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
        rover = apply_lateral_offset(rover, delta_alpha=float(da), contact_index=0)
        contacts = rover["contact_points"]

        # Compute all edge margins for all path points
        all_m = {lab: np.empty(PATH_STEPS) for lab in EDGE_LABELS}
        phis = np.empty(PATH_STEPS)
        for step in range(PATH_STEPS):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = all_edge_margins(com_k, contacts)
            phis[step] = step * 360.0 / PATH_STEPS
            for i, lab in enumerate(EDGE_LABELS):
                all_m[lab][step] = m[EDGES[i]]

        # For each path step, identify the argmin and its value
        # Matrix: (steps, 3)
        M = np.column_stack([all_m[lab] for lab in EDGE_LABELS])
        argmin_idx = np.argmin(M, axis=1)
        min_vals = M[np.arange(PATH_STEPS), argmin_idx]

        # Global min over the path
        global_min_step = int(np.argmin(min_vals))
        global_min_value = float(min_vals[global_min_step])
        global_min_edge = EDGE_LABELS[argmin_idx[global_min_step]]
        global_min_phi = float(phis[global_min_step])

        # Second-lowest margin (over all steps and edges, excluding the argmin at the global-min step)
        # But "second lowest" should be per-step: at the global-min step, what's the second-smallest edge?
        step_margins = M[global_min_step]
        sorted_vals = np.sort(step_margins)
        second_lowest_value = float(sorted_vals[1])
        second_lowest_edge = EDGE_LABELS[int(np.argsort(step_margins)[1])]
        gap = second_lowest_value - global_min_value

        attribution_rows.append((
            f"{da:.4f}",
            f"{global_min_value:+.6f}",
            f"{global_min_phi:.2f}",
            global_min_edge,
            f"{second_lowest_value:+.6f}",
            second_lowest_edge,
            f"{gap:.6e}",
            f"{global_min_step}",
        ))

        phi_shift_rows.append((f"{da:.4f}", f"{global_min_phi:.4f}",
                               global_min_edge, f"{global_min_value:.6f}"))

        profile_data[da] = {"phi": phis.copy(),
                            "m_V0V1": all_m["V0-V1"].copy(),
                            "m_V1V2": all_m["V1-V2"].copy(),
                            "m_V2V0": all_m["V2-V0"].copy(),
                            "global_min_step": global_min_step,
                            "global_min_phi": global_min_phi,
                            "global_min_value": global_min_value}

        if (k + 1) % 2 == 0 or (k + 1) == len(delta_alphas):
            print(f"  progress: {k+1}/{len(delta_alphas)}", flush=True)

    # --- CSV 1: global_min_attribution ---
    with open(results_dir / "global_min_attribution.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "global_min_margin", "global_min_phi_deg",
                    "global_min_edge", "second_lowest_margin",
                    "second_lowest_edge", "gap", "global_min_step"])
        for r in attribution_rows:
            w.writerow(r)

    # --- CSV 2: phi_shift_analysis ---
    with open(results_dir / "phi_shift_analysis.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "global_min_phi_deg",
                    "global_min_edge", "global_min_margin"])
        for r in phi_shift_rows:
            w.writerow(r)

    # --- Summary ---
    gms = [float(r[1]) for r in attribution_rows]
    phis_gm = [float(r[2]) for r in attribution_rows]
    edges_gm = [r[3] for r in attribution_rows]
    gaps = [float(r[6]) for r in attribution_rows]

    phi_shifts = [abs(phis_gm[i] - phis_gm[0]) for i in range(len(phis_gm))]

    summary = {
        "delta_r_base": DELTA_R_BASE,
        "n_alphas": len(delta_alphas),
        "global_min_margin_range": [min(gms), max(gms)],
        "global_min_phi_range": [min(phis_gm), max(phis_gm)],
        "global_min_edges": sorted(set(edges_gm)),
        "gap_range": [min(gaps), max(gaps)],
        "phi_shift_max": max(phi_shifts),
        "phi_shift_mean": float(np.mean(phi_shifts)),
        "first_decrease_at": next(
            (float(r[0]) for r in attribution_rows
             if abs(float(r[1]) - gms[0]) > 1e-9), None),
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: global_min vs alpha ---
    ds = np.array([float(r[0]) for r in attribution_rows])
    gmv = np.array(gms)
    fig, ax1 = plt.subplots(figsize=(10, 4.5))
    ax1.plot(ds, gmv * 1000, marker="o", color="navy", label="global min margin")
    ax1.set_xlabel("delta_alpha (m)")
    ax1.set_ylabel("global min margin (mm)", color="navy")
    ax1.tick_params(axis='y', labelcolor="navy")
    ax1.grid(True, alpha=0.3)

    ax2 = ax1.twinx()
    ax2.plot(ds, phis_gm, marker="s", linestyle="--", color="darkgreen",
             label="phi of global min")
    ax2.set_ylabel("phi of global min (deg)", color="darkgreen")
    ax2.tick_params(axis='y', labelcolor="darkgreen")

    ax1.set_title("exp_036 — global min margin and its position vs alpha")
    fig.tight_layout()
    fig.savefig(results_dir / "global_min_vs_alpha.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: phi of global min ---
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(ds, phis_gm, marker="o", color="darkgreen")
    for i, da in enumerate(ds):
        ax.annotate(edges_gm[i], (da, phis_gm[i]),
                    textcoords="offset points", xytext=(6, 4), fontsize=7)
    ax.set_xlabel("delta_alpha (m)")
    ax.set_ylabel("phi of global min (deg)")
    ax.set_title("exp_036 — position of the global minimum on the path")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(results_dir / "phi_of_global_min.png", dpi=120)
    plt.close(fig)

    # --- Plot 3: margin profiles for first and last alpha ---
    if 0.055 in profile_data and 0.061 in profile_data:
        fig, axes = plt.subplots(1, 2, figsize=(14, 4.5), sharey=True)
        for ax, alpha_key in zip(axes, [0.055, 0.061]):
            d = profile_data[alpha_key]
            ax.plot(d["phi"], d["m_V0V1"], label="V0-V1", color="navy")
            ax.plot(d["phi"], d["m_V1V2"], label="V1-V2", color="darkgreen")
            ax.plot(d["phi"], d["m_V2V0"], label="V2-V0", color="crimson")
            ax.axvline(d["global_min_phi"], color="black", linestyle=":",
                       label=f"global min at phi={d['global_min_phi']:.1f}°")
            ax.set_xlabel("phi (deg)")
            ax.set_ylabel("margin (m)")
            ax.set_title(f"alpha = {alpha_key:.3f} m")
            ax.grid(True, alpha=0.3)
            ax.legend(fontsize=7)
        fig.suptitle("exp_036 — margin profiles before and after the transition")
        fig.tight_layout()
        fig.savefig(results_dir / "margin_profiles.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_036 completed.", flush=True)
    print(f"  global_min_margin range: {summary['global_min_margin_range']}",
          flush=True)
    print(f"  global_min_phi range: {summary['global_min_phi_range']}", flush=True)
    print(f"  global_min_edges: {summary['global_min_edges']}", flush=True)
    print(f"  gap range: {summary['gap_range']}", flush=True)
    print(f"  phi_shift_max: {summary['phi_shift_max']:.2f} deg", flush=True)
    print(f"  first_decrease at: {summary['first_decrease_at']} m", flush=True)
    for r in attribution_rows:
        print(f"    alpha={r[0]}  min={r[1]}  phi={r[2]}  edge={r[3]}  "
              f"gap={r[6]}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
