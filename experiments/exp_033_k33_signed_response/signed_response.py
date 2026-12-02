"""
exp_033 — K-3.3 signed symmetry-breaking response
delta_r fixed at 0.10 m. delta_alpha swept from -0.10 to +0.10 (step 0.005).
Reports: symmetry residual, min/mean margin, branch counts (A, B, AB),
limiting-edge distribution, geometric validity.
Outputs:
  results/signed_symmetry_response.csv
  results/margin_response.csv
  results/branch_count_vs_alpha.csv
  results/symmetry_residuals.csv
  results/summary.json
  results/margin_vs_alpha.png
  results/residual_vs_alpha.png
  results/branch_count_vs_alpha.png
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
TOL_DEG = 2.0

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


def find_boundaries(contacts, com_xy, pair, n_scan=360):
    i, j = pair
    phis = np.linspace(0, 2 * np.pi, n_scan, endpoint=False)
    diffs = np.empty(n_scan)
    for k, phi in enumerate(phis):
        com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(phi), np.sin(phi)])
        m = all_edge_margins(com_k, contacts)
        diffs[k] = m[i] - m[j]
    roots = []
    for k in range(n_scan):
        k2 = (k + 1) % n_scan
        d1, d2 = diffs[k], diffs[k2]
        if d1 * d2 < 0:
            lo, hi = phis[k], phis[k2]
            if hi < lo:
                hi += 2 * np.pi
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(mid), np.sin(mid)])
                mm = all_edge_margins(com_k, contacts)
                dm = mm[i] - mm[j]
                if d1 * dm <= 0:
                    hi = mid
                else:
                    lo = mid
                    d1 = dm
            phi_r = 0.5 * (lo + hi) % (2 * np.pi)
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(phi_r), np.sin(phi_r)])
            m = all_edge_margins(com_k, contacts)
            vals = sorted(m.values())
            active = (abs(m[i] - vals[0]) < 1e-12) or (abs(m[j] - vals[0]) < 1e-12)
            roots.append({"phi_deg": float(np.rad2deg(phi_r)), "active": active})
    return roots


def mirror_phi(phi, axis):
    return (2.0 * axis - phi) % 360.0


def angular_dist(a, b):
    d = abs(a - b)
    return min(d, 360.0 - d)


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()

    delta_alphas = np.round(np.arange(-0.10, 0.10 + 1e-9, 0.005), 4)
    print(f"exp_033: {len(delta_alphas)} alpha values (signed)", flush=True)

    residual_rows = []
    margin_rows = []
    branch_rows = []
    edge_rows = []
    validity_rows = []

    for k, da in enumerate(delta_alphas):
        rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
        rover = apply_lateral_offset(rover, delta_alpha=float(da), contact_index=0)
        contacts = rover["contact_points"]

        if not is_geometrically_valid(contacts):
            validity_rows.append((f"{da:.4f}", "INVALID"))
            residual_rows.append((f"{da:.4f}", "", ""))
            margin_rows.append((f"{da:.4f}", "", ""))
            branch_rows.append((f"{da:.4f}", "", "", ""))
            edge_rows.append((f"{da:.4f}", "", "", ""))
            continue

        validity_rows.append((f"{da:.4f}", "VALID"))

        pair_A = (EDGES[0], EDGES[1])
        pair_B = (EDGES[1], EDGES[2])
        pair_AB = (EDGES[0], EDGES[2])

        roots_A = find_boundaries(contacts, com_xy, pair_A)
        roots_B = find_boundaries(contacts, com_xy, pair_B)
        roots_AB = find_boundaries(contacts, com_xy, pair_AB)
        A_active = [r["phi_deg"] for r in roots_A if r["active"]]
        B_active = [r["phi_deg"] for r in roots_B if r["active"]]
        AB_active = [r["phi_deg"] for r in roots_AB if r["active"]]

        # Symmetry residual (mirror A -> B)
        residuals = []
        for phi_a in A_active:
            phi_a_m = mirror_phi(phi_a, AXIS_DEG)
            if B_active:
                nearest_b = min(B_active, key=lambda x: angular_dist(phi_a_m, x))
                residuals.append(angular_dist(phi_a_m, nearest_b))
        mean_res = float(np.mean(residuals)) if residuals else None
        max_res = float(np.max(residuals)) if residuals else None
        residual_rows.append((f"{da:.4f}",
                              f"{mean_res:.4f}" if mean_res is not None else "",
                              f"{max_res:.4f}" if max_res is not None else ""))

        # Margins over path
        argmin_counts = {lab: 0 for lab in EDGE_LABELS}
        margins_arr = np.empty(PATH_STEPS)
        for step in range(PATH_STEPS):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = all_edge_margins(com_k, contacts)
            j = int(np.argmin([m[lab] for lab in EDGES]))
            argmin_counts[EDGE_LABELS[j]] += 1
            margins_arr[step] = min(m.values())
        s = sim.summarize(margins_arr)
        margin_rows.append((f"{da:.4f}",
                            f"{s['min']:+.6f}", f"{s['mean']:+.6f}"))
        edge_rows.append((f"{da:.4f}",
                          argmin_counts["V0-V1"],
                          argmin_counts["V1-V2"],
                          argmin_counts["V2-V0"]))
        branch_rows.append((f"{da:.4f}", len(A_active), len(B_active), len(AB_active)))

        if (k + 1) % 5 == 0 or (k + 1) == len(delta_alphas):
            print(f"  progress: {k+1}/{len(delta_alphas)}", flush=True)

    # --- CSV 1: signed_symmetry_response ---
    with open(results_dir / "signed_symmetry_response.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "valid", "mean_residual_deg", "max_residual_deg"])
        for r in validity_rows:
            idx = validity_rows.index(r)
            w.writerow([r[0], r[1],
                        residual_rows[idx][1],
                        residual_rows[idx][2]])

    # --- CSV 2: margin_response ---
    with open(results_dir / "margin_response.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "min_margin", "mean_margin"])
        for r in margin_rows:
            w.writerow(r)

    # --- CSV 3: branch_count_vs_alpha ---
    with open(results_dir / "branch_count_vs_alpha.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "branch_A", "branch_B", "branch_AB"])
        for r in branch_rows:
            w.writerow(r)

    # --- CSV 4: symmetry_residuals ---
    with open(results_dir / "symmetry_residuals.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "mean_residual_deg", "max_residual_deg"])
        for r in residual_rows:
            w.writerow(r)

    # --- summary.json ---
    valid = [(float(r[0]), float(r[1]), float(r[2]))
             for r in residual_rows if r[1]]
    valid_m = [(float(r[0]), float(r[1]), float(r[2]))
               for r in margin_rows if r[1]]
    valid_b = [(float(r[0]), int(r[1]), int(r[2]), int(r[3]))
               for r in branch_rows if r[1]]

    # Symmetry of response: compare +alpha vs -alpha
    asym_min = []
    asym_mean = []
    asym_res = []
    if valid_m:
        mm = {d: (mn, me) for d, mn, me in valid_m}
        for d, mn, me in valid_m:
            if -d in mm:
                asym_min.append(abs(mn - mm[-d][0]))
                asym_mean.append(abs(me - mm[-d][1]))
    if valid:
        rr = {d: (mn, mx) for d, mn, mx in valid}
        for d, mn, mx in valid:
            if -d in rr:
                asym_res.append(abs(mn - rr[-d][0]))

    summary = {
        "delta_r_base": DELTA_R_BASE,
        "axis_deg": AXIS_DEG,
        "delta_alpha_range": [float(delta_alphas[0]), float(delta_alphas[-1])],
        "n_valid": len(valid_m),
        "n_invalid": len([r for r in validity_rows if r[1] == "INVALID"]),
        "min_margin_range": [float(min(r[1] for r in valid_m)),
                              float(max(r[1] for r in valid_m))] if valid_m else None,
        "mean_margin_range": [float(min(r[2] for r in valid_m)),
                               float(max(r[2] for r in valid_m))] if valid_m else None,
        "residual_range": [float(min(r[1] for r in valid)),
                            float(max(r[1] for r in valid))] if valid else None,
        "branch_A_range": [min(r[1] for r in valid_b),
                            max(r[1] for r in valid_b)] if valid_b else None,
        "branch_B_range": [min(r[2] for r in valid_b),
                            max(r[2] for r in valid_b)] if valid_b else None,
        "branch_AB_range": [min(r[3] for r in valid_b),
                             max(r[3] for r in valid_b)] if valid_b else None,
        "symmetry_around_alpha_0": {
            "min_margin_asym_max": float(np.max(asym_min)) if asym_min else None,
            "mean_margin_asym_max": float(np.max(asym_mean)) if asym_mean else None,
            "residual_asym_max": float(np.max(asym_res)) if asym_res else None,
        },
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: margins vs alpha ---
    if valid_m:
        ds = np.array([x[0] for x in valid_m])
        mns = np.array([x[1] for x in valid_m])
        mes = np.array([x[2] for x in valid_m])
        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(ds, mns, marker="o", label="min_margin", color="navy")
        ax.plot(ds, mes, marker="s", linestyle="--", label="mean_margin", color="darkgreen")
        ax.axvline(0.0, color="black", linestyle=":", linewidth=0.8)
        ax.set_xlabel("delta_alpha (m)")
        ax.set_ylabel("stability margin (m)")
        ax.set_title("exp_033 — min/mean margin vs signed lateral offset")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "margin_vs_alpha.png", dpi=120)
        plt.close(fig)

    # --- Plot 2: residual vs alpha ---
    if valid:
        ds = np.array([x[0] for x in valid])
        res = np.array([x[1] for x in valid])
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(ds, res, marker="o", color="crimson")
        ax.axvline(0.0, color="black", linestyle=":", linewidth=0.8)
        ax.set_xlabel("delta_alpha (m)")
        ax.set_ylabel("mean symmetry residual (deg)")
        ax.set_title("exp_033 — symmetry residual vs signed lateral offset")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(results_dir / "residual_vs_alpha.png", dpi=120)
        plt.close(fig)

    # --- Plot 3: branch counts ---
    if valid_b:
        ds = np.array([x[0] for x in valid_b])
        bA = np.array([x[1] for x in valid_b])
        bB = np.array([x[2] for x in valid_b])
        bAB = np.array([x[3] for x in valid_b])
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(ds, bA, marker="o", label="branch A", color="navy")
        ax.plot(ds, bB, marker="s", label="branch B", color="darkgreen")
        ax.plot(ds, bAB, marker="^", label="branch AB", color="crimson")
        ax.axvline(0.0, color="black", linestyle=":", linewidth=0.8)
        ax.set_xlabel("delta_alpha (m)")
        ax.set_ylabel("active branch count")
        ax.set_title("exp_033 — active branch counts vs signed lateral offset")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "branch_count_vs_alpha.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_033 completed.", flush=True)
    print(f"  valid: {summary['n_valid']}, invalid: {summary['n_invalid']}", flush=True)
    print(f"  min_margin range: {summary['min_margin_range']}", flush=True)
    print(f"  mean_margin range: {summary['mean_margin_range']}", flush=True)
    print(f"  residual range: {summary['residual_range']}", flush=True)
    print(f"  branch A range: {summary['branch_A_range']}", flush=True)
    print(f"  branch B range: {summary['branch_B_range']}", flush=True)
    print(f"  branch AB range: {summary['branch_AB_range']}", flush=True)
    sym = summary["symmetry_around_alpha_0"]
    print(f"  symmetry about alpha=0: "
          f"min_asym={sym['min_margin_asym_max']}, "
          f"mean_asym={sym['mean_margin_asym_max']}, "
          f"residual_asym={sym['residual_asym_max']}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
