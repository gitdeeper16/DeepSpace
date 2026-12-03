"""
DS-EXP-02 - Track B3-E.1 - ADVIO Trajectory Comparison

Compares ARCore VO trajectory against Ground Truth trajectory
on ADVIO sequence 15 (Office 03).

This is a PILOT experiment on ONE sequence. It does not generalize.

No covariance is used (none available in arcore.csv).
NEES is DEFERRED until a documented covariance source is available.

RNG: not applicable (deterministic data).

Output:
  - trajectory_comparison.csv (per-timestep errors)
  - trajectory_summary.csv (aggregate statistics)
"""

import numpy as np
import pandas as pd
from pathlib import Path
from scipy.spatial.transform import Rotation as R
from scipy.interpolate import interp1d

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

DATA_DIR = Path("/storage/emulated/0/Download/DeepSpace/data/advio/advio-15")
ARCORE_CSV = DATA_DIR / "pixel" / "arcore.csv"
GT_CSV = DATA_DIR / "ground-truth" / "pose.csv"

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

# ---------------------------------------------------------------------------
# Load data (no header — columns are positional)
# ---------------------------------------------------------------------------

arcore_raw = pd.read_csv(ARCORE_CSV, header=None)
gt_raw = pd.read_csv(GT_CSV, header=None)

# Column names (inferred from structure):
#   col 0: timestamp (seconds)
#   col 1: x
#   col 2: y
#   col 3: z
#   col 4: qx
#   col 5: qy
#   col 6: qz
#   col 7: qw
COLS = ["t", "x", "y", "z", "qx", "qy", "qz", "qw"]

arcore_raw.columns = COLS
gt_raw.columns = COLS

print("=" * 80)
print("DS-EXP-02 - Track B3-E.1 - ADVIO Trajectory Comparison")
print("=" * 80)
print(f"Sequence: ADVIO-15 (Office 03)")
print(f"ARCore rows: {len(arcore_raw)}")
print(f"GT rows:     {len(gt_raw)}")
print()

# ---------------------------------------------------------------------------
# Time range overlap
# ---------------------------------------------------------------------------

arcore_t_min, arcore_t_max = arcore_raw["t"].min(), arcore_raw["t"].max()
gt_t_min, gt_t_max = gt_raw["t"].min(), gt_raw["t"].max()

t_start = max(arcore_t_min, gt_t_min)
t_end = min(arcore_t_max, gt_t_max)

print(f"ARCore time range: [{arcore_t_min:.3f}, {arcore_t_max:.3f}] s")
print(f"GT time range:     [{gt_t_min:.3f}, {gt_t_max:.3f}] s")
print(f"Overlap:           [{t_start:.3f}, {t_end:.3f}] s")
print(f"Overlap duration:  {t_end - t_start:.3f} s")
print()

# Filter to overlap
arcore = arcore_raw[(arcore_raw["t"] >= t_start) & (arcore_raw["t"] <= t_end)].reset_index(drop=True)
gt = gt_raw[(gt_raw["t"] >= t_start) & (gt_raw["t"] <= t_end)].reset_index(drop=True)

print(f"ARCore rows in overlap: {len(arcore)}")
print(f"GT rows in overlap:     {len(gt)}")
print()

# ---------------------------------------------------------------------------
# Interpolate GT to ARCore timestamps
# ---------------------------------------------------------------------------

gt_t = gt["t"].values
gt_xyz = gt[["x", "y", "z"]].values
gt_quat = gt[["qx", "qy", "qz", "qw"]].values

# Linear interpolation for position
interp_x = interp1d(gt_t, gt_xyz[:, 0], kind="linear", bounds_error=False, fill_value="extrapolate")
interp_y = interp1d(gt_t, gt_xyz[:, 1], kind="linear", bounds_error=False, fill_value="extrapolate")
interp_z = interp1d(gt_t, gt_xyz[:, 2], kind="linear", bounds_error=False, fill_value="extrapolate")

arcore_t = arcore["t"].values
gt_at_arcore = np.column_stack([
    interp_x(arcore_t),
    interp_y(arcore_t),
    interp_z(arcore_t),
])

