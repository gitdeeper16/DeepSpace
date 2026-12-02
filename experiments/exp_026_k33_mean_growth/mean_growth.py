"""
exp_026 — K-3.3 mean-margin growth characterization
Reads exp_025 response_characterization.csv (69 points).
Computes local slope, monotonicity, curvature, boundary behavior.
Outputs:
  results/growth_analysis.csv
  results/summary.txt
  results/mean_margin_growth.png
  results/local_slope.png
  results/curvature.png
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

EXP25_CSV = Path("../exp_025_k33_response_characterization/results/response_characterization.csv")


def load_exp25():
    rows = []
    with open(EXP25_CSV) as f:
        r = csv.DictReader(f)
        for row in r:
            if row["status"] == "OK":
                rows.append({
                    "delta_r": float(row["delta_r_m"]),
                    "min_margin": float(row["min_margin"]),
                    "mean_margin": float(row["mean_margin"]),
                })
    return rows


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    if not EXP25_CSV.exists():
        print(f"ERROR: {EXP25_CSV} not found.", flush=True); return
    rows = load_exp25()
    n = len(rows)
    print(f"Loaded {n} valid points from exp_025.", flush=True)

    ds = np.array([r["delta_r"] for r in rows])
    mm = np.array([r["mean_margin"] for r in rows])

    # --- Local slope (central differences, forward/backward at ends) ---
    slope = np.empty(n)
    for k in range(n):
        if k == 0:
            slope[k] = (mm[1] - mm[0]) / (ds[1] - ds[0])
        elif k == n - 1:
            slope[k] = (mm[k] - mm[k-1]) / (ds[k] - ds[k-1])
        else:
            slope[k] = (mm[k+1] - mm[k-1]) / (ds[k+1] - ds[k-1])

    # --- Second derivative (curvature) ---
    curvature = np.empty(n)
    for k in range(n):
        if k == 0:
            curvature[k] = (slope[1] - slope[0]) / (ds[1] - ds[0])
        elif k == n - 1:
            curvature[k] = (slope[k] - slope[k-1]) / (ds[k] - ds[k-1])
        else:
            curvature[k] = (slope[k+1] - slope[k-1]) / (ds[k+1] - ds[k-1])

    # --- Monotonicity check ---
    diffs = np.diff(mm)
    all_increasing = bool(np.all(diffs > 0))
    any_decreasing = bool(np.any(diffs < 0))

    # --- Fit comparison: linear, quadratic, cubic ---
    lin = np.polyfit(ds, mm, 1)
    quad = np.polyfit(ds, mm, 2)
    cub = np.polyfit(ds, mm, 3)
    lin_res = np.sum((np.polyval(lin, ds) - mm) ** 2)
    quad_res = np.sum((np.polyval(quad, ds) - mm) ** 2)
    cub_res = np.sum((np.polyval(cub, ds) - mm) ** 2)

    # --- Write CSV ---
    with open(results_dir / "growth_analysis.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "mean_margin", "local_slope", "curvature"])
        for k in range(n):
            w.writerow([f"{ds[k]:.4f}", f"{mm[k]:.6f}",
                        f"{slope[k]:+.6f}", f"{curvature[k]:+.6f}"])

    # --- Summary ---
    lines = []
    lines.append("exp_026 — K-3.3 mean-margin growth characterization")
    lines.append(f"Source: exp_025 response_characterization.csv ({n} valid points)")
    lines.append(f"delta_r range: {ds[0]:.4f} .. {ds[-1]:.4f} m")
    lines.append("")
    lines.append("Range and growth:")
    lines.append(f"  mean_margin start = {mm[0]:.6f} m")
    lines.append(f"  mean_margin end   = {mm[-1]:.6f} m")
    lines.append(f"  total increase    = {mm[-1] - mm[0]:+.6f} m ({(mm[-1]-mm[0])/mm[0]*100:+.2f}%)")
    lines.append(f"  monotone increasing: {all_increasing}")
    lines.append(f"  any decrease:        {any_decreasing}")
    lines.append("")
    lines.append("Local slope (mm per 1 mm delta_r):")
    lines.append(f"  slope at start = {slope[0]*1000:.6f} (mm/m)")
    lines.append(f"  slope at end   = {slope[-1]*1000:.6f} (mm/m)")
    lines.append(f"  slope mean     = {np.mean(slope)*1000:.6f} (mm/m)")
    lines.append(f"  slope std      = {np.std(slope)*1000:.6f} (mm/m)")
    lines.append("")
    lines.append("Fit quality (SSE, lower is better):")
    lines.append(f"  linear    SSE = {lin_res:.6e}")
    lines.append(f"  quadratic SSE = {quad_res:.6e}")
    lines.append(f"  cubic     SSE = {cub_res:.6e}")
    lines.append("")
    lines.append("Dominant behavior (based on lowest SSE):")
    best = min([("linear", lin_res), ("quadratic", quad_res), ("cubic", cub_res)],
               key=lambda x: x[1])
    lines.append(f"  best fit: {best[0]}")
    lines.append("")
    lines.append("Near-boundary behavior (last 5 points):")
    for k in range(max(0, n-5), n):
        lines.append(f"  delta_r={ds[k]:.4f}  mean={mm[k]:+.6f}  "
                     f"slope={slope[k]*1000:+.6f} mm/m")
    lines.append("")
    (results_dir / "summary.txt").write_text("\n".join(lines))

    # --- Plot 1: mean margin with fits ---
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(ds, mm, marker="o", label="mean_margin (data)", color="navy")
    ax.plot(ds, np.polyval(lin, ds), linestyle="--", label="linear fit", color="darkgreen")
    ax.plot(ds, np.polyval(quad, ds), linestyle=":", label="quadratic fit", color="darkorange")
    ax.plot(ds, np.polyval(cub, ds), linestyle="-.", label="cubic fit", color="crimson", alpha=0.6)
    ax.set_xlabel("delta_r (m)")
    ax.set_ylabel("mean_margin (m)")
    ax.set_title("exp_026 — mean_margin growth and fits")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "mean_margin_growth.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: local slope ---
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(ds, slope * 1000, marker=".", color="crimson")
    ax.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    ax.set_xlabel("delta_r (m)")
    ax.set_ylabel("d(mean_margin)/d(delta_r) (mm/m)")
    ax.set_title("exp_026 — local slope of mean_margin")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(results_dir / "local_slope.png", dpi=120)
    plt.close(fig)

    # --- Plot 3: curvature ---
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(ds, curvature * 1e6, marker=".", color="purple")
    ax.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    ax.set_xlabel("delta_r (m)")
    ax.set_ylabel("d2(mean_margin)/d(delta_r)2 (1e-6 per m^2)")
    ax.set_title("exp_026 — curvature of mean_margin")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(results_dir / "curvature.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_026 completed.", flush=True)
    print(f"  mean_margin: {mm[0]:.6f} -> {mm[-1]:.6f} "
          f"({(mm[-1]-mm[0])*1000:+.3f} mm, {(mm[-1]-mm[0])/mm[0]*100:+.2f}%)",
          flush=True)
    print(f"  monotone increasing: {all_increasing}", flush=True)
    print(f"  best fit: {best[0]} (SSE = {best[1]:.3e})", flush=True)
    print(f"  slope start/end: {slope[0]*1000:.4f} / {slope[-1]*1000:.4f} mm/m",
          flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
