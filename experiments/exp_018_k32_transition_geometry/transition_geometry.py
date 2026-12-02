"""
exp_018 — K-3.2 edge transition geometry
For each transition on the path (200 points), record:
- path angle (deg) of the transition midpoint
- previous edge, next edge
- margins at both sides
- tie error |min - second|
- spacing from previous transition
- pattern of the transition
Outputs:
  results/transition_coordinates.csv
  results/transition_pairs.csv
  results/transition_patterns.csv
  results/transition_geometry.png
  results/transition_map_vs_angle.png
  results/experiment_summary.txt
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


def rotate_contact_around_centroid(contacts, contact_index=0, delta_theta_deg=0.0):
    contacts = contacts.copy()
    centroid = contacts.mean(axis=0)
    p = contacts[contact_index]
    r = np.linalg.norm(p - centroid)
    theta0 = np.arctan2(p[1] - centroid[1], p[0] - centroid[0])
    theta_new = theta0 + np.deg2rad(delta_theta_deg)
    contacts[contact_index] = centroid + r * np.array(
        [np.cos(theta_new), np.sin(theta_new)])
    return contacts


def signed_distance(point, a, b):
    ab = b - a
    ap = point - a
    cross = ab[0] * ap[1] - ab[1] * ap[0]
    norm = np.linalg.norm(ab)
    return float(cross / norm) if norm > 0 else 0.0


def margins_at(com_k, contacts):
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


def path_point(com_xy, k):
    t = 2.0 * np.pi * k / PATH_STEPS
    return com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)]), np.rad2deg(t)


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    contacts_nom = base_rover["contact_points"].copy()
    com_xy = base_rover["com_xy"].copy()

    delta_thetas = np.arange(0.0, 40.0 + 1e-9, 0.5)
    n = len(delta_thetas)
    print(f"exp_018: analyzing {n} angles x {PATH_STEPS} path points...", flush=True)

    coord_rows = []
    pair_rows = []
    pattern_counts = {}
    spacing_rows = []

    for k_dt, dt in enumerate(delta_thetas):
        contacts = rotate_contact_around_centroid(contacts_nom, 0, float(dt))
        # Precompute per-point margins and limiting edge
        per_step = []
        for k in range(PATH_STEPS):
            com_k, t_deg = path_point(com_xy, k)
            m = margins_at(com_k, contacts)
            vals = sorted(m.values())
            lim = min(m, key=m.get)
            per_step.append({
                "step": k, "path_angle_deg": t_deg,
                "margins": m, "limiting": lim,
                "min": vals[0], "second": vals[1],
                "sep": vals[1] - vals[0],
            })

        # Detect transitions (adjacent limiting-edge changes)
        transitions = []
        for k in range(PATH_STEPS):
            prev = per_step[k - 1]
            cur = per_step[k]
            if cur["limiting"] != prev["limiting"]:
                transitions.append({
                    "delta_theta_deg": float(dt),
                    "step": k,
                    "path_angle_deg": cur["path_angle_deg"],
                    "from_edge": f"{prev['limiting'][0]}-{prev['limiting'][1]}",
                    "to_edge": f"{cur['limiting'][0]}-{cur['limiting'][1]}",
                    "from_min_margin": prev["min"],
                    "to_min_margin": cur["min"],
                    "tie_error": min(prev["sep"], cur["sep"]),
                })

        # Spacing between consecutive transitions
        prev_step = None
        for t in transitions:
            if prev_step is not None:
                spacing_steps = (t["step"] - prev_step) % PATH_STEPS
                spacing_rows.append({
                    "delta_theta_deg": float(dt),
                    "spacing_steps": spacing_steps,
                    "spacing_deg": spacing_steps * 360.0 / PATH_STEPS,
                })
            prev_step = t["step"]

        for t in transitions:
            coord_rows.append(t)
            pair_rows.append(t)
            key = (t["from_edge"], t["to_edge"])
            pattern_counts[key] = pattern_counts.get(key, 0) + 1

        if (k_dt + 1) % 20 == 0 or (k_dt + 1) == n:
            print(f"  progress: {k_dt+1}/{n}", flush=True)

    # --- CSV 1: transition_coordinates ---
    with open(results_dir / "transition_coordinates.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "step", "path_angle_deg",
                    "from_edge", "to_edge", "from_min_margin_m",
                    "to_min_margin_m", "tie_error_m"])
        for t in coord_rows:
            w.writerow([f"{t['delta_theta_deg']:.1f}", t["step"],
                        f"{t['path_angle_deg']:.2f}",
                        t["from_edge"], t["to_edge"],
                        f"{t['from_min_margin']:+.6e}",
                        f"{t['to_min_margin']:+.6e}",
                        f"{t['tie_error']:+.6e}"])

    # --- CSV 2: transition_pairs (from -> to with path angle) ---
    with open(results_dir / "transition_pairs.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "path_angle_deg", "from_edge", "to_edge",
                    "tie_error_m"])
        for t in pair_rows:
            w.writerow([f"{t['delta_theta_deg']:.1f}",
                        f"{t['path_angle_deg']:.2f}",
                        t["from_edge"], t["to_edge"],
                        f"{t['tie_error']:+.6e}"])

    # --- CSV 3: transition_patterns ---
    with open(results_dir / "transition_patterns.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["from_edge", "to_edge", "count"])
        for (fr, to), cnt in sorted(pattern_counts.items()):
            w.writerow([fr, to, cnt])

    # --- Summary ---
    total_transitions = len(coord_rows)
    tie_errors = np.array([t["tie_error"] for t in coord_rows]) if coord_rows else np.array([])
    spacings = np.array([s["spacing_steps"] for s in spacing_rows]) if spacing_rows else np.array([])

    lines = []
    lines.append("exp_018 — K-3.2 edge transition geometry")
    lines.append(f"Angles: {n} (0..40 deg, step 0.5)")
    lines.append(f"Path: circular, amplitude = {PATH_AMPLITUDE} m, steps = {PATH_STEPS}")
    lines.append(f"Total evaluations: {n * PATH_STEPS}")
    lines.append(f"Total transitions: {total_transitions}")
    lines.append("")
    lines.append("Transition patterns (from -> to) counts:")
    for (fr, to), cnt in sorted(pattern_counts.items(),
                                  key=lambda kv: -kv[1]):
        lines.append(f"  {fr} -> {to}: {cnt}")
    lines.append("")
    if len(tie_errors) > 0:
        lines.append("Tie error at transitions (min - second):")
        lines.append(f"  min  = {np.min(tie_errors):.6e} m")
        lines.append(f"  mean = {np.mean(tie_errors):.6e} m")
        lines.append(f"  max  = {np.max(tie_errors):.6e} m")
        lines.append(f"  frac < 1e-6 m: {np.mean(tie_errors < 1e-6):.4f}")
        lines.append("")
    if len(spacings) > 0:
        lines.append("Transition spacing along path (steps, 200 per revolution):")
        lines.append(f"  min  = {int(np.min(spacings))} steps "
                     f"({np.min(spacings)*360/PATH_STEPS:.1f} deg)")
        lines.append(f"  mean = {np.mean(spacings):.2f} steps "
                     f"({np.mean(spacings)*360/PATH_STEPS:.1f} deg)")
        lines.append(f"  max  = {int(np.max(spacings))} steps "
                     f"({np.max(spacings)*360/PATH_STEPS:.1f} deg)")
        lines.append("")
    lines.append("Interpretation guidance:")
    lines.append("  - If the same 3 patterns dominate and tie_error ~ 0 at every")
    lines.append("    transition, the transitions occur at structural ties between")
    lines.append("    edges, not at arbitrary points.")
    lines.append("  - If pattern counts are balanced and spacing has a stable")
    lines.append("    distribution, the transitions have a geometric rhythm that")
    lines.append("    is preserved across delta_theta.")
    lines.append("  - If patterns change with delta_theta, the transition geometry")
    lines.append("    itself depends on the perturbation, not only on the path.")
    lines.append("")
    (results_dir / "experiment_summary.txt").write_text("\n".join(lines))

    # --- Plot 1: transition geometry on the circular path ---
    fig, ax = plt.subplots(figsize=(8, 8))
    theta_circle = np.linspace(0, 2 * np.pi, 200)
    ax.plot(PATH_AMPLITUDE * np.cos(theta_circle),
            PATH_AMPLITUDE * np.sin(theta_circle),
            color="grey", linestyle="--", linewidth=0.8,
            label="circular path (r=0.05)")
    # Color by transition pattern
    palette = {"V0-V1": "navy", "V1-V2": "darkgreen", "V2-V0": "crimson"}
    for t in coord_rows:
        rad = np.deg2rad(t["path_angle_deg"])
        x = PATH_AMPLITUDE * np.cos(rad)
        y = PATH_AMPLITUDE * np.sin(rad)
        ax.scatter(x, y, s=4, color=palette[t["to_edge"]], alpha=0.4)
    # Legend proxies
    for lab, col in palette.items():
        ax.scatter([], [], color=col, s=30, label=f"to {lab}")
    ax.set_aspect("equal")
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.set_title("exp_018 — transition positions on the circular path")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8, loc="upper right")
    fig.tight_layout()
    fig.savefig(results_dir / "transition_geometry.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: transition count vs angle, colored by pattern ---
    fig, ax = plt.subplots(figsize=(11, 5))
    all_patterns = sorted(pattern_counts.keys())
    pattern_colors = {p: c for p, c in zip(
        all_patterns,
        ["navy", "darkgreen", "crimson", "darkorange", "purple", "brown"])}
    bottom = np.zeros(n)
    for p in all_patterns:
        counts_per_angle = np.zeros(n)
        for t in coord_rows:
            if (t["from_edge"], t["to_edge"]) == p:
                idx = int(np.argmin(np.abs(delta_thetas - t["delta_theta_deg"])))
                counts_per_angle[idx] += 1
        ax.bar(delta_thetas, counts_per_angle, bottom=bottom, width=0.4,
               color=pattern_colors[p], label=f"{p[0]} -> {p[1]}")
        bottom += counts_per_angle
    ax.set_xlabel("delta_theta (deg)")
    ax.set_ylabel("transitions per angle")
    ax.set_title("exp_018 — transition count vs angle (stacked by pattern)")
    ax.set_xticks(np.arange(0, 41, 5))
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(results_dir / "transition_map_vs_angle.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_018 completed.", flush=True)
    print(f"  total transitions: {total_transitions}", flush=True)
    print("  pattern counts:", flush=True)
    for (fr, to), cnt in sorted(pattern_counts.items(), key=lambda kv: -kv[1]):
        print(f"    {fr} -> {to}: {cnt}", flush=True)
    if len(tie_errors) > 0:
        print(f"  tie_error: min={np.min(tie_errors):.6e}  "
              f"mean={np.mean(tie_errors):.6e}  "
              f"max={np.max(tie_errors):.6e} m", flush=True)
    if len(spacings) > 0:
        print(f"  spacing steps: min={int(np.min(spacings))}  "
              f"mean={np.mean(spacings):.2f}  max={int(np.max(spacings))}",
              flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
