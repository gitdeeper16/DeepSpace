"""
exp_039 — K-3.3 crossover verification
High-resolution check of the crossover point found in exp_038 (0.057735 m).
delta_alpha: 0.05770 to 0.05777, step 0.00001 (8 values).
For each alpha:
  - M_A = margin at phi = 270 deg
  - M_B = margin at phi = 150.075 deg
  - delta_M = M_A - M_B (signed)
  - global min (over full path at 1600 points) and its edge
  - check: is global min == min(M_A, M_B)?
Outputs:
  results/crossover_verification.csv
  results/summary.json
  results/crossover_zoom.png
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
PHI_A = 270.0
PHI_B = 150.075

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


def margins_at_phi(contacts, com_xy, phi_deg):
    phi_rad = np.deg2rad(phi_deg)
    com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(phi_rad), np.sin(phi_rad)])
    return all_edge_margins(com_k, contacts)


def global_min_over_path(contacts, com_xy):
    """Full path at PATH_STEPS, return global min and its edge and phi."""
    best_val = +1e9
    best_phi = None
    best_edge = None
    for step in range(PATH_STEPS):
        t = 2.0 * np.pi * step / PATH_STEPS
        com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
        m = all_edge_margins(com_k, contacts)
        lim = min(m, key=m.get)
        if m[lim] < best_val:
            best_val = m[lim]
            best_phi = step * 360.0 / PATH_STEPS
            best_edge = lim
    return float(best_val), float(best_phi), f"{best_edge[0]}-{best_edge[1]}"


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()
    delta_alphas = np.round(np.arange(0.05770, 0.05777 + 1e-9, 0.00001), 5)

    print(f"exp_039: {len(delta_alphas)} alphas around the crossover 0.057735",
          flush=True)

    rows = []
    for k, da in enumerate(delta_alphas):
        rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
        rover = apply_lateral_offset(rover, delta_alpha=float(da), contact_index=0)
        contacts = rover["contact_points"]

        m_A = margins_at_phi(contacts, com_xy, PHI_A)
        m_B = margins_at_phi(contacts, com_xy, PHI_B)
        min_A = min(m_A.values())
        min_B = min(m_B.values())
        delta_M = min_A - min_B

        # Global min over full path
        gm_val, gm_phi, gm_edge = global_min_over_path(contacts, com_xy)
        min_of_two = min(min_A, min_B)
        consistency = abs(gm_val - min_of_two) < 1e-9

        rows.append({
            "delta_alpha": float(da),
            "M_A": min_A,
            "M_B": min_B,
            "delta_M": delta_M,
            "global_min": gm_val,
            "global_phi": gm_phi,
            "global_edge": gm_edge,
            "consistency": consistency,
        })

        print(f"  alpha={da:.5f}  M_A={min_A:.9f}  M_B={min_B:.9f}  "
              f"dM={delta_M:+.3e}  GM={gm_val:.9f}  edge={gm_edge}  "
              f"consistent={consistency}", flush=True)

    # --- CSV ---
    with open(results_dir / "crossover_verification.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "M_A", "M_B", "delta_M",
                    "global_min", "global_phi", "global_edge", "consistent"])
        for r in rows:
            w.writerow([f"{r['delta_alpha']:.5f}",
                        f"{r['M_A']:+.9f}", f"{r['M_B']:+.9f}",
                        f"{r['delta_M']:+.6e}",
                        f"{r['global_min']:+.9f}",
                        f"{r['global_phi']:.4f}", r["global_edge"],
                        "yes" if r["consistency"] else "no"])

    # --- Crossover sign change ---
    crossover_alpha = None
    for i in range(len(rows) - 1):
        if rows[i]["delta_M"] * rows[i+1]["delta_M"] < 0:
            r1, r2 = rows[i], rows[i+1]
            frac = -r1["delta_M"] / (r2["delta_M"] - r1["delta_M"])
            crossover_alpha = r1["delta_alpha"] + frac * (r2["delta_alpha"] - r1["delta_alpha"])
            break

    # --- Summary ---
    summary = {
        "n_alphas": len(delta_alphas),
        "alpha_range": [float(delta_alphas[0]), float(delta_alphas[-1])],
        "expected_crossover": 0.057735,
        "measured_crossover": float(crossover_alpha) if crossover_alpha else None,
        "crossover_diff": float(abs(crossover_alpha - 0.057735)) if crossover_alpha else None,
        "delta_M_signs": ["+" if r["delta_M"] > 0 else "-" for r in rows],
        "all_consistent": all(r["consistency"] for r in rows),
        "global_edges_observed": sorted(set(r["global_edge"] for r in rows)),
        "M_A_range": [float(min(r["M_A"] for r in rows)),
                       float(max(r["M_A"] for r in rows))],
        "M_B_range": [float(min(r["M_B"] for r in rows)),
                       float(max(r["M_B"] for r in rows))],
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot ---
    ds = np.array([r["delta_alpha"] for r in rows])
    dM = np.array([r["delta_M"] for r in rows])
    M_A = np.array([r["M_A"] for r in rows])
    M_B = np.array([r["M_B"] for r in rows])

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
    ax1.plot(ds, M_A * 1000, marker="o", label=f"M_A (phi={PHI_A}°)", color="navy")
    ax1.plot(ds, M_B * 1000, marker="s", label=f"M_B (phi={PHI_B}°)", color="crimson")
    if crossover_alpha:
        ax1.axvline(crossover_alpha, color="red", linestyle="--",
                    label=f"crossover at {crossover_alpha:.6f} m")
    ax1.set_ylabel("margin at location (mm)")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8)
    ax1.set_title("exp_039 — crossover verification")

    ax2.plot(ds, dM * 1e6, marker="d", color="darkgreen")
    ax2.axhline(0, color="black", linewidth=0.8, linestyle=":")
    if crossover_alpha:
        ax2.axvline(crossover_alpha, color="red", linestyle="--")
    ax2.set_xlabel("delta_alpha (m)")
    ax2.set_ylabel("delta_M = M_A - M_B (×1e-6 m)")
    ax2.set_title("exp_039 — delta_M sign change")
    ax2.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(results_dir / "crossover_zoom.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_039 completed.", flush=True)
    print(f"  expected crossover: 0.057735 m", flush=True)
    if crossover_alpha:
        print(f"  measured crossover: {crossover_alpha:.6f} m", flush=True)
        print(f"  difference: {abs(crossover_alpha - 0.057735):.6e} m", flush=True)
    else:
        print("  no sign change in the range", flush=True)
    print(f"  all consistent (global min == min(M_A, M_B)): {summary['all_consistent']}",
          flush=True)
    print(f"  global edges observed: {summary['global_edges_observed']}", flush=True)
    print(f"  delta_M signs: {''.join(summary['delta_M_signs'])}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
