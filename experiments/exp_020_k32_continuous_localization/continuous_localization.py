"""
exp_020 — K-3.2 continuous transition localization
For each angle, solve m_i(phi) = m_j(phi) for all pairs (i<j) on the
circular path (phi in [0, 2*pi)), by bisection on the sign of the difference.
Then classify each root as effective transition (limiting edge changes) or
non-effective tie (the third edge still governs).
Outputs:
  results/continuous_transitions.csv
  results/transition_root_residuals.csv
  results/transition_pattern_verification.csv
  results/sampled_vs_continuous.csv
  results/continuous_transition_map.png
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
EXP18_PATTERN_CSV = Path("../exp_018_k32_transition_geometry/results/transition_patterns.csv")
EXP19_LOC_CSV = Path("../exp_019_k32_resolution_convergence/results/transition_location_convergence.csv")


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


def edge_distances_at(com_k, contacts):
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


def com_at_phi(com_xy, phi_rad):
    return com_xy + PATH_AMPLITUDE * np.array([np.cos(phi_rad), np.sin(phi_rad)])


def find_ties_for_pair(contacts, com_xy, pair, n_scan=720):
    """
    Scan phi in [0, 2pi) for sign changes of (m_i - m_j), then bisect.
    Returns list of (phi_root, residual) where residual = |m_i - m_j| at root.
    """
    i, j = pair
    phis = np.linspace(0, 2 * np.pi, n_scan, endpoint=False)
    diffs = np.empty(n_scan, dtype=float)
    for k, phi in enumerate(phis):
        m = edge_distances_at(com_at_phi(com_xy, phi), contacts)
        diffs[k] = m[i] - m[j]

    roots = []
    for k in range(n_scan):
        k2 = (k + 1) % n_scan
        d1, d2 = diffs[k], diffs[k2]
        if d1 == 0.0:
            roots.append((phis[k], 0.0))
            continue
        if d1 * d2 < 0.0:
            phi_lo, phi_hi = phis[k], phis[k2]
            if phi_hi < phi_lo:
                phi_hi += 2 * np.pi
            # bisection
            for _ in range(80):
                mid = 0.5 * (phi_lo + phi_hi)
                m_mid = edge_distances_at(com_at_phi(com_xy, mid), contacts)
                dm = m_mid[i] - m_mid[j]
                if d1 * dm <= 0:
                    phi_hi = mid
                else:
                    phi_lo = mid
                    d1 = dm
            phi_r = 0.5 * (phi_lo + phi_hi) % (2 * np.pi)
            m_r = edge_distances_at(com_at_phi(com_xy, phi_r), contacts)
            roots.append((phi_r, abs(m_r[i] - m_r[j])))
    return roots


def limiting_edge_at(contacts, com_xy, phi_rad):
    m = edge_distances_at(com_at_phi(com_xy, phi_rad), contacts)
    return min(m, key=m.get), m


def classify_transition(contacts, com_xy, phi_root, pair):
    """
    A tie between edges i,j is an effective transition if, at phi_root±epsilon,
    the limiting edge changes between i and j (and the third edge does not govern).
    """
    eps = 1e-4
    lim_minus, _ = limiting_edge_at(contacts, com_xy, (phi_root - eps) % (2 * np.pi))
    lim_plus, _ = limiting_edge_at(contacts, com_xy, (phi_root + eps) % (2 * np.pi))
    i, j = pair
    if lim_minus == i and lim_plus == j:
        return True, f"{i[0]}-{i[1]}", f"{j[0]}-{j[1]}"
    if lim_minus == j and lim_plus == i:
        return True, f"{j[0]}-{j[1]}", f"{i[0]}-{i[1]}"
    return False, None, None


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    contacts_nom = base_rover["contact_points"].copy()
    com_xy = base_rover["com_xy"].copy()
    delta_thetas = np.arange(0.0, 40.0 + 1e-9, 0.5)
    n = len(delta_thetas)

    labels = [("V0", "V1"), ("V1", "V2"), ("V2", "V0")]
    pairs = [(labels[i], labels[j]) for i in range(3) for j in range(i+1, 3)]

    print(f"exp_020: {n} angles, {len(pairs)} edge pairs, bisection on phi", flush=True)

    cont_rows = []
    residual_rows = []
    pattern_counts = {}
    effective_total = 0
    non_effective_total = 0

    for k_dt, dt in enumerate(delta_thetas):
        contacts = rotate_contact_around_centroid(contacts_nom, 0, float(dt))
        for pair in pairs:
            roots = find_ties_for_pair(contacts, com_xy, pair)
            for phi_r, resid in roots:
                effective, from_e, to_e = classify_transition(
                    contacts, com_xy, phi_r, pair)
                phi_deg = np.rad2deg(phi_r)
                if effective:
                    effective_total += 1
                    key = (from_e, to_e)
                    pattern_counts[key] = pattern_counts.get(key, 0) + 1
                else:
                    non_effective_total += 1
                row = {
                    "delta_theta_deg": float(dt),
                    "phi_rad": phi_r,
                    "phi_deg": phi_deg,
                    "pair_i": f"{pair[0][0]}-{pair[0][1]}",
                    "pair_j": f"{pair[1][0]}-{pair[1][1]}",
                    "residual_m": resid,
                    "effective": effective,
                    "from_edge": from_e if effective else "",
                    "to_edge": to_e if effective else "",
                }
                cont_rows.append(row)
                residual_rows.append(row)
        if (k_dt + 1) % 10 == 0 or (k_dt + 1) == n:
            print(f"  progress: {k_dt+1}/{n}", flush=True)

    # --- CSV 1: continuous_transitions (only effective) ---
    with open(results_dir / "continuous_transitions.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "phi_deg", "from_edge", "to_edge",
                    "residual_m"])
        for r in cont_rows:
            if r["effective"]:
                w.writerow([f"{r['delta_theta_deg']:.1f}",
                            f"{r['phi_deg']:.6f}",
                            r["from_edge"], r["to_edge"],
                            f"{r['residual_m']:.6e}"])

    # --- CSV 2: root residuals (all ties, effective or not) ---
    with open(results_dir / "transition_root_residuals.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "phi_deg", "pair_i", "pair_j",
                    "residual_m", "effective"])
        for r in residual_rows:
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        f"{r['phi_deg']:.6f}",
                        r["pair_i"], r["pair_j"],
                        f"{r['residual_m']:.6e}",
                        "yes" if r["effective"] else "no"])

    # --- CSV 3: pattern verification vs exp_018 ---
    exp18_patterns = {}
    if EXP18_PATTERN_CSV.exists():
        with open(EXP18_PATTERN_CSV) as f:
            r = csv.DictReader(f)
            for row in r:
                exp18_patterns[(row["from_edge"], row["to_edge"])] = int(row["count"])

    with open(results_dir / "transition_pattern_verification.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pattern", "exp_018_count", "exp_020_effective_count", "match"])
        all_p = set(exp18_patterns.keys()) | set(pattern_counts.keys())
        for p in sorted(all_p):
            e18 = exp18_patterns.get(p, 0)
            e20 = pattern_counts.get(p, 0)
            w.writerow([f"{p[0]} -> {p[1]}", e18, e20, "yes" if e18 == e20 else "no"])

    # --- CSV 4: sampled vs continuous (locations) ---
    # Match each continuous root to the nearest sampled transition (within same angle)
    sampled = {}
    if EXP19_LOC_CSV.exists():
        with open(EXP19_LOC_CSV) as f:
            r = csv.DictReader(f)
            for row in r:
                if int(row["resolution"]) == 1600:
                    d = float(row["delta_theta_deg"])
                    sampled.setdefault(d, []).append(
                        (float(row["path_angle_deg"]), row["from_edge"], row["to_edge"]))

    with open(results_dir / "sampled_vs_continuous.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "continuous_phi_deg",
                    "nearest_sampled_phi_deg", "angular_diff_deg",
                    "from_edge", "to_edge"])
        for r in cont_rows:
            if not r["effective"]:
                continue
            d = round(float(r["delta_theta_deg"]), 1)
            cands = sampled.get(d, [])
            if not cands:
                continue
            # nearest by angular distance on the circle
            best = None
            best_dist = None
            for s_phi, s_from, s_to in cands:
                diff = abs(r["phi_deg"] - s_phi)
                diff = min(diff, 360.0 - diff)
                if best_dist is None or diff < best_dist:
                    best_dist = diff
                    best = (s_phi, s_from, s_to)
            if best is not None:
                w.writerow([f"{d:.1f}", f"{r['phi_deg']:.6f}",
                            f"{best[0]:.6f}", f"{best_dist:.6f}",
                            r["from_edge"], r["to_edge"]])

    # --- Summary ---
    # RMS residual
    all_res = np.array([r["residual_m"] for r in cont_rows])
    n_eff = sum(1 for r in cont_rows if r["effective"])
    n_non = len(cont_rows) - n_eff

    # Compute RMS of sampled vs continuous angular differences
    diffs = []
    if EXP19_LOC_CSV.exists():
        for r in cont_rows:
            if not r["effective"]:
                continue
            d = round(float(r["delta_theta_deg"]), 1)
            cands = sampled.get(d, [])
            if not cands:
                continue
            best_dist = None
            for s_phi, _, _ in cands:
                diff = abs(r["phi_deg"] - s_phi)
                diff = min(diff, 360.0 - diff)
                if best_dist is None or diff < best_dist:
                    best_dist = diff
            if best_dist is not None:
                diffs.append(best_dist)

    lines = []
    lines.append("exp_020 — K-3.2 continuous transition localization")
    lines.append(f"Angles: {n} (0..40 deg, step 0.5)")
    lines.append(f"Path: circular, amplitude = {PATH_AMPLITUDE} m")
    lines.append("Method: bisection on (m_i - m_j) over phi in [0, 2pi)")
    lines.append("")
    lines.append("Root solving:")
    lines.append(f"  total ties found (all pairs): {len(cont_rows)}")
    lines.append(f"  effective transitions:       {n_eff}")
    lines.append(f"  non-effective ties:          {n_non}")
    if len(all_res) > 0:
        lines.append(f"  residual: min={np.min(all_res):.3e} m, "
                     f"mean={np.mean(all_res):.3e} m, "
                     f"max={np.max(all_res):.3e} m")
    lines.append("")
    lines.append("Pattern verification vs exp_018 (sampled):")
    for p in sorted(set(exp18_patterns.keys()) | set(pattern_counts.keys())):
        e18 = exp18_patterns.get(p, 0)
        e20 = pattern_counts.get(p, 0)
        status = "match" if e18 == e20 else f"diff={e20-e18:+d}"
        lines.append(f"  {p[0]} -> {p[1]}: exp_018={e18}, exp_020={e20}, {status}")
    lines.append("")
    if diffs:
        d_arr = np.array(diffs)
        lines.append("Sampled vs continuous locations (nearest match):")
        lines.append(f"  mean |delta_phi| = {np.mean(d_arr):.6e} deg")
        lines.append(f"  max  |delta_phi| = {np.max(d_arr):.6e} deg")
        lines.append(f"  The expected sampling error at resolution 1600 is 360/1600 = 0.225 deg.")
    lines.append("")
    lines.append("Success criteria check:")
    lines.append(f"  Reproduce 208 transitions? -> effective = {n_eff} "
                 f"({'YES' if n_eff == 208 else 'NO; see pattern table'})")
    lines.append("  Match 4 patterns? -> see table above")
    lines.append(f"  Locations converge? -> see mean/max |delta_phi|")
    lines.append("")
    (results_dir / "experiment_summary.txt").write_text("\n".join(lines))

    # --- Plot: continuous transition map ---
    eff = [r for r in cont_rows if r["effective"]]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6),
                                    gridspec_kw={"width_ratios": [1, 1]})

    # Left: polar positions of effective transitions
    palette = {"V0-V1": "navy", "V1-V2": "darkgreen", "V2-V0": "crimson"}
    for r in eff:
        ax1.scatter(np.deg2rad(r["phi_deg"]), r["delta_theta_deg"],
                    s=4, color=palette.get(r["to_edge"], "grey"), alpha=0.4)
    ax1.set_xlabel("phi on path (rad)")
    ax1.set_ylabel("delta_theta (deg)")
    ax1.set_title("effective transition positions")
    ax1.grid(True, alpha=0.3)

    # Right: pattern verification bar chart
    pats = sorted(set(exp18_patterns.keys()) | set(pattern_counts.keys()))
    x = np.arange(len(pats))
    e18v = [exp18_patterns.get(p, 0) for p in pats]
    e20v = [pattern_counts.get(p, 0) for p in pats]
    ax2.bar(x - 0.2, e18v, width=0.4, label="exp_018", color="steelblue")
    ax2.bar(x + 0.2, e20v, width=0.4, label="exp_020", color="crimson")
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"{p[0]}\n->{p[1]}" for p in pats], fontsize=7)
    ax2.set_ylabel("count")
    ax2.set_title("pattern counts: sampled vs continuous")
    ax2.legend(fontsize=8)
    ax2.grid(True, alpha=0.3, axis="y")

    fig.tight_layout()
    fig.savefig(results_dir / "continuous_transition_map.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_020 completed.", flush=True)
    print(f"  effective transitions: {n_eff}", flush=True)
    print(f"  non-effective ties:    {n_non}", flush=True)
    print(f"  residual mean/max: {np.mean(all_res):.3e} / {np.max(all_res):.3e} m",
          flush=True)
    print(f"  pattern counts:", flush=True)
    for p in sorted(pattern_counts.keys(), key=lambda k: -pattern_counts[k]):
        print(f"    {p[0]} -> {p[1]}: {pattern_counts[p]}", flush=True)
    if diffs:
        print(f"  sampled vs continuous: mean |dphi| = {np.mean(diffs):.3e} deg, "
              f"max = {np.max(diffs):.3e} deg", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
