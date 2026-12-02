"""
exp_019 — K-3.2 transition resolution convergence
For each resolution (200, 400, 800, 1600 path points), compute:
- total transitions, pattern counts, edge occupancy
- transition locations, tie errors
- transition spacing (in degrees)
- number of angles with transitions
Outputs:
  results/resolution_convergence.csv
  results/transition_counts_by_resolution.csv
  results/pattern_convergence.csv
  results/edge_occupancy_convergence.csv
  results/transition_location_convergence.csv
  results/convergence_summary.txt
  results/transition_convergence.png
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

PATH_AMPLITUDE = 0.05
RESOLUTIONS = [200, 400, 800, 1600]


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


def analyze_at_resolution(contacts, com_xy, resolution):
    """Walk the path once at the given resolution, return per-angle stats."""
    labels = [("V0", "V1"), ("V1", "V2"), ("V2", "V0")]
    counts = {l: 0 for l in labels}
    limiting_seq = []
    min_margins = np.empty(resolution, dtype=float)
    second_margins = np.empty(resolution, dtype=float)
    for k in range(resolution):
        t = 2.0 * np.pi * k / resolution
        com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
        m = margins_at(com_k, contacts)
        vals = sorted(m.values())
        min_margins[k] = vals[0]
        second_margins[k] = vals[1]
        lim = min(m, key=m.get)
        counts[lim] += 1
        limiting_seq.append(lim)

    transitions = []
    for k in range(resolution):
        prev = limiting_seq[k - 1]
        cur = limiting_seq[k]
        if cur != prev:
            prev_idx = k - 1
            t_deg = k * 360.0 / resolution
            transitions.append({
                "step": k,
                "path_angle_deg": t_deg,
                "from_edge": f"{prev[0]}-{prev[1]}",
                "to_edge": f"{cur[0]}-{cur[1]}",
                "tie_error": min(
                    second_margins[k] - min_margins[k],
                    second_margins[prev_idx] - min_margins[prev_idx]),
            })

    # spacings in degrees
    spacings_deg = []
    for i in range(1, len(transitions)):
        d = transitions[i]["path_angle_deg"] - transitions[i-1]["path_angle_deg"]
        if d < 0:
            d += 360.0
        spacings_deg.append(d)

    return {
        "counts": counts,
        "transitions": transitions,
        "spacings_deg": spacings_deg,
        "min_margins": min_margins,
    }


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    contacts_nom = base_rover["contact_points"].copy()
    com_xy = base_rover["com_xy"].copy()
    delta_thetas = np.arange(0.0, 40.0 + 1e-9, 0.5)
    n = len(delta_thetas)

    print(f"exp_019: {len(RESOLUTIONS)} resolutions x {n} angles", flush=True)
    print(f"  total evaluations: {sum(RESOLUTIONS) * n}", flush=True)

    # Per-resolution aggregated data
    per_res = {res: {
        "total_transitions": 0,
        "pattern_counts": {},
        "occupancy": {("V0","V1"): 0, ("V1","V2"): 0, ("V2","V0"): 0},
        "tie_errors": [],
        "spacings_deg": [],
        "angles_with_transitions": 0,
        "transition_locations": [],  # list of (delta_theta, path_angle, from, to)
    } for res in RESOLUTIONS}

    for k_dt, dt in enumerate(delta_thetas):
        contacts = rotate_contact_around_centroid(contacts_nom, 0, float(dt))
        for res in RESOLUTIONS:
            a = analyze_at_resolution(contacts, com_xy, res)
            d = per_res[res]
            d["total_transitions"] += len(a["transitions"])
            for l, c in a["counts"].items():
                d["occupancy"][l] += c
            for t in a["transitions"]:
                key = (t["from_edge"], t["to_edge"])
                d["pattern_counts"][key] = d["pattern_counts"].get(key, 0) + 1
                d["tie_errors"].append(t["tie_error"])
                d["transition_locations"].append({
                    "delta_theta_deg": float(dt),
                    "path_angle_deg": t["path_angle_deg"],
                    "from_edge": t["from_edge"],
                    "to_edge": t["to_edge"],
                })
            d["spacings_deg"].extend(a["spacings_deg"])
            if len(a["transitions"]) > 0:
                d["angles_with_transitions"] += 1
        if (k_dt + 1) % 10 == 0 or (k_dt + 1) == n:
            print(f"  progress: {k_dt+1}/{n}", flush=True)

    # --- CSV 1: resolution_convergence (main summary table) ---
    with open(results_dir / "resolution_convergence.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["resolution", "total_transitions", "angles_with_transitions",
                    "tie_error_min_m", "tie_error_mean_m", "tie_error_max_m",
                    "spacing_deg_min", "spacing_deg_mean", "spacing_deg_max",
                    "occupancy_V0V1_pct", "occupancy_V1V2_pct", "occupancy_V2V0_pct"])
        for res in RESOLUTIONS:
            d = per_res[res]
            total_occ = sum(d["occupancy"].values())
            te = np.array(d["tie_errors"]) if d["tie_errors"] else np.array([0.0])
            sp = np.array(d["spacings_deg"]) if d["spacings_deg"] else np.array([0.0])
            w.writerow([res, d["total_transitions"], d["angles_with_transitions"],
                        f"{np.min(te):.6e}", f"{np.mean(te):.6e}", f"{np.max(te):.6e}",
                        f"{np.min(sp):.4f}", f"{np.mean(sp):.4f}", f"{np.max(sp):.4f}",
                        f"{100.0*d['occupancy'][('V0','V1')]/total_occ:.4f}",
                        f"{100.0*d['occupancy'][('V1','V2')]/total_occ:.4f}",
                        f"{100.0*d['occupancy'][('V2','V0')]/total_occ:.4f}"])

    # --- CSV 2: transition_counts_by_resolution ---
    with open(results_dir / "transition_counts_by_resolution.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["resolution", "total_transitions", "mean_transitions_per_angle"])
        for res in RESOLUTIONS:
            d = per_res[res]
            w.writerow([res, d["total_transitions"],
                        f"{d['total_transitions']/n:.4f}"])

    # --- CSV 3: pattern_convergence ---
    all_patterns = set()
    for res in RESOLUTIONS:
        all_patterns.update(per_res[res]["pattern_counts"].keys())
    all_patterns = sorted(all_patterns)
    with open(results_dir / "pattern_convergence.csv", "w", newline="") as f:
        w = csv.writer(f)
        header = ["resolution"] + [f"{fr}->{to}" for fr, to in all_patterns]
        w.writerow(header)
        for res in RESOLUTIONS:
            row = [res]
            for p in all_patterns:
                row.append(per_res[res]["pattern_counts"].get(p, 0))
            w.writerow(row)

    # --- CSV 4: edge_occupancy_convergence ---
    with open(results_dir / "edge_occupancy_convergence.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["resolution", "pct_V0V1", "pct_V1V2", "pct_V2V0"])
        for res in RESOLUTIONS:
            d = per_res[res]
            total_occ = sum(d["occupancy"].values())
            w.writerow([res,
                        f"{100.0*d['occupancy'][('V0','V1')]/total_occ:.4f}",
                        f"{100.0*d['occupancy'][('V1','V2')]/total_occ:.4f}",
                        f"{100.0*d['occupancy'][('V2','V0')]/total_occ:.4f}"])

    # --- CSV 5: transition_location_convergence ---
    with open(results_dir / "transition_location_convergence.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["resolution", "delta_theta_deg", "path_angle_deg",
                    "from_edge", "to_edge"])
        for res in RESOLUTIONS:
            for t in per_res[res]["transition_locations"]:
                w.writerow([res, f"{t['delta_theta_deg']:.1f}",
                            f"{t['path_angle_deg']:.2f}",
                            t["from_edge"], t["to_edge"]])

    # --- Summary ---
    lines = []
    lines.append("exp_019 — K-3.2 transition resolution convergence")
    lines.append(f"Angles: {n} (0..40 deg, step 0.5)")
    lines.append(f"Path: circular, amplitude = {PATH_AMPLITUDE} m")
    lines.append(f"Resolutions compared: {RESOLUTIONS}")
    lines.append(f"Total evaluations: {sum(RESOLUTIONS) * n}")
    lines.append("")
    lines.append("Total transitions and tie error by resolution:")
    for res in RESOLUTIONS:
        d = per_res[res]
        te = np.array(d["tie_errors"]) if d["tie_errors"] else np.array([0.0])
        lines.append(f"  resolution = {res:4d}: transitions = {d['total_transitions']:4d}, "
                     f"angles with >=1 = {d['angles_with_transitions']}/{n}, "
                     f"tie_error mean = {np.mean(te):.3e} m")
    lines.append("")
    lines.append("Pattern counts by resolution:")
    for res in RESOLUTIONS:
        d = per_res[res]
        lines.append(f"  resolution = {res}:")
        for p, cnt in sorted(d["pattern_counts"].items(), key=lambda kv: -kv[1]):
            lines.append(f"    {p[0]} -> {p[1]}: {cnt}")
    lines.append("")
    lines.append("Edge occupancy by resolution (percent):")
    for res in RESOLUTIONS:
        d = per_res[res]
        total_occ = sum(d["occupancy"].values())
        lines.append(f"  resolution = {res:4d}: "
                     f"V0-V1 = {100.0*d['occupancy'][('V0','V1')]/total_occ:6.2f}%  "
                     f"V1-V2 = {100.0*d['occupancy'][('V1','V2')]/total_occ:6.2f}%  "
                     f"V2-V0 = {100.0*d['occupancy'][('V2','V0')]/total_occ:6.2f}%")
    lines.append("")
    lines.append("Spacing between transitions (degrees along the path):")
    for res in RESOLUTIONS:
        d = per_res[res]
        sp = np.array(d["spacings_deg"]) if d["spacings_deg"] else np.array([0.0])
        lines.append(f"  resolution = {res:4d}: "
                     f"min = {np.min(sp):6.2f}  mean = {np.mean(sp):6.2f}  "
                     f"max = {np.max(sp):6.2f}")
    lines.append("")
    lines.append("Convergence criteria:")
    lines.append("  - Transitions count converges: check if the sequence stabilizes.")
    lines.append("  - Pattern counts converge: check if all 4 patterns persist.")
    lines.append("  - Occupancy converges: check if V0-V1/V1-V2/V2-V0 ratios stabilize.")
    lines.append("  - Locations converge: check if path_angle_deg of transitions is stable.")
    lines.append("  - Tie error scales with resolution: should reduce as resolution grows,")
    lines.append("    confirming transitions are geometric ties, not sampling artifacts.")
    lines.append("")
    (results_dir / "convergence_summary.txt").write_text("\n".join(lines))

    # --- Plot ---
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(11, 10), sharex=True)
    res_arr = np.array(RESOLUTIONS)
    trans_arr = np.array([per_res[r]["total_transitions"] for r in RESOLUTIONS])
    ax1.plot(res_arr, trans_arr, marker="o", color="navy")
    for x, y in zip(res_arr, trans_arr):
        ax1.annotate(f"{y}", (x, y), textcoords="offset points", xytext=(6, 6))
    ax1.set_ylabel("total transitions")
    ax1.set_title("exp_019 — resolution convergence")
    ax1.grid(True, alpha=0.3)

    pct_v0v1 = [100.0 * per_res[r]["occupancy"][("V0","V1")] /
                sum(per_res[r]["occupancy"].values()) for r in RESOLUTIONS]
    pct_v1v2 = [100.0 * per_res[r]["occupancy"][("V1","V2")] /
                sum(per_res[r]["occupancy"].values()) for r in RESOLUTIONS]
    pct_v2v0 = [100.0 * per_res[r]["occupancy"][("V2","V0")] /
                sum(per_res[r]["occupancy"].values()) for r in RESOLUTIONS]
    ax2.plot(res_arr, pct_v0v1, marker="o", label="V0-V1", color="navy")
    ax2.plot(res_arr, pct_v1v2, marker="s", label="V1-V2", color="darkgreen")
    ax2.plot(res_arr, pct_v2v0, marker="^", label="V2-V0", color="crimson")
    ax2.set_ylabel("occupancy (%)")
    ax2.legend(fontsize=8)
    ax2.grid(True, alpha=0.3)

    te_means = [np.mean(per_res[r]["tie_errors"]) if per_res[r]["tie_errors"] else 0.0
                for r in RESOLUTIONS]
    ax3.plot(res_arr, te_means, marker="o", color="darkorange")
    ax3.set_ylabel("mean tie error (m)")
    ax3.set_xlabel("path resolution (points per revolution)")
    ax3.set_xscale("log")
    ax3.set_xticks(RESOLUTIONS)
    ax3.set_xticklabels([str(r) for r in RESOLUTIONS])
    ax3.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(results_dir / "transition_convergence.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_019 completed.", flush=True)
    for res in RESOLUTIONS:
        d = per_res[res]
        te = np.array(d["tie_errors"]) if d["tie_errors"] else np.array([0.0])
        print(f"  res={res:4d}: transitions={d['total_transitions']:4d}, "
              f"tie_error_mean={np.mean(te):.3e} m", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