# For quaternion: use nearest GT sample (Slerp would be better but requires more care)
gt_quat_at_arcore = np.zeros((len(arcore_t), 4))
for i, t in enumerate(arcore_t):
    idx = np.argmin(np.abs(gt_t - t))
    gt_quat_at_arcore[i] = gt_quat[idx]

# ---------------------------------------------------------------------------
# Compute errors
# ---------------------------------------------------------------------------

arcore_xyz = arcore[["x", "y", "z"]].values

# Position error
pos_error = np.linalg.norm(arcore_xyz - gt_at_arcore, axis=1)

# Orientation error (geodesic distance between quaternions)
def quat_angle(q1, q2):
    """Angle between two quaternions (in degrees)."""
    q1 = q1 / np.linalg.norm(q1, axis=1, keepdims=True)
    q2 = q2 / np.linalg.norm(q2, axis=1, keepdims=True)
    dot = np.abs(np.sum(q1 * q2, axis=1))
    dot = np.clip(dot, -1.0, 1.0)
    return np.degrees(2 * np.arccos(dot))

arcore_quat = arcore[["qx", "qy", "qz", "qw"]].values
ori_error = quat_angle(arcore_quat, gt_quat_at_arcore)

# ---------------------------------------------------------------------------
# Results
# ---------------------------------------------------------------------------

df = pd.DataFrame({
    "t": arcore_t,
    "gt_x": gt_at_arcore[:, 0],
    "gt_y": gt_at_arcore[:, 1],
    "gt_z": gt_at_arcore[:, 2],
    "arcore_x": arcore_xyz[:, 0],
    "arcore_y": arcore_xyz[:, 1],
    "arcore_z": arcore_xyz[:, 2],
    "pos_error_m": pos_error,
    "ori_error_deg": ori_error,
})
df.to_csv(OUT / "advio_trajectory_comparison.csv", index=False)

summary = {
    "n_samples": len(df),
    "duration_s": float(t_end - t_start),
    "pos_error_mean_m": float(np.mean(pos_error)),
    "pos_error_median_m": float(np.median(pos_error)),
    "pos_error_std_m": float(np.std(pos_error)),
    "pos_error_max_m": float(np.max(pos_error)),
    "pos_error_final_m": float(pos_error[-1]),
    "ori_error_mean_deg": float(np.mean(ori_error)),
    "ori_error_median_deg": float(np.median(ori_error)),
    "ori_error_std_deg": float(np.std(ori_error)),
    "ori_error_max_deg": float(np.max(ori_error)),
    "ori_error_final_deg": float(ori_error[-1]),
}

pd.DataFrame([summary]).to_csv(OUT / "advio_trajectory_summary.csv", index=False)

print("=" * 80)
print("RESULTS")
print("=" * 80)
print(f"Samples:                {summary['n_samples']}")
print(f"Duration:               {summary['duration_s']:.2f} s")
print()
print(f"--- Position Error (m) ---")
print(f"  Mean:                 {summary['pos_error_mean_m']:.4f}")
print(f"  Median:               {summary['pos_error_median_m']:.4f}")
print(f"  Std:                  {summary['pos_error_std_m']:.4f}")
print(f"  Max:                  {summary['pos_error_max_m']:.4f}")
print(f"  Final:                {summary['pos_error_final_m']:.4f}")
print()
print(f"--- Orientation Error (deg) ---")
print(f"  Mean:                 {summary['ori_error_mean_deg']:.4f}")
print(f"  Median:               {summary['ori_error_median_deg']:.4f}")
print(f"  Std:                  {summary['ori_error_std_deg']:.4f}")
print(f"  Max:                  {summary['ori_error_max_deg']:.4f}")
print(f"  Final:                {summary['ori_error_final_deg']:.4f}")
print()
print(f"Saved: advio_trajectory_comparison.csv")
print(f"Saved: advio_trajectory_summary.csv")
print()
print("NEES: DEFERRED (no covariance in arcore.csv)")
