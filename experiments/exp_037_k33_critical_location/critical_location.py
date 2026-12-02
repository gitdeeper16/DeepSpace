"""
exp_037 — K-3.3 critical-location transition refinement
delta_alpha: 0.057 to 0.058 m, step 0.0001 (11 values)
Path resolution: 1600 points
Records: global min, phi, limiting edge, second-lowest, gap, validity
Outputs:
  results/critical_transition.csv
  results/local_minima.csv
  results/summary.json
  results/global_min_phi_zoom.png
  results/margin_profiles_zoom.png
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
PATH_STEPS = 1600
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
    delta_alphas = np.round(np.arange(0.057, 0.058 + 1e-9, 0.0001), 5)

    print(f"exp_037: {len(delta_alphas)} alphas x {PATH_STEPS} path points",
          flush=True)

    summary_rows = []
    profile_data = {}

    for k, da in enumerate(delta_alphas):
        rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
        rover = apply_lateral_offset(rover, delta_alpha=float(da), contact_index=0)
        contacts = rover["contact_points"]

        # Compute margins for all path points
        all_m = {lab: np.empty(PATH_STEPS) for lab in EDGE_LABELS}
        phis = np.empty(PATH_STEPS)
        for step in range(PATH_STEPS):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = all_edge_margins(com_k, contacts)
            phis[step] = step * 360.0 / PATH_STEPS
            for i, lab in enumerate(EDGE_LABELS):
                all_m[lab][step] = m[EDGES[i]]

        M = np.column_stack([all_m[lab] for lab in EDGE_LABELS])
        argmin_idx = np.argmin(M, axis=1)
        min_vals = M[np.arange(PATH_STEPS), argmin_idx]

        # Global minimum
        gm_step = int(np.argmin(min_vals))
        gm_value = float(min_vals[gm_step])
        gm_edge = EDGE_LABELS[argmin_idx[gm_step]]
        gm_phi = float(phis[gm_step])

        # Second-lowest margin AT THE GLOBAL-MIN STEP
        step_m = M[gm_step]
        sorted_idx = np.argsort(step_m)
        second_val = float(step_m[sorted_idx[1]])
        second_edge = EDGE_LABELS[sorted_idx[1]]
        gap = second_val - gm_value

        summary_rows.append((f"{da:.5f}", f"{gm_value:+.9f}", f"{gm_phi:.4f}",
                             gm_edge, f"{second_val:+.9f}", second_edge,
                             f"{gap:.6e}", gm_step))

        # Store profile for plotting (only at boundary alphas to keep plot legible)
        if k == 0 or k == len(delta_alphas) - 1 or abs(da - 0.0575) < 1e-9:
            profile_data[round(float(da), 5)] = {
                "phi": phis.copy(),
                "m_V0V1": all_m["V0-V1"].copy(),
                "m_V1V2": all_m["V1-V2"].copy(),
                "m_V2V0": all_m["V2-V0"].copy(),
                "gm_phi": gm_phi,
                "gm_value": gm_value,
                "gm_edge": gm_edge,
            }

        if (k + 1) % 2 == 0 or (k + 1) == len(delta_alphas):
            print(f"  progress: {k+1}/{len(delta_alphas)}  "
                  f"alpha={da:.5f}  min={gm_value:.9f}  phi={gm_phi:.2f}  "
                  f"edge={gm_edge}", flush=True)

    # --- CSV 1: critical_transition ---
    with open(results_dir / "critical_transition.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "global_min", "global_min_phi_deg",
                    "global_min_edge", "second_lowest", "second_lowest_edge",
                    "gap", "global_min_step"])
        for r in summary_rows:
            w.writerow(r)

    # --- CSV 2: local_minima (only the first and last alphas, all local minima)
    with open(results_dir / "local_minima.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "phi_deg", "margin", "edge",
                    "is_global_min"])
        for k, da in enumerate([delta_alphas[0], delta_alphas[-1]]):
            rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
            rover = apply_lateral_offset(rover, delta_alpha=float(da), contact_index=0)
            contacts = rover["contact_points"]
            all_m = {lab: np.empty(PATH_STEPS) for lab in EDGE_LABELS}
            phis = np.empty(PATH_STEPS)
            for step in range(PATH_STEPS):
                t = 2.0 * np.pi * step / PATH_STEPS
                com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
                m = all_edge_margins(com_k, contacts)
                phis[step] = step * 360.0 / PATH_STEPS
                for i, lab in enumerate(EDGE_LABELS):
                    all_m[lab][step] = m[EDGES[i]]
            M = np.column_stack([all_m[lab] for lab in EDGE_LABELS])
            min_vals = np.min(M, axis=1)
            # Detect local minima over phi (circular)
            for step in range(PATH_STEPS):
                prev = min_vals[(step - 1) % PATH_STEPS]
                cur = min_vals[step]
                nxt = min_vals[(step + 1) % PATH_STEPS]
                if cur <= prev and cur <= nxt:
                    # it's a local min
                    j = int(np.argmin(M[step]))
                    w.writerow([f"{da:.5f}", f"{phis[step]:.4f}",
                                f"{cur:.9f}", EDGE_LABELS[j],
                                "yes" if abs(cur - np.min(min_vals)) < 1e-12 else "no"])

    # --- Summary ---
    gm_vals = [float(r[1]) for r in summary_rows]
    gm_phis = [float(r[2]) for r in summary_rows]
    gm_edges = [r[3] for r in summary_rows]

    phi_jumps = [gm_phis[i+1] - gm_phis[i] for i in range(len(gm_phis)-1)]
    summary = {
        "delta_r_base": DELTA_R_BASE,
        "path_steps": PATH_STEPS,
        "n_alphas": len(delta_alphas),
        "delta_alpha_range": [float(delta_alphas[0]), float(delta_alphas[-1])],
        "global_min_range": [min(gm_vals), max(gm_vals)],
        "global_min_phi_range": [min(gm_phis), max(gm_phis)],
        "global_min_edges": sorted(set(gm_edges)),
        "max_phi_jump": max(abs(x) for x in phi_jumps) if phi_jumps else 0.0,
        "phi_jumps": [float(x) for x in phi_jumps],
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: global_min and phi vs alpha ---
    ds = np.array([float(r[0]) for r in summary_rows])
    gmv = np.array(gm_vals)
    fig, ax1 = plt.subplots(figsize=(10, 4.5))
    ax1.plot(ds, gmv * 1000, marker="o", color="navy", label="global min")
    ax1.set_xlabel("delta_alpha (m)")
    ax1.set_ylabel("global min margin (mm)", color="navy")
    ax1.tick_params(axis='y', labelcolor="navy")
    ax1.grid(True, alpha=0.3)

    ax2 = ax1.twinx()
    ax2.plot(ds, gm_phis, marker="s", linestyle="--", color="darkgreen")
    ax2.set_ylabel("phi of global min (deg)", color="darkgreen")
    ax2.tick_params(axis='y', labelcolor="darkgreen")
    for i, da in enumerate(ds):
        ax2.annotate(gm_edges[i], (da, gm_phis[i]),
                     textcoords="offset points", xytext=(6, 4), fontsize=7)
    ax1.set_title("exp_037 — global min and phi near alpha=0.0575")
    fig.tight_layout()
    fig.savefig(results_dir / "global_min_phi_zoom.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: margin profiles for selected alphas ---
    if profile_data:
        keys = sorted(profile_data.keys())
        n_k = len(keys)
        fig, axes = plt.subplots(1, n_k, figsize=(5 * n_k, 4.5), sharey=True)
        if n_k == 1:
            axes = [axes]
        for ax, key in zip(axes, keys):
            d = profile_data[key]
            ax.plot(d["phi"], d["m_V0V1"], label="V0-V1", color="navy", linewidth=0.8)
            ax.plot(d["phi"], d["m_V1V2"], label="V1-V2", color="darkgreen", linewidth=0.8)
            ax.plot(d["phi"], d["m_V2V0"], label="V2-V0", color="crimson", linewidth=0.8)
            ax.axvline(d["gm_phi"], color="black", linestyle=":",
                       label=f"global min at {d['gm_phi']:.1f}°")
            ax.set_xlabel("phi (deg)")
            ax.set_ylabel("margin (m)")
            ax.set_title(f"alpha={key:.5f} m")
            ax.grid(True, alpha=0.3)
            ax.legend(fontsize=7)
        fig.suptitle("exp_037 — margin profiles near the transition")
        fig.tight_layout()
        fig.savefig(results_dir / "margin_profiles_zoom.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_037 completed.", flush=True)
    print(f"  global_min range: {summary['global_min_range']}", flush=True)
    print(f"  global_min_phi range: {summary['global_min_phi_range']}", flush=True)
    print(f"  global_min_edges: {summary['global_min_edges']}", flush=True)
    print(f"  max_phi_jump: {summary['max_phi_jump']:.2f} deg", flush=True)
    print(f"  phi jumps: {[f'{x:.2f}' for x in summary['phi_jumps']]}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
