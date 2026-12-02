"""
exp_022 — K-3.3 limiting-edge attribution under radial perturbation
For each delta_r in [0, 0.20], analyze 200 path points:
- per-edge min/mean margin over the path
- identity of the edge that determines the global min_margin
- phi position of the global min
- per-edge occupancy counts (how often each edge is the limiting one)
- geometric validity check
Outputs:
  results/edge_attribution.csv
  results/global_min_attribution.csv
  results/occupancy.csv
  results/attribution_summary.txt
  results/edge_margins_vs_delta_r.png
  results/global_min_edge.png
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
    delta_r_values = np.round(np.arange(0.0, 0.20 + 1e-9, 0.01), 3)

    print(f"exp_022: {len(delta_r_values)} delta_r values x {PATH_STEPS} path points",
          flush=True)

    attribution_rows = []
    global_min_rows = []
    occupancy_rows = []

    for d in delta_r_values:
        rover_p = apply_k33_radial(base_rover, delta_r=float(d), contact_index=0)
        contacts = rover_p["contact_points"]
        valid = is_geometrically_valid(contacts)

        if not valid:
            attribution_rows.append((f"{d:.3f}", "INVALID", "", "", "", "", ""))
            global_min_rows.append((f"{d:.3f}", "INVALID", "", "", ""))
            occupancy_rows.append((f"{d:.3f}", 0, 0, 0))
            continue

        # Walk the path
        per_edge_margins = {("V0","V1"): [], ("V1","V2"): [], ("V2","V0"): []}
        limiting_counts = {("V0","V1"): 0, ("V1","V2"): 0, ("V2","V0"): 0}
        global_min = +1e9
        global_min_edge = None
        global_min_phi = None

        for k in range(PATH_STEPS):
            t = 2.0 * np.pi * k / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = edge_margins(com_k, contacts)
            for lab, val in m.items():
                per_edge_margins[lab].append(val)
            lim = min(m, key=m.get)
            limiting_counts[lim] += 1
            if m[lim] < global_min:
                global_min = m[lim]
                global_min_edge = lim
                global_min_phi = float(np.rad2deg(t))

        row = [f"{d:.3f}", "OK"]
        for lab in [("V0","V1"), ("V1","V2"), ("V2","V0")]:
            arr = np.array(per_edge_margins[lab])
            row.extend([f"{np.min(arr):+.6f}", f"{np.mean(arr):+.6f}"])
        attribution_rows.append(tuple(row))

        global_min_rows.append((
            f"{d:.3f}", "OK",
            f"{global_min_edge[0]}-{global_min_edge[1]}",
            f"{global_min:+.6f}",
            f"{global_min_phi:.2f}"))
        occupancy_rows.append((
            f"{d:.3f}",
            limiting_counts[("V0","V1")],
            limiting_counts[("V1","V2")],
            limiting_counts[("V2","V0")]))

        if (len(attribution_rows) % 5) == 0 or len(attribution_rows) == len(delta_r_values):
            print(f"  progress: {len(attribution_rows)}/{len(delta_r_values)}",
                  flush=True)

    # --- CSV 1: edge_attribution ---
    with open(results_dir / "edge_attribution.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "status",
                    "min_V0V1", "mean_V0V1",
                    "min_V1V2", "mean_V1V2",
                    "min_V2V0", "mean_V2V0"])
        for r in attribution_rows:
            w.writerow(r)

    # --- CSV 2: global_min_attribution ---
    with open(results_dir / "global_min_attribution.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "status", "global_min_edge",
                    "global_min_margin_m", "global_min_phi_deg"])
        for r in global_min_rows:
            w.writerow(r)

    # --- CSV 3: occupancy ---
    with open(results_dir / "occupancy.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "count_V0V1", "count_V1V2", "count_V2V0"])
        for r in occupancy_rows:
            w.writerow(r)

    # --- Summary ---
    valid_rows = [r for r in global_min_rows if r[1] == "OK"]
    edges = set(r[2] for r in valid_rows)
    stable_edge = (len(edges) == 1)
    first_invalid = next((r[0] for r in global_min_rows if r[1] == "INVALID"), None)

    lines = []
    lines.append("exp_022 — K-3.3 limiting-edge attribution under radial perturbation")
    lines.append(f"delta_r range: 0.00 .. 0.20 m, step 0.01 ({len(delta_r_values)} values)")
    lines.append(f"Path: circular, amplitude {PATH_AMPLITUDE} m, {PATH_STEPS} points")
    lines.append("")
    lines.append("Global min_margin attribution:")
    for r in global_min_rows:
        if r[1] == "OK":
            lines.append(f"  delta_r={r[0]}  edge={r[2]}  "
                         f"min={r[3]}  phi={r[4]} deg")
        else:
            lines.append(f"  delta_r={r[0]}  {r[1]}")
    lines.append("")
    lines.append(f"Distinct global-min edges across valid delta_r: {sorted(edges)}")
    lines.append(f"Global min edge is CONSTANT across the valid range: {stable_edge}")
    if first_invalid is not None:
        lines.append(f"First geometric invalidity at delta_r = {first_invalid} m")
    else:
        lines.append("No geometric invalidity within [0, 0.20] m")
    lines.append("")
    lines.append("Interpretation guidance:")
    lines.append("  - If the global-min edge stays V1-V2 at every delta_r, the")
    lines.append("    invariance of min_margin observed in exp_021 is explained by")
    lines.append("    the fixed edge V1-V2 controlling the global minimum.")
    lines.append("  - If the global-min edge switches at some delta_r, record the")
    lines.append("    switch point and the change in min_margin at that point.")
    lines.append("")
    (results_dir / "attribution_summary.txt").write_text("\n".join(lines))

    # --- Plot 1: per-edge min margin vs delta_r ---
    valid = [r for r in attribution_rows if r[1] == "OK"]
    if valid:
        ds = np.array([float(r[0]) for r in valid])
        min_v0v1 = np.array([float(r[2]) for r in valid])
        min_v1v2 = np.array([float(r[4]) for r in valid])
        min_v2v0 = np.array([float(r[6]) for r in valid])

        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(ds, min_v0v1, marker="o", label="min V0-V1", color="navy")
        ax.plot(ds, min_v1v2, marker="s", label="min V1-V2 (fixed edge)", color="darkgreen")
        ax.plot(ds, min_v2v0, marker="^", label="min V2-V0", color="crimson")
        ax.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
        ax.set_xlabel("delta_r (m)")
        ax.set_ylabel("minimum margin (m)")
        ax.set_title("exp_022 — per-edge minimum margin vs radial perturbation")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "edge_margins_vs_delta_r.png", dpi=120)
        plt.close(fig)

    # --- Plot 2: global-min edge identity ---
    if valid:
        edge_code = {("V0","V1"): 0, ("V1","V2"): 1, ("V2","V0"): 2}
        codes = [edge_code.get(
                    tuple(r[2].split("-")), -1) for r in global_min_rows if r[1] == "OK"]
        ds = [float(r[0]) for r in global_min_rows if r[1] == "OK"]
        fig, ax = plt.subplots(figsize=(10, 3.5))
        ax.plot(ds, codes, marker="o", linestyle="-", color="purple")
        ax.set_yticks([0, 1, 2])
        ax.set_yticklabels(["V0-V1", "V1-V2", "V2-V0"])
        ax.set_xlabel("delta_r (m)")
        ax.set_ylabel("global-min edge")
        ax.set_title("exp_022 — identity of the global-min edge vs delta_r")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(results_dir / "global_min_edge.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_022 completed.", flush=True)
    print(f"  distinct global-min edges: {sorted(edges)}", flush=True)
    print(f"  constant across valid range: {stable_edge}", flush=True)
    if first_invalid is not None:
        print(f"  first invalid at delta_r = {first_invalid} m", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
