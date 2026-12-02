"""
exp_024 — K-3.3 geometric validity boundary localization
Refine the geometric validity limit around delta_r = 0.350 m.
Bisection on validity only (no stability simulation needed).
Outputs:
  results/refinement.csv
  results/summary.txt
  results/validity_boundary.png
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim


def polygon_metrics(contacts):
    pts = np.asarray(contacts, dtype=float)[:, :2]
    n = pts.shape[0]
    x, y = pts[:, 0], pts[:, 1]
    signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
    edges = [np.linalg.norm(pts[(i + 1) % n] - pts[i]) for i in range(n)]
    return float(signed_area), float(min(edges)), float(max(edges))


def is_geometrically_valid(contacts, base_radius=0.25):
    area, emin, emax = polygon_metrics(contacts)
    if area <= 1e-9:
        return False, "non_positive_area"
    if emin <= 1e-6:
        return False, "degenerate_edge"
    if emax > 3.0 * base_radius:
        return False, "excessive_span"
    return True, "ok"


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


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)

    # Coarse scan around 0.350
    print("Coarse scan 0.300..0.400 step 0.001...", flush=True)
    rows = []
    last_valid = None
    first_invalid = None
    first_invalid_reason = None
    for k in range(301):  # 0.300 to 0.400 step 0.001
        d = 0.300 + 0.001 * k
        rover_p = apply_k33_radial(base_rover, delta_r=d, contact_index=0)
        valid, reason = is_geometrically_valid(rover_p["contact_points"])
        rows.append((f"{d:.3f}", "VALID" if valid else "INVALID", reason))
        if valid:
            last_valid = d
        elif first_invalid is None:
            first_invalid = d
            first_invalid_reason = reason
        if (k + 1) % 50 == 0 or (k + 1) == 301:
            print(f"  progress: {k+1}/301", flush=True)

    # Bisection to refine to 0.0001
    print("Bisection refinement to 0.0001...", flush=True)
    lo = last_valid if last_valid is not None else 0.300
    hi = first_invalid if first_invalid is not None else 0.400
    bisect_rows = []
    if first_invalid is not None:
        for it in range(20):
            mid = 0.5 * (lo + hi)
            rover_p = apply_k33_radial(base_rover, delta_r=mid, contact_index=0)
            valid, reason = is_geometrically_valid(rover_p["contact_points"])
            bisect_rows.append((f"{mid:.5f}", "VALID" if valid else "INVALID", reason))
            if valid:
                lo = mid
            else:
                hi = mid
        delta_r_crit = 0.5 * (lo + hi)
    else:
        delta_r_crit = None

    # --- CSV ---
    with open(results_dir / "refinement.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "status", "reason"])
        for r in rows:
            w.writerow(r)
        for r in bisect_rows:
            w.writerow(r)

    # --- Summary ---
    lines = []
    lines.append("exp_024 — K-3.3 geometric validity boundary localization")
    lines.append("Coarse scan: 0.300..0.400 m, step 0.001")
    lines.append(f"Last valid in coarse scan:    {last_valid:.3f} m")
    lines.append(f"First invalid in coarse scan: {first_invalid:.3f} m ({first_invalid_reason})")
    lines.append("")
    lines.append("Bisection refinement (20 iterations, resolution 0.0001):")
    if delta_r_crit is not None:
        lines.append(f"  delta_r_crit = {delta_r_crit:.5f} m")
        lines.append(f"  last valid:    {lo:.5f} m")
        lines.append(f"  first invalid: {hi:.5f} m")
        lines.append(f"  bracket width: {hi - lo:.6f} m")
    lines.append("")
    lines.append("Bisection trace:")
    for r in bisect_rows:
        lines.append(f"  delta_r={r[0]}  {r[1]}  ({r[2]})")
    lines.append("")
    (results_dir / "summary.txt").write_text("\n".join(lines))

    # --- Plot ---
    ds = [float(r[0]) for r in rows if r[1] == "VALID"]
    ds_inv = [float(r[0]) for r in rows if r[1] == "INVALID"]
    if ds:
        fig, ax = plt.subplots(figsize=(10, 3.5))
        ax.scatter(ds, [1] * len(ds), color="green", marker="o", label="valid")
        if ds_inv:
            ax.scatter(ds_inv, [0] * len(ds_inv), color="red", marker="x", label="invalid")
        if delta_r_crit is not None:
            ax.axvline(delta_r_crit, color="black", linestyle="--",
                       label=f"delta_r_crit = {delta_r_crit:.4f} m")
        ax.set_yticks([0, 1])
        ax.set_yticklabels(["INVALID", "VALID"])
        ax.set_xlabel("delta_r (m)")
        ax.set_title("exp_024 — geometric validity boundary (coarse scan)")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "validity_boundary.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_024 completed.", flush=True)
    print(f"  last valid:    {last_valid:.3f} m", flush=True)
    print(f"  first invalid: {first_invalid:.3f} m ({first_invalid_reason})", flush=True)
    if delta_r_crit is not None:
        print(f"  delta_r_crit = {delta_r_crit:.5f} m (bisection)", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
