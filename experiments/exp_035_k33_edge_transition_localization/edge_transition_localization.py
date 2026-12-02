"""
exp_035 — K-3.3 limiting-edge transition localization
delta_alpha: 0.045 to 0.070 m, step 0.001 (26 values)
For each step on the path (200 points), record the limiting edge and the
margins of all three edges. Identify:
  - first alpha where V1-V2 appears as argmin at any path point
  - first alpha where V1-V2 becomes dominant
  - exact path points of edge switches
  - margin gap at switch points (for tie detection)
Outputs:
  results/edge_transition_localization.csv
  results/switch_positions.csv
  results/summary.json
  results/min_margin_zoom.png
  results/first_v1v2_appearance.png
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
    delta_alphas = np.round(np.arange(0.045, 0.070 + 1e-9, 0.001), 4)

    print(f"exp_035: {len(delta_alphas)} alphas x {PATH_STEPS} path points",
          flush=True)

    # Per-alpha summary rows
    summary_rows = []
    # Per-path-point rows (first few alphas + last, to keep file size sane)
    detail_rows = []
    # Records of first V1-V2 appearance and first dominance
    first_v1v2_appearance = None
    first_v1v2_dominant = None

    for k, da in enumerate(delta_alphas):
        rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
        rover = apply_lateral_offset(rover, delta_alpha=float(da), contact_index=0)
        contacts = rover["contact_points"]

        margins = np.empty((PATH_STEPS, 3))
        argmin_edges = []
        for step in range(PATH_STEPS):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = all_edge_margins(com_k, contacts)
            for i, lab in enumerate(EDGES):
                margins[step, i] = m[lab]
            j = int(np.argmin(margins[step]))
            argmin_edges.append(EDGE_LABELS[j])

        min_arr = np.min(margins, axis=1)
        s_min = float(np.min(min_arr))
        s_mean = float(np.mean(min_arr))
        count_v0v1 = argmin_edges.count("V0-V1")
        count_v1v2 = argmin_edges.count("V1-V2")
        count_v2v0 = argmin_edges.count("V2-V0")
        dominant = max([("V0-V1", count_v0v1),
                        ("V1-V2", count_v1v2),
                        ("V2-V0", count_v2v0)],
                       key=lambda x: x[1])[0]

        summary_rows.append((f"{da:.4f}", f"{s_min:+.6f}", f"{s_mean:+.6f}",
                             count_v0v1, count_v1v2, count_v2v0, dominant))

        # First V1-V2 appearance (any path point)
        if first_v1v2_appearance is None and count_v1v2 > 0:
            # find first path step where V1-V2 is argmin
            for step, edge in enumerate(argmin_edges):
                if edge == "V1-V2":
                    first_v1v2_appearance = {
                        "delta_alpha": float(da),
                        "step": step,
                        "phi_deg": step * 360.0 / PATH_STEPS,
                        "min_margin": float(min_arr[step]),
                    }
                    break

        # First alpha where V1-V2 is dominant (majority of path points)
        if first_v1v2_dominant is None and count_v1v2 > PATH_STEPS / 2:
            first_v1v2_dominant = {"delta_alpha": float(da),
                                   "count": count_v1v2}

        # Detail rows: for the first 3 alphas, the alpha of first appearance,
        # and the last alpha, record per-step data
        keep_detail = (k < 3) or (k == len(delta_alphas) - 1)
        if first_v1v2_appearance and abs(da - first_v1v2_appearance["delta_alpha"]) < 1e-9:
            keep_detail = True
        if keep_detail:
            for step in range(PATH_STEPS):
                detail_rows.append((
                    f"{da:.4f}", step,
                    f"{step * 360.0 / PATH_STEPS:.2f}",
                    f"{margins[step, 0]:+.6f}",
                    f"{margins[step, 1]:+.6f}",
                    f"{margins[step, 2]:+.6f}",
                    argmin_edges[step],
                    f"{min_arr[step]:+.6f}"))

        if (k + 1) % 5 == 0 or (k + 1) == len(delta_alphas):
            print(f"  progress: {k+1}/{len(delta_alphas)}  "
                  f"alpha={da:.4f}  v1v2_count={count_v1v2}", flush=True)

    # --- CSV 1: edge_transition_localization ---
    with open(results_dir / "edge_transition_localization.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "min_margin", "mean_margin",
                    "count_V0V1", "count_V1V2", "count_V2V0", "dominant"])
        for r in summary_rows:
            w.writerow(r)

    # --- CSV 2: switch_positions (detail rows) ---
    with open(results_dir / "switch_positions.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "step", "phi_deg",
                    "margin_V0V1", "margin_V1V2", "margin_V2V0",
                    "argmin", "min_margin"])
        for r in detail_rows:
            w.writerow(r)

    # --- Summary ---
    summary = {
        "delta_r_base": DELTA_R_BASE,
        "n_alphas": len(delta_alphas),
        "path_steps": PATH_STEPS,
        "first_v1v2_appearance": first_v1v2_appearance,
        "first_v1v2_dominant": first_v1v2_dominant,
        "min_margin_at_alpha_first": float(summary_rows[0][1]) if summary_rows else None,
        "min_margin_at_alpha_last": float(summary_rows[-1][1]) if summary_rows else None,
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: min_margin zoom with V1-V2 count overlay ---
    ds = np.array([float(r[0]) for r in summary_rows])
    mins = np.array([float(r[1]) for r in summary_rows])
    counts_v1v2 = np.array([r[4] for r in summary_rows])
    fig, ax1 = plt.subplots(figsize=(10, 4.5))
    ax1.plot(ds, mins * 1000, marker="o", label="min_margin", color="navy")
    if first_v1v2_appearance:
        ax1.axvline(first_v1v2_appearance["delta_alpha"], color="red", linestyle=":",
                    label=f"first V1-V2 at alpha={first_v1v2_appearance['delta_alpha']:.3f} m")
    ax1.set_xlabel("delta_alpha (m)")
    ax1.set_ylabel("min_margin (mm)", color="navy")
    ax1.tick_params(axis='y', labelcolor="navy")
    ax1.grid(True, alpha=0.3)

    ax2 = ax1.twinx()
    ax2.bar(ds, counts_v1v2, width=0.0006, alpha=0.3, color="darkgreen",
            label="V1-V2 count (argmin)")
    ax2.set_ylabel("V1-V2 count (out of 200)", color="darkgreen")
    ax2.tick_params(axis='y', labelcolor="darkgreen")

    ax1.set_title("exp_035 — min_margin and V1-V2 appearance near the transition")
    fig.tight_layout()
    fig.savefig(results_dir / "min_margin_zoom.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: first V1-V2 appearance detail ---
    if first_v1v2_appearance:
        da_fa = first_v1v2_appearance["delta_alpha"]
        step_fa = first_v1v2_appearance["step"]
        phi_fa = first_v1v2_appearance["phi_deg"]
        # Recompute for that alpha to get all margins
        rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
        rover = apply_lateral_offset(rover, delta_alpha=da_fa, contact_index=0)
        contacts = rover["contact_points"]
        phis = []
        m_v0v1 = []
        m_v1v2 = []
        m_v2v0 = []
        for step in range(PATH_STEPS):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = all_edge_margins(com_k, contacts)
            phis.append(step * 360.0 / PATH_STEPS)
            m_v0v1.append(m[("V0","V1")])
            m_v1v2.append(m[("V1","V2")])
            m_v2v0.append(m[("V2","V0")])
        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(phis, m_v0v1, label="margin V0-V1", color="navy")
        ax.plot(phis, m_v1v2, label="margin V1-V2", color="darkgreen")
        ax.plot(phis, m_v2v0, label="margin V2-V0", color="crimson")
        ax.axvline(phi_fa, color="black", linestyle=":", label=f"phi={phi_fa:.1f}°")
        ax.set_xlabel("phi (deg)")
        ax.set_ylabel("margin (m)")
        ax.set_title(f"exp_035 — margins at first V1-V2 appearance (alpha={da_fa:.3f} m)")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "first_v1v2_appearance.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_035 completed.", flush=True)
    print(f"  min_margin: {summary['min_margin_at_alpha_first']:.6f} -> "
          f"{summary['min_margin_at_alpha_last']:.6f} m", flush=True)
    if first_v1v2_appearance:
        print(f"  first V1-V2 appearance: alpha={first_v1v2_appearance['delta_alpha']:.4f} m, "
              f"step={first_v1v2_appearance['step']}, "
              f"phi={first_v1v2_appearance['phi_deg']:.2f} deg, "
              f"min={first_v1v2_appearance['min_margin']:.6f} m", flush=True)
    else:
        print("  V1-V2 never appeared as argmin", flush=True)
    if first_v1v2_dominant:
        print(f"  first V1-V2 dominance: alpha={first_v1v2_dominant['delta_alpha']:.4f} m "
              f"(count={first_v1v2_dominant['count']})", flush=True)
    else:
        print("  V1-V2 never became dominant", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
