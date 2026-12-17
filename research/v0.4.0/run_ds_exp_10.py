"""
DS-EXP-10 — Navigation Output Suitability (A5-R1..R4)

Waypoint-following test on ADVIO-15.
- Waypoints sampled from GT every 0.5 m arc-length.
- Tolerance: 0.5 m.
- Platforms: ARCore, ARKit, both Umeyama-aligned to GT.

Outputs:
  docs/v0.4.0/figures/DS10_fig01_waypoint_distances.png
  docs/v0.4.0/figures/DS10_fig02_waypoint_map.png
  docs/v0.4.0/DS-EXP-10_summary.csv
  docs/v0.4.0/DS-EXP-10_perwaypoint.csv
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path("data/advio/advio-15")
OUT  = Path("docs/v0.4.0")
FIG  = OUT / "figures"
FIG.mkdir(parents=True, exist_ok=True)

COLS = ["t", "x", "y", "z", "qw", "qx", "qy", "qz"]

ar = pd.read_csv(BASE / "pixel" / "arcore.csv", header=None, names=COLS)
ak = pd.read_csv(BASE / "iphone" / "arkit.csv", header=None, names=COLS)
gt = pd.read_csv(BASE / "ground-truth" / "pose.csv", header=None, names=COLS)

start = max(ar.t.min(), ak.t.min(), gt.t.min())
end   = min(ar.t.max(), ak.t.max(), gt.t.max())
ak_in = ak[(ak.t >= start) & (ak.t <= end)].reset_index(drop=True)
t = ak_in.t.to_numpy()

def interp3(df):
    return np.column_stack([
        np.interp(t, df.t, df.x),
        np.interp(t, df.t, df.y),
        np.interp(t, df.t, df.z),
    ])

ar_xyz = interp3(ar)
ak_xyz = ak_in[["x","y","z"]].to_numpy()
gt_xyz = interp3(gt)

def umeyama(src, dst):
    mu_s = src.mean(axis=0); mu_d = dst.mean(axis=0)
    sc = src - mu_s; dc = dst - mu_d
    Sigma = (dc.T @ sc) / len(src)
    U, _, Vt = np.linalg.svd(Sigma)
    S = np.eye(3)
    if np.linalg.det(U) * np.linalg.det(Vt) < 0:
        S[2, 2] = -1
    R = U @ S @ Vt
    tt = mu_d - R @ mu_s
    return R, tt

def align(pts, R, tt):
    return (R @ pts.T).T + tt

R_ar, t_ar = umeyama(ar_xyz, gt_xyz)
ar_aligned = align(ar_xyz, R_ar, t_ar)

R_ak, t_ak = umeyama(ak_xyz, gt_xyz)
ak_aligned = align(ak_xyz, R_ak, t_ak)

# GT arc-length parametrization
diff = np.diff(gt_xyz, axis=0)
arc = np.concatenate([[0.0], np.cumsum(np.linalg.norm(diff, axis=1))])

# Waypoints every 0.5 m
wp_arc = np.arange(0.5, arc[-1], 0.5)
wp_xyz = np.column_stack([
    np.interp(wp_arc, arc, gt_xyz[:,0]),
    np.interp(wp_arc, arc, gt_xyz[:,1]),
    np.interp(wp_arc, arc, gt_xyz[:,2]),
])
N_wp = len(wp_xyz)

def min_dist_to_waypoints(platform_xyz):
    d = np.linalg.norm(
        platform_xyz[:, None, :] - wp_xyz[None, :, :], axis=2)
    return d.min(axis=0)

d_ar = min_dist_to_waypoints(ar_aligned)
d_ak = min_dist_to_waypoints(ak_aligned)

TOL = 0.5
passed_ar = d_ar <= TOL
passed_ak = d_ak <= TOL

summary = pd.DataFrame([
    {
        "platform": "ARCore",
        "n_waypoints": N_wp,
        "pass_rate": float(passed_ar.mean()),
        "mean_min_dist_m": float(d_ar.mean()),
        "median_min_dist_m": float(np.median(d_ar)),
        "worst_min_dist_m": float(d_ar.max()),
        "tolerance_m": TOL,
    },
    {
        "platform": "ARKit",
        "n_waypoints": N_wp,
        "pass_rate": float(passed_ak.mean()),
        "mean_min_dist_m": float(d_ak.mean()),
        "median_min_dist_m": float(np.median(d_ak)),
        "worst_min_dist_m": float(d_ak.max()),
        "tolerance_m": TOL,
    },
])
summary.to_csv(OUT / "DS-EXP-10_summary.csv", index=False)

perwaypoint = pd.DataFrame({
    "waypoint_idx": np.arange(N_wp),
    "waypoint_arc_m": wp_arc,
    "wp_x": wp_xyz[:,0], "wp_y": wp_xyz[:,1], "wp_z": wp_xyz[:,2],
    "min_dist_arcore_m": d_ar,
    "min_dist_arkit_m": d_ak,
    "passed_arcore": passed_ar,
    "passed_arkit": passed_ak,
})
perwaypoint.to_csv(OUT / "DS-EXP-10_perwaypoint.csv", index=False)

# Fig 01: per-waypoint min distances
fig, ax = plt.subplots(figsize=(9, 4))
x = np.arange(N_wp)
ax.bar(x - 0.2, d_ar, width=0.4, label="ARCore", color="#4C72B0")
ax.bar(x + 0.2, d_ak, width=0.4, label="ARKit",  color="#DD8452")
ax.axhline(TOL, color="red", linestyle="--", linewidth=1, label=f"tolerance = {TOL} m")
ax.set_xlabel("waypoint index")
ax.set_ylabel("min distance to waypoint [m]")
ax.set_title("DS-EXP-10 Fig 01 — Per-waypoint minimum distance (0.5 m spacing, 0.5 m tol.)")
ax.grid(alpha=0.3, axis="y")
ax.legend()
fig.tight_layout()
fig.savefig(FIG / "DS10_fig01_waypoint_distances.png", dpi=150)
plt.close(fig)

# Fig 02: top-down map
fig, ax = plt.subplots(figsize=(7, 6))
ax.plot(gt_xyz[:,0], gt_xyz[:,1], "k-", linewidth=1.2, label="GT", alpha=0.6)
ax.plot(ar_aligned[:,0], ar_aligned[:,1], color="#4C72B0", linewidth=1.0,
        alpha=0.85, label="ARCore (aligned)")
ax.plot(ak_aligned[:,0], ak_aligned[:,1], color="#DD8452", linewidth=1.0,
        alpha=0.85, label="ARKit (aligned)")
ax.scatter(wp_xyz[:,0], wp_xyz[:,1], s=40, c="red", marker="x",
           label=f"GT waypoints (n={N_wp})", zorder=5)
ax.set_xlabel("x [m]")
ax.set_ylabel("y [m]")
ax.set_title("DS-EXP-10 Fig 02 — Top-down map (aligned to GT)")
ax.axis("equal")
ax.grid(alpha=0.3)
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(FIG / "DS10_fig02_waypoint_map.png", dpi=150)
plt.close(fig)

print("=" * 72)
print("DS-EXP-10 — NAVIGATION OUTPUT SUITABILITY")
print("=" * 72)
print(f"Common window: {start:.3f} -> {end:.3f} s   ({len(t)} samples)")
print(f"GT arc length: {arc[-1]:.3f} m")
print(f"Waypoints: {N_wp} (spacing 0.5 m)")
print(f"Tolerance: {TOL} m")
print()
for row in summary.itertuples(index=False):
    print(f"{row.platform}")
    print(f"  pass rate           = {row.pass_rate*100:.2f}%  ({int(round(row.pass_rate*N_wp))}/{N_wp})")
    print(f"  mean min distance   = {row.mean_min_dist_m:.4f} m")
    print(f"  median min distance = {row.median_min_dist_m:.4f} m")
    print(f"  worst min distance  = {row.worst_min_dist_m:.4f} m")
    print()
print("Saved:")
print(f"  {OUT/'DS-EXP-10_summary.csv'}")
print(f"  {OUT/'DS-EXP-10_perwaypoint.csv'}")
print(f"  {FIG/'DS10_fig01_waypoint_distances.png'}")
print(f"  {FIG/'DS10_fig02_waypoint_map.png'}")
