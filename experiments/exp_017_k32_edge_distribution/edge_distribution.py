"""
exp_017 — K-3.2 limiting-edge distribution analysis
Full-path geometry (200 points, amplitude 0.05), 0..40 deg step 0.5.
Per angle: counts and transitions of limiting edge over the path.
Outputs:
  results/edge_occupancy.csv
  results/edge_transition_map.csv
  results/edge_margin_separation.csv
  results/limiting_edge_distribution.png
  results/edge_occupancy_vs_angle.png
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


def per_edge_margins(com_k, contacts):
    """Independent per-edge signed distances, with CCW orientation fix."""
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


def analyze_path(contacts, com_xy):
    """
    Walk the path once, record per-step:
    - limiting edge label
    - smallest and second-smallest margin (for separation)
    Returns dict with counts, transitions, separation stats.
    """
    labels = [("V0", "V1"), ("V1", "V2"), ("V2", "V0")]
    counts = {l: 0 for l in labels}
    limiting_seq = []
    min_margins = np.empty(PATH_STEPS, dtype=float)
    second_margins = np.empty(PATH_STEPS, dtype=float)
    separations = np.empty(PATH_STEPS, dtype=float)
    for k in range(PATH_STEPS):
        t = 2.0 * np.pi * k / PATH_STEPS
        com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
        m = per_edge_margins(com_k, contacts)
        vals = sorted(m.values())
        min_margins[k] = vals[0]
        second_margins[k] = vals[1]
        separations[k] = vals[1] - vals[0]
        lim = min(m, key=m.get)
        counts[lim] += 1
        limiting_seq.append(lim)
    # transitions: count adjacent pairs where limiting edge changes
    transitions = []
    for k in range(PATH_STEPS):
        prev = limiting_seq[k - 1]
        cur = limiting_seq[k]
        if cur != prev:
            transitions.append({"step": k, "from": prev, "to": cur})
    return {
        "counts": counts,
        "limiting_seq": limiting_seq,
        "min_margins": min_margins,
        "second_margins": second_margins,
        "separations": separations,
        "transitions": transitions,
    }


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    contacts_nom = base_rover["contact_points"].copy()
    com_xy = base_rover["com_xy"].copy()

    delta_thetas = np.arange(0.0, 40.0 + 1e-9, 0.5)
    n = len(delta_thetas)

    print(f"exp_017: analyzing {n} angles x {PATH_STEPS} path points = "
          f"{n * PATH_STEPS} evaluations...", flush=True)

    rows = []
    transition_rows = []  # one row per transition
    separation_rows = []
    for k, dt in enumerate(delta_thetas):
        contacts = rotate_contact_around_centroid(contacts_nom, 0, float(dt))
        a = analyze_path(contacts, com_xy)

        # occupancy percentages
        total = sum(a["counts"].values())
        occ_pct = {l: 100.0 * a["counts"][l] / total for l in a["counts"]}

        # separation stats (over the whole path)
        sep = a["separations"]
        rows.append({
            "delta_theta_deg": float(dt),
            "count_V0V1": a["counts"][("V0", "V1")],
            "count_V1V2": a["counts"][("V1", "V2")],
            "count_V2V0": a["counts"][("V2", "V0")],
            "pct_V0V1": occ_pct[("V0", "V1")],
            "pct_V1V2": occ_pct[("V1", "V2")],
            "pct_V2V0": occ_pct[("V2", "V0")],
            "n_transitions": len(a["transitions"]),
            "min_separation_m": float(np.min(sep)),
            "mean_separation_m": float(np.mean(sep)),
            "max_separation_m": float(np.max(sep)),
        })
        for t in a["transitions"]:
            transition_rows.append({
                "delta_theta_deg": float(dt),
                "step": t["step"],
                "from_edge": f"{t['from'][0]}-{t['from'][1]}",
                "to_edge": f"{t['to'][0]}-{t['to'][1]}",
            })
        # separation over path per angle: keep min and mean for separate CSV
        separation_rows.append({
            "delta_theta_deg": float(dt),
            "min_separation_m": float(np.min(sep)),
            "mean_separation_m": float(np.mean(sep)),
            "max_separation_m": float(np.max(sep)),
            "frac_below_1mm": float(np.mean(sep < 0.001)),
            "frac_below_0p1mm": float(np.mean(sep < 0.0001)),
        })

        if (k + 1) % 20 == 0 or (k + 1) == n:
            print(f"  progress: {k+1}/{n}", flush=True)

    # --- CSV 1: edge_occupancy ---
    with open(results_dir / "edge_occupancy.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg",
                    "count_V0V1", "count_V1V2", "count_V2V0",
                    "pct_V0V1", "pct_V1V2", "pct_V2V0",
                    "n_transitions"])
        for r in rows:
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        r["count_V0V1"], r["count_V1V2"], r["count_V2V0"],
                        f"{r['pct_V0V1']:.2f}",
                        f"{r['pct_V1V2']:.2f}",
                        f"{r['pct_V2V0']:.2f}",
                        r["n_transitions"]])

    # --- CSV 2: edge_transition_map ---
    with open(results_dir / "edge_transition_map.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "step", "from_edge", "to_edge"])
        for t in transition_rows:
            w.writerow([f"{t['delta_theta_deg']:.1f}", t["step"],
                        t["from_edge"], t["to_edge"]])

    # --- CSV 3: edge_margin_separation ---
    with open(results_dir / "edge_margin_separation.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg",
                    "min_separation_m", "mean_separation_m", "max_separation_m",
                    "frac_below_1mm", "frac_below_0p1mm"])
        for r in separation_rows:
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        f"{r['min_separation_m']:.6e}",
                        f"{r['mean_separation_m']:.6e}",
                        f"{r['max_separation_m']:.6e}",
                        f"{r['frac_below_1mm']:.4f}",
                        f"{r['frac_below_0p1mm']:.4f}"])

    # --- Aggregate stats for summary ---
    total_v1v2 = sum(r["count_V1V2"] for r in rows)
    total_v2v0 = sum(r["count_V2V0"] for r in rows)
    total_v0v1 = sum(r["count_V0V1"] for r in rows)
    grand_total = total_v1v2 + total_v2v0 + total_v0v1
    total_transitions = len(transition_rows)

    angles_with_transitions = sorted(set(
        float(t["delta_theta_deg"]) for t in transition_rows))
    angles_without = [float(dt) for dt in delta_thetas
                      if float(dt) not in angles_with_transitions]

    overall_min_sep = min(r["min_separation_m"] for r in separation_rows)
    overall_mean_sep = float(np.mean([r["mean_separation_m"] for r in separation_rows]))

    # V1-V2 occupancy trend: at 0 deg vs 36 deg vs 40 deg
    def pct_at(target):
        idx = int(np.argmin(np.abs(delta_thetas - target)))
        return rows[idx]["pct_V1V2"], rows[idx]["pct_V2V0"]

    pct00 = pct_at(0.0)
    pct20 = pct_at(20.0)
    pct36 = pct_at(36.0)
    pct40 = pct_at(40.0)

    # --- Summary ---
    lines = []
    lines.append("exp_017 — K-3.2 limiting-edge distribution analysis")
    lines.append(f"Angles: {n} (0..40 deg, step 0.5)")
    lines.append(f"Path: circular, amplitude = {PATH_AMPLITUDE} m, steps = {PATH_STEPS}")
    lines.append(f"Total evaluations: {n * PATH_STEPS}")
    lines.append("")
    lines.append("Global limiting-edge occupancy (across all path points and angles):")
    lines.append(f"  V0-V1: {total_v0v1:7d}  ({100.0*total_v0v1/grand_total:6.2f}%)")
    lines.append(f"  V1-V2: {total_v1v2:7d}  ({100.0*total_v1v2/grand_total:6.2f}%)")
    lines.append(f"  V2-V0: {total_v2v0:7d}  ({100.0*total_v2v0/grand_total:6.2f}%)")
    lines.append("")
    lines.append("V1-V2 vs V2-V0 occupancy at selected angles:")
    for label, val in [("0 deg", pct00), ("20 deg", pct20),
                       ("36 deg", pct36), ("40 deg", pct40)]:
        lines.append(f"  {label:>7}: V1-V2 = {val[0]:6.2f}%  V2-V0 = {val[1]:6.2f}%")
    lines.append("")
    lines.append("Transitions along the path:")
    lines.append(f"  total transitions: {total_transitions}")
    lines.append(f"  angles with at least one transition: {len(angles_with_transitions)}/{n}")
    if angles_with_transitions:
        # cluster consecutive angles
        clusters = []
        cur = [angles_with_transitions[0]]
        for a in angles_with_transitions[1:]:
            if a - cur[-1] <= 0.5 + 1e-9:
                cur.append(a)
            else:
                clusters.append((cur[0], cur[-1]))
                cur = [a]
        clusters.append((cur[0], cur[-1]))
        lines.append(f"  transition angle clusters: {clusters}")
    if angles_without:
        # report compactly: first few and last few
        lines.append(f"  angles WITHOUT any transition: {len(angles_without)}/{n}")
        lines.append(f"    first: {angles_without[:5]}, last: {angles_without[-5:]}")
    lines.append("")
    lines.append("Edge-margin separation (second_min - min) over the path:")
    lines.append(f"  overall min  = {overall_min_sep:.6e} m")
    lines.append(f"  overall mean = {overall_mean_sep:.6e} m")
    lines.append("")
    lines.append("Interpretation guidance:")
    lines.append("  - If V2-V0 dominates >95% globally, the response is effectively")
    lines.append("    single-edge governed, with V1-V2 appearing only near specific")
    lines.append("    path points or specific angles.")
    lines.append("  - If V1-V2 occupancy grows near the threshold (36 deg), it indicates")
    lines.append("    the limiting edge is transitioning, and the response curve is")
    lines.append("    becoming a lower envelope of two edges.")
    lines.append("  - Very small separation (min_separation << 1 mm) means the two edges")
    lines.append("    are close to tied, making the limiting edge sensitive to small")
    lines.append("    perturbations; treat those points as near-tie cases, not as")
    lines.append("    proof of a real transition.")
    lines.append("")
    (results_dir / "experiment_summary.txt").write_text("\n".join(lines))

    # --- Plot 1: limiting edge distribution (heatmap of occupancy per angle) ---
    dts = np.array([r["delta_theta_deg"] for r in rows])
    occ = np.zeros((3, n))
    for i, r in enumerate(rows):
        occ[0, i] = r["pct_V0V1"]
        occ[1, i] = r["pct_V1V2"]
        occ[2, i] = r["pct_V2V0"]
    fig, ax = plt.subplots(figsize=(11, 4))
    im = ax.imshow(occ, aspect="auto", cmap="viridis",
                   extent=[dts[0], dts[-1], 2.5, -0.5], origin="upper")
    ax.set_yticks([0, 1, 2])
    ax.set_yticklabels(["V0-V1", "V1-V2", "V2-V0"])
    ax.set_xlabel("delta_theta (deg)")
    ax.set_title("exp_017 — limiting-edge occupancy (% of path points)")
    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label("occupancy (%)")
    fig.tight_layout()
    fig.savefig(results_dir / "limiting_edge_distribution.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: occupancy vs angle ---
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(dts, [r["pct_V0V1"] for r in rows], label="V0-V1", color="navy")
    ax.plot(dts, [r["pct_V1V2"] for r in rows], label="V1-V2", color="darkgreen")
    ax.plot(dts, [r["pct_V2V0"] for r in rows], label="V2-V0", color="crimson")
    ax.set_xlabel("delta_theta (deg)")
    ax.set_ylabel("occupancy (% of path points)")
    ax.set_title("exp_017 — edge occupancy vs angle")
    ax.set_xticks(np.arange(0, 41, 5))
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "edge_occupancy_vs_angle.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_017 completed.", flush=True)
    print(f"  global occupancy: V0-V1={100.0*total_v0v1/grand_total:.2f}%  "
          f"V1-V2={100.0*total_v1v2/grand_total:.2f}%  "
          f"V2-V0={100.0*total_v2v0/grand_total:.2f}%", flush=True)
    print(f"  total transitions along path: {total_transitions}", flush=True)
    print(f"  angles with >=1 transition: {len(angles_with_transitions)}/{n}", flush=True)
    print(f"  overall min separation: {overall_min_sep:.6e} m", flush=True)
    print(f"  overall mean separation: {overall_mean_sep:.6e} m", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
