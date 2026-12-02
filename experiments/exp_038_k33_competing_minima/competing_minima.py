"""
exp_038 — K-3.3 competing-minima crossover
delta_alpha: 0.057 to 0.058 m, step 0.0001 (11 values)
Path resolution: 1600 points
For each alpha, compute:
  M_A = margin at phi=270.0 deg
  M_B = margin at phi=150.075 deg
  delta_M = M_A - M_B
  edge at each location
Outputs:
  results/competing_minima.csv
  results/crossover_analysis.csv
  results/summary.json
  results/crossover_plot.png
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
    """Compute all edge margins at a specific phi (continuous, not grid)."""
    phi_rad = np.deg2rad(phi_deg)
    com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(phi_rad), np.sin(phi_rad)])
    return all_edge_margins(com_k, contacts)


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()
    delta_alphas = np.round(np.arange(0.057, 0.058 + 1e-9, 0.0001), 5)

    print(f"exp_038: {len(delta_alphas)} alphas, continuous phi at A={PHI_A}, B={PHI_B}",
          flush=True)

    rows = []
    for k, da in enumerate(delta_alphas):
        rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
        rover = apply_lateral_offset(rover, delta_alpha=float(da), contact_index=0)
        contacts = rover["contact_points"]

        # Margins at A and B (continuous phi, not grid)
        m_A_all = margins_at_phi(contacts, com_xy, PHI_A)
        m_B_all = margins_at_phi(contacts, com_xy, PHI_B)

        # Min at each location (over the three edges)
        min_A = min(m_A_all.values())
        min_B = min(m_B_all.values())
        edge_A = min(m_A_all, key=m_A_all.get)
        edge_B = min(m_B_all, key=m_B_all.get)
        edge_A_label = f"{edge_A[0]}-{edge_A[1]}"
        edge_B_label = f"{edge_B[0]}-{edge_B[1]}"

        delta_M = min_A - min_B

        rows.append({
            "delta_alpha": float(da),
            "M_A": min_A,
            "M_B": min_B,
            "delta_M": delta_M,
            "edge_A": edge_A_label,
            "edge_B": edge_B_label,
            "M_A_edges": {k: v for k, v in m_A_all.items()},
            "M_B_edges": {k: v for k, v in m_B_all.items()},
        })

        if (k + 1) % 2 == 0 or (k + 1) == len(delta_alphas):
            print(f"  progress: {k+1}/{len(delta_alphas)}  alpha={da:.5f}  "
                  f"M_A={min_A:.9f}  M_B={min_B:.9f}  dM={delta_M:+.6e}", flush=True)

    # --- CSV 1: competing_minima ---
    with open(results_dir / "competing_minima.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "M_A", "M_B", "delta_M",
                    "edge_A", "edge_B"])
        for r in rows:
            w.writerow([f"{r['delta_alpha']:.5f}",
                        f"{r['M_A']:+.9f}",
                        f"{r['M_B']:+.9f}",
                        f"{r['delta_M']:+.6e}",
                        r["edge_A"], r["edge_B"]])

    # --- Find crossover point where delta_M changes sign ---
    crossover_idx = None
    for i in range(len(rows) - 1):
        if rows[i]["delta_M"] > 0 and rows[i+1]["delta_M"] <= 0:
            crossover_idx = i
            break
        if rows[i]["delta_M"] <= 0 and rows[i+1]["delta_M"] > 0:
            crossover_idx = i
            break

    # Interpolate crossover alpha
    crossover_alpha = None
    if crossover_idx is not None:
        r1 = rows[crossover_idx]
        r2 = rows[crossover_idx + 1]
        # Linear interpolation: find alpha where delta_M = 0
        if r2["delta_M"] != r1["delta_M"]:
            frac = -r1["delta_M"] / (r2["delta_M"] - r1["delta_M"])
            crossover_alpha = r1["delta_alpha"] + frac * (r2["delta_alpha"] - r1["delta_alpha"])

    # --- CSV 2: crossover_analysis ---
    with open(results_dir / "crossover_analysis.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["metric", "value"])
        w.writerow(["crossover_found", str(crossover_idx is not None)])
        w.writerow(["crossover_alpha_m", f"{crossover_alpha:.6f}" if crossover_alpha else ""])
        w.writerow(["delta_M_at_start", f"{rows[0]['delta_M']:+.6e}"])
        w.writerow(["delta_M_at_end", f"{rows[-1]['delta_M']:+.6e}"])
        w.writerow(["alpha_start", f"{delta_alphas[0]:.5f}"])
        w.writerow(["alpha_end", f"{delta_alphas[-1]:.5f}"])

    # --- Summary ---
    summary = {
        "delta_r_base": DELTA_R_BASE,
        "phi_A": PHI_A,
        "phi_B": PHI_B,
        "n_alphas": len(delta_alphas),
        "alpha_range": [float(delta_alphas[0]), float(delta_alphas[-1])],
        "M_A_range": [float(min(r["M_A"] for r in rows)),
                       float(max(r["M_A"] for r in rows))],
        "M_B_range": [float(min(r["M_B"] for r in rows)),
                       float(max(r["M_B"] for r in rows))],
        "delta_M_range": [float(min(r["delta_M"] for r in rows)),
                           float(max(r["delta_M"] for r in rows))],
        "crossover_found": crossover_idx is not None,
        "crossover_alpha_m": float(crossover_alpha) if crossover_alpha else None,
        "edges_at_A": sorted(set(r["edge_A"] for r in rows)),
        "edges_at_B": sorted(set(r["edge_B"] for r in rows)),
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: M_A, M_B, delta_M vs alpha ---
    ds = np.array([r["delta_alpha"] for r in rows])
    M_A = np.array([r["M_A"] for r in rows])
    M_B = np.array([r["M_B"] for r in rows])
    dM = np.array([r["delta_M"] for r in rows])

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
    ax1.plot(ds, M_A * 1000, marker="o", label=f"M_A (phi={PHI_A}°)", color="navy")
    ax1.plot(ds, M_B * 1000, marker="s", label=f"M_B (phi={PHI_B}°)", color="crimson")
    ax1.set_ylabel("margin at location (mm)")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8)
    ax1.set_title("exp_038 — competing minima: M_A vs M_B")

    ax2.plot(ds, dM * 1000, marker="d", color="darkgreen")
    ax2.axhline(0, color="black", linewidth=0.8, linestyle=":")
    if crossover_alpha:
        ax2.axvline(crossover_alpha, color="red", linestyle="--",
                    label=f"crossover at {crossover_alpha:.5f} m")
        ax2.legend(fontsize=8)
    ax2.set_xlabel("delta_alpha (m)")
    ax2.set_ylabel("delta_M = M_A - M_B (mm)")
    ax2.set_title("exp_038 — crossover of competing minima")
    ax2.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(results_dir / "crossover_plot.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_038 completed.", flush=True)
    print(f"  M_A range: {summary['M_A_range']}", flush=True)
    print(f"  M_B range: {summary['M_B_range']}", flush=True)
    print(f"  delta_M range: {summary['delta_M_range']}", flush=True)
    print(f"  edges at A: {summary['edges_at_A']}", flush=True)
    print(f"  edges at B: {summary['edges_at_B']}", flush=True)
    if crossover_alpha:
        print(f"  CROSSOVER at delta_alpha = {crossover_alpha:.6f} m", flush=True)
    else:
        print("  no crossover found in the range", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
