"""
DS-EXP-08 — Temporal Localization of 3D Divergence

Goal: locate WHEN the three trajectories diverge, and trace how pairwise
3D gaps evolve over time. Anchored at start point (translation only removed,
no rotation). Rotation is explicitly NOT applied — this is a divergence-location
analysis, not an alignment-quality analysis.

Inputs : advio_3d_consistency.csv (from DS-EXP-07)
Outputs: advio_3d_divergence.csv, per-window divergence table, rate table
"""

import numpy as np
import pandas as pd

d = pd.read_csv("advio_3d_consistency.csv")
t = d.t.to_numpy()

ar = d[["arcore_x","arcore_y","arcore_z"]].to_numpy()
ak = d[["arkit_x","arkit_y","arkit_z"]].to_numpy()
gt = d[["gt_x","gt_y","gt_z"]].to_numpy()

# Anchor at first sample — translation only, no rotation
ar0 = ar - ar[0]
ak0 = ak - ak[0]
gt0 = gt - gt[0]

# Pairwise 3D distances between trajectories (start-anchored)
d_ar_ak = np.linalg.norm(ar0 - ak0, axis=1)
d_ar_gt = np.linalg.norm(ar0 - gt0, axis=1)
d_ak_gt = np.linalg.norm(ak0 - gt0, axis=1)

print("=" * 78)
print("DS-EXP-08 — TEMPORAL LOCALIZATION OF 3D DIVERGENCE")
print("=" * 78)
print(f"Samples: {len(t)}")
print(f"Interval: {t[0]:.3f} -> {t[-1]:.3f} s")
print()
print("(Anchor: first sample, translation-only. No rotation applied.)")
print()

# ---------------------------------------------------------------------------
# Global statistics
# ---------------------------------------------------------------------------
def stat_block(label, series):
    print(f"{label}")
    print(f"  initial = {series[0]:.4f} m")
    print(f"  final   = {series[-1]:.4f} m")
    print(f"  mean    = {series.mean():.4f} m")
    print(f"  median  = {np.median(series):.4f} m")
    print(f"  max     = {series.max():.4f} m  @ t={t[np.argmax(series)]:.2f}s")
    print(f"  min     = {series.min():.4f} m  @ t={t[np.argmin(series)]:.2f}s")
    print()

print("PAIRWISE 3D GAP — GLOBAL")
print("-" * 78)
stat_block("ARCore <-> ARKit", d_ar_ak)
stat_block("ARCore <-> GT",    d_ar_gt)
stat_block("ARKit  <-> GT",    d_ak_gt)

# ---------------------------------------------------------------------------
# Gap rate (d(gap)/dt) — how fast each pairwise distance changes
# ---------------------------------------------------------------------------
dt = np.diff(t)
rate_ar_ak = np.diff(d_ar_ak) / dt
rate_ar_gt = np.diff(d_ar_gt) / dt
rate_ak_gt = np.diff(d_ak_gt) / dt

print("GAP RATE d(gap)/dt — SUMMARY")
print("-" * 78)
print(f"{'pair':<18}{'mean':>10}{'std':>10}{'max|rate|':>12}{'@t':>8}")
for label, r in [
    ("ARCore <-> ARKit", rate_ar_ak),
    ("ARCore <-> GT",    rate_ar_gt),
    ("ARKit  <-> GT",    rate_ak_gt),
]:
    i = int(np.argmax(np.abs(r)))
    print(
        f"{label:<18}"
        f"{r.mean():>+10.4f}"
        f"{r.std():>10.4f}"
        f"{r[i]:>+12.4f}"
        f"{t[i]:>8.2f}"
    )
print()

# ---------------------------------------------------------------------------
# 10-second windows: gap growth and shrink per pair
# ---------------------------------------------------------------------------
print("10-SECOND WINDOW DIVERGENCE")
print("-" * 78)
print(f"{'Window':<14}{'AR-AK':>10}{'AR-GT':>10}{'AK-GT':>10}"
      f"{'dAR-AK':>10}{'dAR-GT':>10}{'dAK-GT':>10}")
for w in range(6):
    a = t[0] + 10*w
    b = min(a + 10, t[-1])
    mask = (t >= a) & (t < b)
    if mask.sum() < 2:
        continue
    def ends(series):
        z = series[mask]
        return z[0], z[-1]
    g_aa0, g_aa1 = ends(d_ar_ak)
    g_ag0, g_ag1 = ends(d_ar_gt)
    g_kg0, g_kg1 = ends(d_ak_gt)
    print(
        f"{a:5.1f}-{b:5.1f}s"
        f"{g_aa1:>10.3f}{g_ag1:>10.3f}{g_kg1:>10.3f}"
        f"{g_aa1-g_aa0:>+10.3f}{g_ag1-g_ag0:>+10.3f}{g_kg1-g_kg0:>+10.3f}"
    )
print()

# ---------------------------------------------------------------------------
# 1-second windows in the final period (40–52s)
# ---------------------------------------------------------------------------
print("FINAL PERIOD — 1-SECOND DIVERGENCE")
print("-" * 78)
print(f"{'Window':<10}{'AR-AK':>10}{'AR-GT':>10}{'AK-GT':>10}"
      f"{'dAR-AK':>10}{'dAR-GT':>10}{'dAK-GT':>10}")
for sec in range(40, 52):
    mask = (t >= sec) & (t < sec + 1)
    if mask.sum() < 2:
        continue
    def ends(series):
        z = series[mask]
        return z[0], z[-1]
    g_aa0, g_aa1 = ends(d_ar_ak)
    g_ag0, g_ag1 = ends(d_ar_gt)
    g_kg0, g_kg1 = ends(d_ak_gt)
    print(
        f"{sec:02d}-{sec+1:02d}s"
        f"{g_aa1:>10.3f}{g_ag1:>10.3f}{g_kg1:>10.3f}"
        f"{g_aa1-g_aa0:>+10.3f}{g_ag1-g_ag0:>+10.3f}{g_kg1-g_kg0:>+10.3f}"
    )
print()

# ---------------------------------------------------------------------------
# Top-10 largest |rate| events per pair, with timestamps
# ---------------------------------------------------------------------------
print("TOP-10 |RATE| EVENTS PER PAIR")
print("-" * 78)
for label, r in [
    ("ARCore <-> ARKit", rate_ar_ak),
    ("ARCore <-> GT",    rate_ar_gt),
    ("ARKit  <-> GT",    rate_ak_gt),
]:
    idx = np.argsort(np.abs(r))[::-1][:10]
    print(f"{label}:")
    for i in idx:
        print(f"  t={t[i]:6.2f}s  d(gap)/dt = {r[i]:+8.4f} m/s")
    print()

# ---------------------------------------------------------------------------
# Save
# ---------------------------------------------------------------------------
pd.DataFrame({
    "t": t,
    "gap_ar_ak": d_ar_ak,
    "gap_ar_gt": d_ar_gt,
    "gap_ak_gt": d_ak_gt,
    "rate_ar_ak": np.concatenate([[np.nan], rate_ar_ak]),
    "rate_ar_gt": np.concatenate([[np.nan], rate_ar_gt]),
    "rate_ak_gt": np.concatenate([[np.nan], rate_ak_gt]),
}).to_csv("advio_3d_divergence.csv", index=False)

print("Saved: advio_3d_divergence.csv")
