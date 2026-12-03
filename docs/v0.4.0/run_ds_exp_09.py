"""
DS-EXP-09 — Estimator Comparison Baseline (A2-R2)

Formalizes ARCore and ARKit as external state estimators against
ADVIO GT on advio-15. Reuses DS-EXP-07/08 data. No new data, no
new estimator.

Outputs:
  docs/v0.4.0/figures/DS09_fig01_position_error_timeseries.png
  docs/v0.4.0/figures/DS09_fig02_inter_estimator_difference.png
  docs/v0.4.0/DS-EXP-09_summary.csv
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.interpolate import interp1d

BASE = Path("data/advio/advio-15")
OUT  = Path("docs/v0.4.0")
FIG  = OUT / "figures"
FIG.mkdir(parents=True, exist_ok=True)

COLS = ["t", "x", "y", "z", "qw", "qx", "qy", "qz"]

ar = pd.read_csv(BASE / "pixel" / "arcore.csv", header=None, names=COLS)
ak = pd.read_csv(BASE / "iphone" / "arkit.csv", header=None, names=COLS)
gt = pd.read_csv(BASE / "ground-truth" / "pose.csv", header=None, names=COLS)

# Common window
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
ak_xyz = ak_in[["x", "y", "z"]].to_numpy()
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

# ---- Estimator vs GT -------------------------------------------------
R_ar, t_ar = umeyama(ar_xyz, gt_xyz)
ar_aligned = align(ar_xyz, R_ar, t_ar)
err_ar = np.linalg.norm(ar_aligned - gt_xyz, axis=1)

R_ak, t_ak = umeyama(ak_xyz, gt_xyz)
ak_aligned = align(ak_xyz, R_ak, t_ak)
err_ak = np.linalg.norm(ak_aligned - gt_xyz, axis=1)

# ---- Inter-estimator difference (ARCore vs ARKit) --------------------
R_ia, t_ia = umeyama(ar_xyz, ak_xyz)
ar_to_ak = align(ar_xyz, R_ia, t_ia)
err_inter = np.linalg.norm(ar_to_ak - ak_xyz, axis=1)

# ---- Summary ---------------------------------------------------------
def stats(err):
    return {
        "mean":   float(err.mean()),
        "median": float(np.median(err)),
        "rmse":   float(np.sqrt((err**2).mean())),
        "max":    float(err.max()),
        "final":  float(err[-1]),
    }

s_ar = stats(err_ar)
s_ak = stats(err_ak)
s_in = stats(err_inter)

summary = pd.DataFrame([
    {"estimator": "ARCore vs GT", **s_ar},
    {"estimator": "ARKit vs GT",  **s_ak},
    {"estimator": "ARCore vs ARKit", **s_in},
])
summary.to_csv(OUT / "DS-EXP-09_summary.csv", index=False)

# ---- Fig 01: position error vs GT -----------------------------------
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(t, err_ar, label=f"ARCore vs GT  (mean={s_ar['mean']:.3f} m)", linewidth=1.4)
ax.plot(t, err_ak, label=f"ARKit  vs GT  (mean={s_ak['mean']:.3f} m)", linewidth=1.4)
ax.set_xlabel("time [s]")
ax.set_ylabel("position error after Umeyama [m]")
ax.set_title("DS-EXP-09 Fig 01 — Estimator vs GT position error")
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(FIG / "DS09_fig01_position_error_timeseries.png", dpi=150)
plt.close(fig)

# ---- Fig 02: inter-estimator difference -----------------------------
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(t, err_inter, color="#8B4513",
        label=f"ARCore vs ARKit (mean={s_in['mean']:.3f} m)", linewidth=1.4)
ax.set_xlabel("time [s]")
ax.set_ylabel("inter-estimator difference after Umeyama [m]")
ax.set_title("DS-EXP-09 Fig 02 — Inter-estimator difference")
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(FIG / "DS09_fig02_inter_estimator_difference.png", dpi=150)
plt.close(fig)

# ---- Console report -------------------------------------------------
print("=" * 72)
print("DS-EXP-09 — ESTIMATOR COMPARISON BASELINE")
print("=" * 72)
print(f"Common window: {start:.3f} -> {end:.3f} s   ({len(t)} samples)")
print()
for label, s in [("ARCore vs GT", s_ar), ("ARKit vs GT", s_ak), ("ARCore vs ARKit", s_in)]:
    print(f"{label}")
    print(f"  mean   = {s['mean']:.4f} m")
    print(f"  median = {s['median']:.4f} m")
    print(f"  rmse   = {s['rmse']:.4f} m")
    print(f"  max    = {s['max']:.4f} m")
    print(f"  final  = {s['final']:.4f} m")
    print()
print("Saved:")
print(f"  {OUT/'DS-EXP-09_summary.csv'}")
print(f"  {FIG/'DS09_fig01_position_error_timeseries.png'}")
print(f"  {FIG/'DS09_fig02_inter_estimator_difference.png'}")
