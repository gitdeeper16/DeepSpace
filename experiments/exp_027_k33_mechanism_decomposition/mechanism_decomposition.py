"""
exp_027 — K-3.3 radial response mechanism decomposition
For each delta_r (from exp_025 valid range), reconstruct the path and record:
- per-edge margin at every path point (200)
- which edge is the argmin at each point
- total mean_margin (average over path of min over edges)
- per-edge occupancy: how often each edge is the argmin at each delta_r
- per-edge contribution to the total change of mean_margin
- decomposition: which edge's margin change dominates the mean change
Outputs:
  results/mechanism_decomposition.csv
  results/per_edge_at_path.csv
  results/summary.txt
  results/occupancy_shift.png
  results/mean_decomposition.png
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

    print(f"exp_027: {len(delta_r_values)} delta_r values x {PATH_STEPS} points",
          flush=True)

    # Per-delta_r aggregates
    agg_rows = []
    # Per-point margins for the first and last valid delta_r (for decomposition)
    first_point_data = None
    last_point_data = None

    # The full path profile (200 points) stored for first and last
    path_edges_first = None
    path_edges_last = None

    for k, d in enumerate(delta_r_values):
        rover_p = apply_k33_radial(base_rover, delta_r=float(d), contact_index=0)
        contacts = rover_p["contact_points"]
        if not is_geometrically_valid(contacts):
            agg_rows.append((f"{d:.4f}", "INVALID", "", "", "", "", "", "", "", ""))
            continue

        min_margin_arr = np.empty(PATH_STEPS)
        edge_at_point = []
        per_edge_margins = {("V0","V1"): np.empty(PATH_STEPS),
                            ("V1","V2"): np.empty(PATH_STEPS),
                            ("V2","V0"): np.empty(PATH_STEPS)}
        for step in range(PATH_STEPS):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = edge_margins(com_k, contacts)
            min_margin_arr[step] = min(m.values())
            for lab in per_edge_margins:
                per_edge_margins[lab][step] = m[lab]
            edge_at_point.append(min(m, key=m.get))

        mean_margin = float(np.mean(min_margin_arr))
        mean_v0v1 = float(np.mean(per_edge_margins[("V0","V1")]))
        mean_v1v2 = float(np.mean(per_edge_margins[("V1","V2")]))
        mean_v2v0 = float(np.mean(per_edge_margins[("V2","V0")]))
        n_v0v1 = sum(1 for e in edge_at_point if e == ("V0","V1"))
        n_v1v2 = sum(1 for e in edge_at_point if e == ("V1","V2"))
        n_v2v0 = sum(1 for e in edge_at_point if e == ("V2","V0"))

        agg_rows.append((f"{d:.4f}", "OK",
                         f"{mean_margin:.6f}",
                         f"{mean_v0v1:.6f}", f"{mean_v1v2:.6f}", f"{mean_v2v0:.6f}",
                         n_v0v1, n_v1v2, n_v2v0))

        if k == 0:
            first_point_data = {
                "delta_r": float(d),
                "mean_margin": mean_margin,
                "per_edge_means": {"V0-V1": mean_v0v1, "V1-V2": mean_v1v2, "V2-V0": mean_v2v0},
                "edge_at_point": edge_at_point,
            }
            path_edges_first = per_edge_margins.copy()
        # Always keep the last valid (loop finishes at last valid)
        last_point_data = {
            "delta_r": float(d),
            "mean_margin": mean_margin,
            "per_edge_means": {"V0-V1": mean_v0v1, "V1-V2": mean_v1v2, "V2-V0": mean_v2v0},
            "edge_at_point": edge_at_point,
        }
        path_edges_last = per_edge_margins.copy()

        if (k + 1) % 10 == 0 or (k + 1) == len(delta_r_values):
            print(f"  progress: {k+1}/{len(delta_r_values)}", flush=True)

    # --- CSV 1: mechanism_decomposition ---
    with open(results_dir / "mechanism_decomposition.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "status", "mean_margin",
                    "mean_V0V1", "mean_V1V2", "mean_V2V0",
                    "count_V0V1", "count_V1V2", "count_V2V0"])
        for r in agg_rows:
            w.writerow(r)

    # --- CSV 2: per_edge_at_path (first and last) ---
    with open(results_dir / "per_edge_at_path.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "step", "margin_V0V1", "margin_V1V2", "margin_V2V0",
                    "min_edge"])
        if path_edges_first is not None:
            for step in range(PATH_STEPS):
                d_str = f"{first_point_data['delta_r']:.4f}"
                w.writerow([d_str, step,
                            f"{path_edges_first[('V0','V1')][step]:+.6f}",
                            f"{path_edges_first[('V1','V2')][step]:+.6f}",
                            f"{path_edges_first[('V2','V0')][step]:+.6f}",
                            f"{first_point_data['edge_at_point'][step][0]}-"
                            f"{first_point_data['edge_at_point'][step][1]}"])
        if path_edges_last is not None and last_point_data is not None:
            for step in range(PATH_STEPS):
                d_str = f"{last_point_data['delta_r']:.4f}"
                w.writerow([d_str, step,
                            f"{path_edges_last[('V0','V1')][step]:+.6f}",
                            f"{path_edges_last[('V1','V2')][step]:+.6f}",
                            f"{path_edges_last[('V2','V0')][step]:+.6f}",
                            f"{last_point_data['edge_at_point'][step][0]}-"
                            f"{last_point_data['edge_at_point'][step][1]}"])

    # --- Decomposition ---
    lines = []
    lines.append("exp_027 — K-3.3 radial response mechanism decomposition")
    lines.append(f"delta_r range: 0.0000 .. {DELTA_R_CRIT:.5f} m, step 0.005")
    lines.append("")
    if first_point_data and last_point_data:
        lines.append("First valid (delta_r=%.4f) vs last valid (delta_r=%.4f):" %
                     (first_point_data['delta_r'], last_point_data['delta_r']))
        lines.append("  mean_margin:   %.6f -> %.6f  (delta = %+.6f m)" % (
            first_point_data["mean_margin"], last_point_data["mean_margin"],
            last_point_data["mean_margin"] - first_point_data["mean_margin"]))
        lines.append("  mean_V0V1:     %.6f -> %.6f  (delta = %+.6f m)" % (
            first_point_data["per_edge_means"]["V0-V1"],
            last_point_data["per_edge_means"]["V0-V1"],
            last_point_data["per_edge_means"]["V0-V1"] - first_point_data["per_edge_means"]["V0-V1"]))
        lines.append("  mean_V1V2:     %.6f -> %.6f  (delta = %+.6f m)" % (
            first_point_data["per_edge_means"]["V1-V2"],
            last_point_data["per_edge_means"]["V1-V2"],
            last_point_data["per_edge_means"]["V1-V2"] - first_point_data["per_edge_means"]["V1-V2"]))
        lines.append("  mean_V2V0:     %.6f -> %.6f  (delta = %+.6f m)" % (
            first_point_data["per_edge_means"]["V2-V0"],
            last_point_data["per_edge_means"]["V2-V0"],
            last_point_data["per_edge_means"]["V2-V0"] - first_point_data["per_edge_means"]["V2-V0"]))
        lines.append("")
        d_v0v1 = last_point_data["per_edge_means"]["V0-V1"] - first_point_data["per_edge_means"]["V0-V1"]
        d_v1v2 = last_point_data["per_edge_means"]["V1-V2"] - first_point_data["per_edge_means"]["V1-V2"]
        d_v2v0 = last_point_data["per_edge_means"]["V2-V0"] - first_point_data["per_edge_means"]["V2-V0"]
        total = abs(d_v0v1) + abs(d_v1v2) + abs(d_v2v0)
        if total > 0:
            lines.append("  Relative contribution (|delta mean| share):")
            lines.append("    V0-V1: %.2f%%" % (100 * abs(d_v0v1) / total))
            lines.append("    V1-V2: %.2f%%" % (100 * abs(d_v1v2) / total))
            lines.append("    V2-V0: %.2f%%" % (100 * abs(d_v2v0) / total))
        lines.append("")

    # Counts
    if first_point_data and last_point_data:
        lines.append("Argmin-edge occupancy (counts over 200 path points):")
        def cnts(d):
            e = d["edge_at_point"]
            return (sum(1 for x in e if x == ("V0","V1")),
                    sum(1 for x in e if x == ("V1","V2")),
                    sum(1 for x in e if x == ("V2","V0")))
        c_first = cnts(first_point_data)
        c_last = cnts(last_point_data)
        lines.append("  first valid: V0-V1=%d, V1-V2=%d, V2-V0=%d" % c_first)
        lines.append("  last valid:  V0-V1=%d, V1-V2=%d, V2-V0=%d" % c_last)
        lines.append("")

    lines.append("Interpretation guidance:")
    lines.append("  - If mean_V1V2 delta is ~0 and mean_V0V1 + mean_V2V0 rise, the")
    lines.append("    mean-margin increase is due to the two moving edges, while the")
    lines.append("    fixed edge (V1-V2) remains the limit at the worst point.")
    lines.append("  - The argmin occupancy counts should show whether V1-V2 is the")
    lines.append("    dominant limit at the worst point, or whether V0-V1/V2-V0 also")
    lines.append("    take the argmin at some path points.")
    lines.append("")
    (results_dir / "summary.txt").write_text("\n".join(lines))

    # --- Plot 1: per-edge mean margins vs delta_r ---
    valid = [r for r in agg_rows if r[1] == "OK"]
    if valid:
        ds = np.array([float(r[0]) for r in valid])
        mean_all = np.array([float(r[2]) for r in valid])
        m_v0v1 = np.array([float(r[3]) for r in valid])
        m_v1v2 = np.array([float(r[4]) for r in valid])
        m_v2v0 = np.array([float(r[5]) for r in valid])

        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(ds, mean_all, label="mean_margin (overall)", color="black", linewidth=2)
        ax.plot(ds, m_v0v1, label="mean V0-V1", color="navy")
        ax.plot(ds, m_v1v2, label="mean V1-V2", color="darkgreen")
        ax.plot(ds, m_v2v0, label="mean V2-V0", color="crimson")
        ax.set_xlabel("delta_r (m)")
        ax.set_ylabel("mean margin (m)")
        ax.set_title("exp_027 — per-edge mean margin decomposition")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "mean_decomposition.png", dpi=120)
        plt.close(fig)

        # --- Plot 2: occupancy shift ---
        c_v0v1 = np.array([float(r[6]) for r in valid])
        c_v1v2 = np.array([float(r[7]) for r in valid])
        c_v2v0 = np.array([float(r[8]) for r in valid])
        total = c_v0v1 + c_v1v2 + c_v2v0
        total[total == 0] = 1.0
        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(ds, 100.0 * c_v0v1 / total, label="V0-V1", color="navy")
        ax.plot(ds, 100.0 * c_v1v2 / total, label="V1-V2", color="darkgreen")
        ax.plot(ds, 100.0 * c_v2v0 / total, label="V2-V0", color="crimson")
        ax.set_xlabel("delta_r (m)")
        ax.set_ylabel("argmin occupancy (%)")
        ax.set_title("exp_027 — argmin-edge occupancy over the path")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "occupancy_shift.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_027 completed.", flush=True)
    if first_point_data and last_point_data:
        print(f"  mean_margin: {first_point_data['mean_margin']:.6f} -> "
              f"{last_point_data['mean_margin']:.6f} "
              f"(delta = {last_point_data['mean_margin']-first_point_data['mean_margin']:+.6f})",
              flush=True)
        print(f"  mean V0-V1: {first_point_data['per_edge_means']['V0-V1']:.6f} -> "
              f"{last_point_data['per_edge_means']['V0-V1']:.6f}", flush=True)
        print(f"  mean V1-V2: {first_point_data['per_edge_means']['V1-V2']:.6f} -> "
              f"{last_point_data['per_edge_means']['V1-V2']:.6f}", flush=True)
        print(f"  mean V2-V0: {first_point_data['per_edge_means']['V2-V0']:.6f} -> "
              f"{last_point_data['per_edge_means']['V2-V0']:.6f}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
