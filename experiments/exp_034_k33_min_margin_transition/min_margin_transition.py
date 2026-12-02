"""
exp_034 — K-3.3 minimum-margin transition localization
delta_alpha: 0.045 to 0.070 m, step 0.001 (26 values)
delta_r fixed at 0.10 m.
Outputs:
  results/transition_localization.csv
  results/summary.json
  results/min_margin_zoom.png
  results/limiting_edge_zoom.png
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


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    com_xy = base_rover["com_xy"].copy()

    delta_alphas = np.round(np.arange(0.045, 0.070 + 1e-9, 0.001), 4)
    print(f"exp_034: {len(delta_alphas)} alpha values, 0.045..0.070 m, step 0.001",
          flush=True)

    rows = []
    for k, da in enumerate(delta_alphas):
        rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
        rover = apply_lateral_offset(rover, delta_alpha=float(da), contact_index=0)
        contacts = rover["contact_points"]

        if not is_geometrically_valid(contacts):
            rows.append((f"{da:.4f}", "INVALID", "", "", "", ""))
            continue

        # Path analysis
        margins_arr = np.empty(PATH_STEPS)
        argmin_counts = {lab: 0 for lab in EDGE_LABELS}
        per_edge_min = {lab: +1e9 for lab in EDGE_LABELS}
        for step in range(PATH_STEPS):
            t = 2.0 * np.pi * step / PATH_STEPS
            com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
            m = all_edge_margins(com_k, contacts)
            margins_arr[step] = min(m.values())
            j = int(np.argmin([m[lab] for lab in EDGES]))
            argmin_counts[EDGE_LABELS[j]] += 1
            for i, lab in enumerate(EDGE_LABELS):
                if m[EDGES[i]] < per_edge_min[lab]:
                    per_edge_min[lab] = m[EDGES[i]]

        s = sim.summarize(margins_arr)
        # Dominant limiting edge
        dom = max(argmin_counts, key=argmin_counts.get)

        rows.append((f"{da:.4f}", "OK",
                     f"{s['min']:+.6f}", f"{s['mean']:+.6f}",
                     dom, f"{argmin_counts[dom]}"))

        if (k + 1) % 5 == 0 or (k + 1) == len(delta_alphas):
            print(f"  progress: {k+1}/{len(delta_alphas)}  "
                  f"alpha={da:.4f}  min={s['min']:+.6f}  "
                  f"edge={dom}", flush=True)

    # --- CSV ---
    with open(results_dir / "transition_localization.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_alpha_m", "status", "min_margin", "mean_margin",
                    "dominant_edge", "dominant_count"])
        for r in rows:
            w.writerow(r)

    # --- Find first decrease from baseline ---
    valid = [(float(r[0]), float(r[2]), float(r[3]), r[4])
             for r in rows if r[1] == "OK"]
    baseline_min = valid[0][1] if valid else None
    first_decrease = None
    for d, mn, me, dom in valid:
        if abs(mn - baseline_min) > 1e-9:
            first_decrease = (d, mn, me, dom)
            break

    # --- Limiting edge check: does it change across the transition? ---
    edges = [r[3] for r in valid]
    unique_edges = sorted(set(edges))
    edge_changed = len(unique_edges) > 1

    # --- Summary ---
    summary = {
        "delta_r_base": DELTA_R_BASE,
        "delta_alpha_range": [float(delta_alphas[0]), float(delta_alphas[-1])],
        "n_points": len(delta_alphas),
        "baseline_min_margin": baseline_min,
        "baseline_mean_margin": valid[0][2] if valid else None,
        "first_decrease": {
            "delta_alpha": first_decrease[0] if first_decrease else None,
            "min_margin": first_decrease[1] if first_decrease else None,
            "mean_margin": first_decrease[2] if first_decrease else None,
            "dominant_edge": first_decrease[3] if first_decrease else None,
        } if first_decrease else None,
        "limiting_edges_observed": unique_edges,
        "limiting_edge_changed": edge_changed,
        "min_margin_at_max_alpha": valid[-1][1] if valid else None,
        "mean_margin_at_max_alpha": valid[-1][2] if valid else None,
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: min_margin zoom ---
    if valid:
        ds = np.array([x[0] for x in valid])
        mns = np.array([x[1] for x in valid])
        mes = np.array([x[2] for x in valid])
        fig, ax = plt.subplots(figsize=(10, 4.5))
        ax.plot(ds, mns * 1000, marker="o", label="min_margin", color="navy")
        ax.plot(ds, mes * 1000, marker="s", linestyle="--",
                label="mean_margin", color="darkgreen")
        if first_decrease:
            ax.axvline(first_decrease[0], color="red", linestyle=":",
                       label=f"first decrease: alpha={first_decrease[0]:.3f} m")
        ax.set_xlabel("delta_alpha (m)")
        ax.set_ylabel("margin (mm)")
        ax.set_title("exp_034 — min/mean margin near the transition (zoom)")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "min_margin_zoom.png", dpi=120)
        plt.close(fig)

        # --- Plot 2: limiting edge dominance ---
        fig, ax = plt.subplots(figsize=(10, 3.5))
        counts_v0v1 = []
        counts_v1v2 = []
        counts_v2v0 = []
        ds_list = []
        for r in rows:
            if r[1] != "OK":
                continue
            ds_list.append(float(r[0]))
            da = float(r[0])
            rover = apply_k33_radial(base_rover, delta_r=DELTA_R_BASE, contact_index=0)
            rover = apply_lateral_offset(rover, delta_alpha=da, contact_index=0)
            contacts = rover["contact_points"]
            cnt = {lab: 0 for lab in EDGE_LABELS}
            for step in range(PATH_STEPS):
                t = 2.0 * np.pi * step / PATH_STEPS
                com_k = com_xy + PATH_AMPLITUDE * np.array([np.cos(t), np.sin(t)])
                m = all_edge_margins(com_k, contacts)
                j = int(np.argmin([m[lab] for lab in EDGES]))
                cnt[EDGE_LABELS[j]] += 1
            counts_v0v1.append(cnt["V0-V1"])
            counts_v1v2.append(cnt["V1-V2"])
            counts_v2v0.append(cnt["V2-V0"])

        fig, ax = plt.subplots(figsize=(10, 4))
        ax.stackplot(ds_list, counts_v0v1, counts_v1v2, counts_v2v0,
                     labels=["V0-V1", "V1-V2", "V2-V0"],
                     colors=["navy", "darkgreen", "crimson"], alpha=0.6)
        ax.set_xlabel("delta_alpha (m)")
        ax.set_ylabel("argmin count over path")
        ax.set_title("exp_034 — limiting edge distribution near the transition")
        ax.legend(fontsize=8, loc="upper right")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(results_dir / "limiting_edge_zoom.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_034 completed.", flush=True)
    print(f"  baseline min_margin: {baseline_min:.6f} m", flush=True)
    if first_decrease:
        print(f"  first decrease at delta_alpha = {first_decrease[0]:.4f} m", flush=True)
        print(f"    min_margin = {first_decrease[1]:.6f} m", flush=True)
        print(f"    dominant edge = {first_decrease[3]}", flush=True)
    else:
        print("  no decrease observed in the range", flush=True)
    print(f"  limiting edges observed: {unique_edges}", flush=True)
    print(f"  limiting edge changed: {edge_changed}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
