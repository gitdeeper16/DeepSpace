"""
exp_023 — K-3.3 limiting-edge transition analysis under radial perturbation
Extended radial sweep: delta_r from 0 to 0.50 m (step 0.01, 51 values).
For each delta_r: global-min edge, min margin, phi, first transition,
first invalidity, first negative margin.
Outputs:
  results/extended_attribution.csv
  results/transition_log.csv
  results/summary.txt
  results/global_min_edge_extended.png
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
    delta_r_values = np.round(np.arange(0.0, 0.50 + 1e-9, 0.01), 3)

    print(f"exp_023: {len(delta_r_values)} delta_r values, extended to 0.50 m",
          flush=True)

    attribution = []
    transition_log = []
    prev_edge = None
    first_invalid = None
    first_negative = None
    first_transition = None

    for k, d in enumerate(delta_r_values):
        rover_p = apply_k33_radial(base_rover, delta_r=float(d), contact_index=0)
        contacts = rover_p["contact_points"]
        valid = is_geometrically_valid(contacts)

        if not valid:
            attribution.append((f"{d:.3f}", "INVALID", "", "", ""))
            transition_log.append((f"{d:.3f}", "INVALID", "", ""))
            if first_invalid is None:
                first_invalid = float(d)
            continue

        global_min = +1e9
        global_edge = None
        global_phi = None
        for step in range(PATH_STEPS):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = edge_margins(com_k, contacts)
            lim = min(m, key=m.get)
            if m[lim] < global_min:
                global_min = m[lim]
                global_edge = lim
                global_phi = float(np.rad2deg(t))

        edge_str = f"{global_edge[0]}-{global_edge[1]}"
        attribution.append((f"{d:.3f}", "OK", edge_str,
                            f"{global_min:+.6f}", f"{global_phi:.2f}"))

        # transitions
        if prev_edge is not None and edge_str != prev_edge:
            transition_log.append((f"{d:.3f}", "TRANSITION",
                                   f"{prev_edge} -> {edge_str}", ""))
            if first_transition is None:
                first_transition = {"delta_r": float(d),
                                    "from": prev_edge, "to": edge_str}
        prev_edge = edge_str

        # first negative
        if first_negative is None and global_min <= 0.0:
            first_negative = float(d)
            transition_log.append((f"{d:.3f}", "FIRST_NEGATIVE", edge_str,
                                   f"{global_min:+.6f}"))

        if (k + 1) % 10 == 0 or (k + 1) == len(delta_r_values):
            print(f"  progress: {k+1}/{len(delta_r_values)}", flush=True)

    # --- CSV 1: extended_attribution ---
    with open(results_dir / "extended_attribution.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "status", "global_min_edge",
                    "global_min_margin_m", "global_min_phi_deg"])
        for r in attribution:
            w.writerow(r)

    # --- CSV 2: transition_log ---
    with open(results_dir / "transition_log.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "event", "detail", "value"])
        for r in transition_log:
            w.writerow(r)

    # --- Summary ---
    valid_rows = [r for r in attribution if r[1] == "OK"]
    edges_seen = sorted(set(r[2] for r in valid_rows))
    lines = []
    lines.append("exp_023 — K-3.3 limiting-edge transition analysis (extended)")
    lines.append(f"delta_r range: 0.00 .. 0.50 m, step 0.01 ({len(delta_r_values)} values)")
    lines.append(f"Path: circular, amplitude {PATH_AMPLITUDE} m, {PATH_STEPS} points")
    lines.append("")
    lines.append(f"Valid delta_r values: {len(valid_rows)}/{len(delta_r_values)}")
    lines.append(f"Distinct global-min edges: {edges_seen}")
    lines.append("")
    if first_transition is not None:
        lines.append(f"First limiting-edge transition: "
                     f"delta_r = {first_transition['delta_r']:.3f} m, "
                     f"{first_transition['from']} -> {first_transition['to']}")
    else:
        lines.append("No limiting-edge transition observed within valid range.")
    if first_negative is not None:
        lines.append(f"First negative global min_margin: delta_r = {first_negative:.3f} m")
    else:
        lines.append("No negative global min_margin within valid range.")
    if first_invalid is not None:
        lines.append(f"First geometric invalidity: delta_r = {first_invalid:.3f} m")
    else:
        lines.append("No geometric invalidity within [0, 0.50] m")
    lines.append("")
    lines.append("Per-delta_r attribution (valid only):")
    for r in valid_rows:
        lines.append(f"  delta_r={r[0]}  edge={r[2]}  min={r[3]}  phi={r[4]}")
    lines.append("")
    (results_dir / "summary.txt").write_text("\n".join(lines))

    # --- Plot ---
    valid_plot = [(float(r[0]), r[2], float(r[3])) for r in valid_rows]
    if valid_plot:
        edge_code = {("V0-V1"): 0, ("V1-V2"): 1, ("V2-V0"): 2}
        ds = [x[0] for x in valid_plot]
        codes = [edge_code[x[1]] for x in valid_plot]
        mins = [x[2] for x in valid_plot]

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 6), sharex=True)
        ax1.plot(ds, codes, marker="o", color="purple")
        ax1.set_yticks([0, 1, 2])
        ax1.set_yticklabels(["V0-V1", "V1-V2", "V2-V0"])
        ax1.set_ylabel("global-min edge")
        ax1.set_title("exp_023 — limiting edge and margin, extended radial sweep")
        ax1.grid(True, alpha=0.3)

        ax2.plot(ds, mins, marker="s", color="crimson")
        ax2.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
        ax2.set_xlabel("delta_r (m)")
        ax2.set_ylabel("global min margin (m)")
        ax2.grid(True, alpha=0.3)

        fig.tight_layout()
        fig.savefig(results_dir / "global_min_edge_extended.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_023 completed.", flush=True)
    print(f"  valid: {len(valid_rows)}/{len(delta_r_values)}", flush=True)
    print(f"  distinct global-min edges: {edges_seen}", flush=True)
    if first_transition is not None:
        print(f"  first transition: delta_r={first_transition['delta_r']:.3f} m  "
              f"{first_transition['from']} -> {first_transition['to']}", flush=True)
    else:
        print("  no limiting-edge transition", flush=True)
    if first_negative is not None:
        print(f"  first negative margin: delta_r={first_negative:.3f} m", flush=True)
    if first_invalid is not None:
        print(f"  first invalid: delta_r={first_invalid:.3f} m", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
