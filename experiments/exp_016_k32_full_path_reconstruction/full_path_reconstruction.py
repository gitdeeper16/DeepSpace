"""
exp_016 — K-3.2 full-path geometric reconstruction
Reconstruct min_margin over the full 200-step circular path (radius 0.05)
using INDEPENDENT geometry (signed distance to edges), and compare to exp_013.
No change to K-3.2 setup. No re-running of earlier experiments.
Outputs:
  results/full_path_reconstruction.csv
  results/pointwise_margin_comparison.csv
  results/reconstruction_error.csv
  results/threshold_comparison.csv
  results/reconstruction_verification.png
  results/verification_summary.txt
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim

EXP13_CSV = Path("../exp_013_k32_response_curve/results/response_curve.csv")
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


def margin_at_point_independent(com_k, contacts):
    """Independent min_margin using signed distances to all 3 edges."""
    x, y = contacts[:, 0], contacts[:, 1]
    signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
    flip = 1.0 if signed_area > 0 else -1.0
    n = contacts.shape[0]
    ds = []
    for i in range(n):
        a = contacts[i]
        b = contacts[(i + 1) % n]
        ds.append(flip * signed_distance(com_k, a, b))
    return min(ds), ds


def reconstruct_full_path(contacts, com_xy, amplitude, steps):
    """Replicate sim.run_simulation circular path, but with independent geometry."""
    margins = np.empty(steps, dtype=float)
    limiting_edges_count = {("V0", "V1"): 0, ("V1", "V2"): 0, ("V2", "V0"): 0}
    edge_labels = [("V0", "V1"), ("V1", "V2"), ("V2", "V0")]
    for k in range(steps):
        t = 2.0 * np.pi * k / steps
        com_k = com_xy + amplitude * np.array([np.cos(t), np.sin(t)])
        m, ds = margin_at_point_independent(com_k, contacts)
        margins[k] = m
        # limiting edge at this step
        j = int(np.argmin(ds))
        limiting_edges_count[edge_labels[j]] += 1
    # Determine dominant limiting edge across the path
    dominant = max(limiting_edges_count, key=limiting_edges_count.get)
    return margins, limiting_edges_count, dominant


def load_exp13():
    table = {}
    with open(EXP13_CSV) as f:
        r = csv.DictReader(f)
        for row in r:
            th = float(row["delta_theta_deg"])
            table[th] = (float(row["min_margin_m"]), float(row["mean_margin_m"]))
    return table


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    if not EXP13_CSV.exists():
        print(f"ERROR: {EXP13_CSV} not found.", flush=True); return
    exp13 = load_exp13()
    print(f"Loaded {len(exp13)} points from exp_013.", flush=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    contacts_nom = base_rover["contact_points"].copy()
    com_xy = base_rover["com_xy"].copy()

    delta_thetas = np.arange(0.0, 40.0 + 1e-9, 0.5)
    rows = []
    for dt in delta_thetas:
        contacts = rotate_contact_around_centroid(contacts_nom, 0, float(dt))
        margins, counts, dominant = reconstruct_full_path(
            contacts, com_xy, PATH_AMPLITUDE, PATH_STEPS)
        min_g = float(np.min(margins))
        mean_g = float(np.mean(margins))
        m13_min, m13_mean = exp13.get(round(float(dt), 1), (None, None))
        rows.append({
            "delta_theta_deg": float(dt),
            "min_margin_exp013": m13_min,
            "mean_margin_exp013": m13_mean,
            "min_margin_geom": min_g,
            "mean_margin_geom": mean_g,
            "error_min": (m13_min - min_g) if m13_min is not None else None,
            "error_mean": (m13_mean - mean_g) if m13_mean is not None else None,
            "dominant_limiting_edge": f"{dominant[0]}-{dominant[1]}",
            "count_V0V1": counts[("V0", "V1")],
            "count_V1V2": counts[("V1", "V2")],
            "count_V2V0": counts[("V2", "V0")],
        })
        if (len(rows) % 20) == 0 or len(rows) == len(delta_thetas):
            print(f"  progress: {len(rows)}/{len(delta_thetas)}", flush=True)

    # --- CSV 1: full_path_reconstruction ---
    with open(results_dir / "full_path_reconstruction.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "min_margin_geom", "mean_margin_geom",
                    "dominant_limiting_edge",
                    "count_V0V1", "count_V1V2", "count_V2V0"])
        for r in rows:
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        f"{r['min_margin_geom']:+.6f}",
                        f"{r['mean_margin_geom']:+.6f}",
                        r["dominant_limiting_edge"],
                        r["count_V0V1"], r["count_V1V2"], r["count_V2V0"]])

    # --- CSV 2: pointwise comparison ---
    with open(results_dir / "pointwise_margin_comparison.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg",
                    "min_exp013", "min_geom", "error_min",
                    "mean_exp013", "mean_geom", "error_mean",
                    "limiting_edge_exp013", "limiting_edge_geom"])
        # exp_014 limiting edge was V2-V0 everywhere; mark for cross-check.
        for r in rows:
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        f"{r['min_margin_exp013']:+.6f}" if r['min_margin_exp013'] is not None else "",
                        f"{r['min_margin_geom']:+.6f}",
                        f"{r['error_min']:+.6e}" if r['error_min'] is not None else "",
                        f"{r['mean_margin_exp013']:+.6f}" if r['mean_margin_exp013'] is not None else "",
                        f"{r['mean_margin_geom']:+.6f}",
                        f"{r['error_mean']:+.6e}" if r['error_mean'] is not None else "",
                        "V2-V0 (from exp_014)", r["dominant_limiting_edge"]])

    # --- Error summary ---
    err_min = np.array([r["error_min"] for r in rows if r["error_min"] is not None])
    err_mean = np.array([r["error_mean"] for r in rows if r["error_mean"] is not None])
    abs_err_min = np.abs(err_min)

    with open(results_dir / "reconstruction_error.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["metric", "value"])
        w.writerow(["n_points", len(err_min)])
        w.writerow(["max_abs_error_min_m", f"{np.max(abs_err_min):.6e}"])
        w.writerow(["mean_abs_error_min_m", f"{np.mean(abs_err_min):.6e}"])
        w.writerow(["rms_error_min_m", f"{np.sqrt(np.mean(err_min**2)):.6e}"])
        w.writerow(["max_signed_error_min_m", f"{np.max(err_min):+.6e}"])
        w.writerow(["min_signed_error_min_m", f"{np.min(err_min):+.6e}"])
        w.writerow(["max_abs_error_mean_m", f"{np.max(np.abs(err_mean)):.6e}"])
        w.writerow(["mean_abs_error_mean_m", f"{np.mean(np.abs(err_mean)):.6e}"])

    # --- Threshold comparison ---
    def find_crossing(arr, thresholds):
        for k in range(len(arr) - 1):
            if arr[k] > 0 and arr[k+1] <= 0:
                frac = arr[k] / (arr[k] - arr[k+1])
                return float(thresholds[k] + frac * (thresholds[k+1] - thresholds[k]))
        return None

    exp13_margins = np.array([r["min_margin_exp013"] for r in rows])
    geom_margins = np.array([r["min_margin_geom"] for r in rows])
    exp13_cross = find_crossing(exp13_margins, delta_thetas)
    geom_cross = find_crossing(geom_margins, delta_thetas)
    crossing_diff = (abs(exp13_cross - geom_cross)
                     if exp13_cross is not None and geom_cross is not None else None)

    # Limit edge consistency
    exp13_edges = set(["V2-V0"])  # from exp_014
    geom_edges = set(r["dominant_limiting_edge"] for r in rows)
    edge_consistent = (geom_edges == exp13_edges)

    with open(results_dir / "threshold_comparison.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["metric", "value"])
        w.writerow(["exp13_crossing_deg", f"{exp13_cross:.6f}" if exp13_cross else ""])
        w.writerow(["geom_crossing_deg", f"{geom_cross:.6f}" if geom_cross else ""])
        w.writerow(["crossing_difference_deg",
                    f"{crossing_diff:.6e}" if crossing_diff is not None else ""])
        w.writerow(["exp13_limiting_edges", "V2-V0"])
        w.writerow(["geom_limiting_edges", ";".join(sorted(geom_edges))])
        w.writerow(["limiting_edge_consistent", str(edge_consistent)])

    # --- Summary ---
    lines = []
    lines.append("exp_016 — K-3.2 full-path geometric reconstruction")
    lines.append(f"Points: {len(err_min)} (0..40 deg, step 0.5)")
    lines.append(f"Path: circular, amplitude = {PATH_AMPLITUDE} m, steps = {PATH_STEPS}")
    lines.append("Sign convention and min-over-path: matched to sim.run_simulation.")
    lines.append("")
    lines.append("Error statistics (min_margin_exp013 - min_margin_geom):")
    lines.append(f"  max |error|   = {np.max(abs_err_min):.6e} m")
    lines.append(f"  mean |error|  = {np.mean(abs_err_min):.6e} m")
    lines.append(f"  RMS  error    = {np.sqrt(np.mean(err_min**2)):.6e} m")
    lines.append(f"  signed range  = [{np.min(err_min):+.6e}, {np.max(err_min):+.6e}] m")
    lines.append("")
    lines.append("Mean margin comparison:")
    lines.append(f"  max |error|   = {np.max(np.abs(err_mean)):.6e} m")
    lines.append(f"  mean |error|  = {np.mean(np.abs(err_mean)):.6e} m")
    lines.append("")
    lines.append("Threshold comparison:")
    lines.append(f"  exp_013 crossing     = {exp13_cross:.6f} deg" if exp13_cross else "  exp_013 crossing: N/A")
    lines.append(f"  geometric crossing   = {geom_cross:.6f} deg" if geom_cross else "  geometric crossing: N/A")
    if crossing_diff is not None:
        lines.append(f"  |difference|         = {crossing_diff:.6e} deg")
    lines.append("")
    lines.append("Limiting-edge consistency:")
    lines.append(f"  exp_013/014 edges: {sorted(exp13_edges)}")
    lines.append(f"  exp_016 edges:     {sorted(geom_edges)}")
    lines.append(f"  consistent:        {edge_consistent}")
    lines.append("")
    lines.append("Interpretation guidance:")
    lines.append("  - If max|error| is at float precision (order 1e-12), the full-path")
    lines.append("    geometric reconstruction EXACTLY reproduces exp_013, confirming")
    lines.append("    that the response curve is the min over the path of the signed")
    lines.append("    distance to the limiting edge V2-V0.")
    lines.append("  - If max|error| is small but nonzero (order 1e-6 or less), check")
    lines.append("    the RMS and the crossing difference; if they scale together,")
    lines.append("    the residual is likely due to float accumulation over 200 steps.")
    lines.append("  - If max|error| is large, the independent reconstruction differs")
    lines.append("    from sim.run_simulation in some structural way; the per-step")
    lines.append("    comparison in pointwise_margin_comparison.csv will show where.")
    lines.append("")
    (results_dir / "verification_summary.txt").write_text("\n".join(lines))

    # --- Plot ---
    dts = np.array([r["delta_theta_deg"] for r in rows])
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 8), sharex=True)
    ax1.plot(dts, exp13_margins, marker=".", color="navy",
             label="exp_013 (min over path)", linewidth=1.2)
    ax1.plot(dts, geom_margins, marker="x", color="crimson",
             linestyle="--", label="exp_016 (full-path reconstruction)", linewidth=1.0)
    ax1.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    if exp13_cross:
        ax1.axvline(exp13_cross, color="red", linestyle=":", linewidth=0.8,
                    label=f"exp_013 crossing = {exp13_cross:.3f}°")
    if geom_cross:
        ax1.axvline(geom_cross, color="darkorange", linestyle=":", linewidth=0.8,
                    label=f"geom crossing = {geom_cross:.3f}°")
    ax1.set_ylabel("min stability margin (m)")
    ax1.set_title("exp_016 — full-path reconstruction vs exp_013")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8)

    ax2.plot(dts, err_min, marker=".", color="darkgreen", linewidth=1.0)
    ax2.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    ax2.set_xlabel("delta_theta (deg)")
    ax2.set_ylabel("error (exp_013 - exp_016) (m)")
    ax2.set_title("pointwise reconstruction error")
    ax2.set_xticks(np.arange(0, 41, 5))
    ax2.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(results_dir / "reconstruction_verification.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_016 completed.", flush=True)
    print(f"  max |error| = {np.max(abs_err_min):.6e} m", flush=True)
    print(f"  mean |error| = {np.mean(abs_err_min):.6e} m", flush=True)
    print(f"  RMS error = {np.sqrt(np.mean(err_min**2)):.6e} m", flush=True)
    if exp13_cross is not None and geom_cross is not None:
        print(f"  exp_013 crossing = {exp13_cross:.4f} deg; "
              f"geom crossing = {geom_cross:.4f} deg; "
              f"|diff| = {crossing_diff:.4e} deg", flush=True)
    print(f"  limiting edges consistent: {edge_consistent} "
          f"(geom edges: {sorted(geom_edges)})", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
