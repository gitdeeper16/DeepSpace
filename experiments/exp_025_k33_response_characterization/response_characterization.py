"""
exp_025 — K-3.3 radial response characterization up to the validity boundary
delta_r from 0.00 to 0.34307 m, step 0.005.
For each delta_r: min/mean margin, per-edge min margin, distance to boundary.
Outputs:
  results/response_characterization.csv
  results/summary.txt
  results/margin_response.png
  results/per_edge_response.png
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

PATH_AMPLITUDE = 0.05
PATH_STEPS = 200
DELTA_R_CRIT = 0.34307


def polygon_metrics(contacts):
    pts = np.asarray(contacts, dtype=float)[:, :2]
    n = pts.shape[0]
    x, y = pts[:, 0], pts[:, 1]
    signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
    edges = [np.linalg.norm(pts[(i + 1) % n] - pts[i]) for i in range(n)]
    return float(signed_area), float(min(edges)), float(max(edges))


def is_geometrically_valid(contacts, base_radius=0.25):
    area, emin, emax = polygon_metrics(contacts)
    return area > 1e-9 and emin > 1e-6 and emax <= 3.0 * base_radius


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


def edge_margins(com_k, contacts):
    x, y = contacts[:, 0], contacts[:, 1]
    signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
    flip = 1.0 if signed_area > 0 else -1.0
    labels = [("V0", "V1"), ("V1", "V2"), ("V2", "V0")]
    out = {}
    for i in range(3):
        a = contacts[i]
        b = contacts[(i + 1) % 3]
        out[labels[i]] = flip * signed_distance(com_k, a, b)
    return out


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()

    delta_r_values = np.round(np.arange(0.0, DELTA_R_CRIT + 1e-9, 0.005), 4)
    print(f"exp_025: {len(delta_r_values)} delta_r values, up to {DELTA_R_CRIT:.5f} m",
          flush=True)

    rows = []
    for k, d in enumerate(delta_r_values):
        rover_p = apply_k33_radial(base_rover, delta_r=float(d), contact_index=0)
        contacts = rover_p["contact_points"]
        valid = is_geometrically_valid(contacts)

        if not valid:
            rows.append((f"{d:.4f}", "INVALID", "", "", "", "", "", ""))
            continue

        # Walk the path
        margins = np.empty(PATH_STEPS)
        per_edge = {("V0","V1"): [], ("V1","V2"): [], ("V2","V0"): []}
        for step in range(PATH_STEPS):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = edge_margins(com_k, contacts)
            margins[step] = min(m.values())
            for lab, val in m.items():
                per_edge[lab].append(val)

        min_global = float(np.min(margins))
        mean_global = float(np.mean(margins))
        min_v0v1 = float(np.min(per_edge[("V0","V1")]))
        min_v1v2 = float(np.min(per_edge[("V1","V2")]))
        min_v2v0 = float(np.min(per_edge[("V2","V0")]))
        dist_boundary = DELTA_R_CRIT - float(d)

        rows.append((f"{d:.4f}", "OK",
                     f"{min_global:+.6f}", f"{mean_global:+.6f}",
                     f"{min_v0v1:+.6f}", f"{min_v1v2:+.6f}", f"{min_v2v0:+.6f}",
                     f"{dist_boundary:.6f}"))

        if (k + 1) % 10 == 0 or (k + 1) == len(delta_r_values):
            print(f"  progress: {k+1}/{len(delta_r_values)}", flush=True)

    # --- CSV ---
    with open(results_dir / "response_characterization.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "status", "min_margin", "mean_margin",
                    "min_V0V1", "min_V1V2", "min_V2V0", "distance_to_boundary_m"])
        for r in rows:
            w.writerow(r)

    # --- Summary ---
    valid_rows = [r for r in rows if r[1] == "OK"]
    invalid_rows = [r for r in rows if r[1] == "INVALID"]

    lines = []
    lines.append("exp_025 — K-3.3 radial response characterization")
    lines.append(f"delta_r range: 0.0000 .. {DELTA_R_CRIT:.5f} m, step 0.005")
    lines.append(f"Valid: {len(valid_rows)}/{len(rows)}, Invalid: {len(invalid_rows)}")
    lines.append("")
    if valid_rows:
        min_vals = np.array([float(r[2]) for r in valid_rows])
        mean_vals = np.array([float(r[3]) for r in valid_rows])
        min_v1v2 = np.array([float(r[5]) for r in valid_rows])
        lines.append("Response statistics over valid range:")
        lines.append(f"  min_margin:  min={np.min(min_vals):+.6f}  "
                     f"max={np.max(min_vals):+.6f}  "
                     f"range={np.max(min_vals)-np.min(min_vals):.6f}")
        lines.append(f"  mean_margin: min={np.min(mean_vals):+.6f}  "
                     f"max={np.max(mean_vals):+.6f}  "
                     f"range={np.max(mean_vals)-np.min(mean_vals):.6f}")
        lines.append(f"  min V1-V2:   min={np.min(min_v1v2):+.6f}  "
                     f"max={np.max(min_v1v2):+.6f}  "
                     f"range={np.max(min_v1v2)-np.min(min_v1v2):.6f}")
        lines.append("")
        lines.append("Interpretation guidance:")
        lines.append("  - If min_margin range is ~0, V1-V2 fully controls the global minimum")
        lines.append("    through the whole valid range.")
        lines.append("  - If mean_margin increases monotonically, the perturbation redistributes")
        lines.append("    the margin but leaves the worst case unchanged.")
        lines.append("  - Any deviation from these patterns would indicate a regime change")
        lines.append("    well inside the validity boundary.")
    (results_dir / "summary.txt").write_text("\n".join(lines))

    # --- Plot 1: min/mean margin vs delta_r ---
    if valid_rows:
        ds = np.array([float(r[0]) for r in valid_rows])
        mins = np.array([float(r[2]) for r in valid_rows])
        means = np.array([float(r[3]) for r in valid_rows])

        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(ds, mins, marker="o", label="min_margin", color="navy")
        ax.plot(ds, means, marker="s", linestyle="--", label="mean_margin", color="darkgreen")
        ax.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
        ax.set_xlabel("delta_r (m)")
        ax.set_ylabel("stability margin (m)")
        ax.set_title("exp_025 — radial response: min and mean margin")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "margin_response.png", dpi=120)
        plt.close(fig)

        # --- Plot 2: per-edge min margin vs delta_r ---
        min_v0v1 = np.array([float(r[4]) for r in valid_rows])
        min_v1v2 = np.array([float(r[5]) for r in valid_rows])
        min_v2v0 = np.array([float(r[6]) for r in valid_rows])

        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(ds, min_v0v1, marker="o", label="min V0-V1", color="navy")
        ax.plot(ds, min_v1v2, marker="s", label="min V1-V2", color="darkgreen", linewidth=2)
        ax.plot(ds, min_v2v0, marker="^", label="min V2-V0", color="crimson")
        ax.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
        ax.set_xlabel("delta_r (m)")
        ax.set_ylabel("per-edge minimum margin (m)")
        ax.set_title("exp_025 — per-edge minimum margin vs delta_r")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "per_edge_response.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_025 completed.", flush=True)
    print(f"  valid: {len(valid_rows)}/{len(rows)}", flush=True)
    if valid_rows:
        min_vals = [float(r[2]) for r in valid_rows]
        mean_vals = [float(r[3]) for r in valid_rows]
        print(f"  min_margin range:  {min(min_vals):+.6f} .. {max(min_vals):+.6f}", flush=True)
        print(f"  mean_margin range: {min(mean_vals):+.6f} .. {max(mean_vals):+.6f}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
