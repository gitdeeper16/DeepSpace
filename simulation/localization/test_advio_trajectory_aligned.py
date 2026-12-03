"""
DS-EXP-02 - Track B3-E.2 - ADVIO Trajectory Comparison with Umeyama Alignment

Compares ARCore VO trajectory against Ground Truth trajectory
on ADVIO sequence 15 (Office 03), with Umeyama alignment.

Umeyama alignment finds the optimal rigid transformation (rotation + translation)
that aligns the estimated trajectory to the ground truth trajectory.
This is the standard method in VO evaluation (KITTI, TUM, EuRoC).

After alignment, position and orientation errors reflect:
  - Actual estimation errors (drift, bias).
  - NOT the difference in reference frames.

RNG: not applicable (deterministic data).

Output:
  - advio_trajectory_aligned.csv
  - advio_trajectory_aligned_summary.csv
"""

import numpy as np
import pandas as pd
from pathlib import Path
from scipy.spatial.transform import Rotation as R
from scipy.interpolate import interp1d

DATA_DIR = Path("/storage/emulated/0/Download/DeepSpace/data/advio/advio-15")
ARCORE_CSV = DATA_DIR / "pixel" / "arcore.csv"
GT_CSV = DATA_DIR / "ground-truth" / "pose.csv"

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

# ---------------------------------------------------------------------------
# Load data
# ---------------------------------------------------------------------------

COLS = ["t", "x", "y", "z", "qw", "qx", "qy", "qz"]  # Assuming (w,x,y,z) order

arcore_raw = pd.read_csv(ARCORE_CSV, header=None, names=COLS)
gt_raw = pd.read_csv(GT_CSV, header=None, names=COLS)

print("=" * 80)
print("DS-EXP-02 - Track B3-E.2 - ADVIO Trajectory Comparison (Umeyama)")
print("=" * 80)
print(f"Sequence: ADVIO-15 (Office 03)")
print(f"ARCore rows: {len(arcore_raw)}")
print(f"GT rows:     {len(gt_raw)}")
print()

# ---------------------------------------------------------------------------
# Time overlap
# ---------------------------------------------------------------------------

arcore_t_min, arcore_t_max = arcore_raw["t"].min(), arcore_raw["t"].max()
gt_t_min, gt_t_max = gt_raw["t"].min(), gt_raw["t"].max()

t_start = max(arcore_t_min, gt_t_min)
t_end = min(arcore_t_max, gt_t_max)

arcore = arcore_raw[(arcore_raw["t"] >= t_start) & (arcore_raw["t"] <= t_end)].reset_index(drop=True)
gt = gt_raw[(gt_raw["t"] >= t_start) & (gt_raw["t"] <= t_end)].reset_index(drop=True)

print(f"Overlap duration:  {t_end - t_start:.3f} s")
print(f"ARCore rows in overlap: {len(arcore)}")
print(f"GT rows in overlap:     {len(gt)}")
print()

# ---------------------------------------------------------------------------
# Interpolate GT to ARCore timestamps
# ---------------------------------------------------------------------------

gt_t = gt["t"].values
gt_xyz = gt[["x", "y", "z"]].values
gt_quat = gt[["qw", "qx", "qy", "qz"]].values

interp_x = interp1d(gt_t, gt_xyz[:, 0], kind="linear", bounds_error=False, fill_value="extrapolate")
interp_y = interp1d(gt_t, gt_xyz[:, 1], kind="linear", bounds_error=False, fill_value="extrapolate")
interp_z = interp1d(gt_t, gt_xyz[:, 2], kind="linear", bounds_error=False, fill_value="extrapolate")

arcore_t = arcore["t"].values
gt_at_arcore = np.column_stack([
    interp_x(arcore_t),
    interp_y(arcore_t),
    interp_z(arcore_t),
])

# Nearest neighbor for quaternion (simpler; could use slerp)
gt_quat_at_arcore = np.zeros((len(arcore_t), 4))
for i, t in enumerate(arcore_t):
    idx = np.argmin(np.abs(gt_t - t))
    gt_quat_at_arcore[i] = gt_quat[idx]

# ---------------------------------------------------------------------------
# Umeyama alignment (without scale)
# ---------------------------------------------------------------------------

def umeyama_alignment(source, target):
    """
    Find optimal rotation R and translation t such that:
      target ≈ R @ source + t
    
    Returns (R, t)
    """
    # Centroids
    mu_s = source.mean(axis=0)
    mu_t = target.mean(axis=0)
    
    # Center
    s_centered = source - mu_s
    t_centered = target - mu_t
    
    # Covariance
    Sigma = (t_centered.T @ s_centered) / len(source)
    
    # SVD
    U, D, Vt = np.linalg.svd(Sigma)
    
    # Rotation
    S = np.eye(3)
    if np.linalg.det(U) * np.linalg.det(Vt) < 0:
        S[2, 2] = -1
    R = U @ S @ Vt
    
    # Translation
    t = mu_t - R @ mu_s
    
    return R, t

# Apply alignment to ARCore positions
arcore_xyz = arcore[["x", "y", "z"]].values
R_align, t_align = umeyama_alignment(arcore_xyz, gt_at_arcore)

arcore_aligned = (R_align @ arcore_xyz.T).T + t_align

# Apply alignment to ARCore quaternions
# (Rotate each quaternion by R_align)
R_align_rot = R.from_matrix(R_align)
arcore_quat = arcore[["qw", "qx", "qy", "qz"]].values
arcore_rot = R.from_quat(arcore_quat)  # (x,y,z,w) order
arcore_rot_aligned = R_align_rot * arcore_rot
arcore_quat_aligned = arcore_rot_aligned.as_quat()  # returns (x,y,z,w)

# ---------------------------------------------------------------------------
# Compute errors (after alignment)
# ---------------------------------------------------------------------------

# Position error
pos_error = np.linalg.norm(arcore_aligned - gt_at_arcore, axis=1)

# Orientation error
def quat_angle_deg(q1, q2):
    """Angle between two quaternions (in degrees)."""
    q1 = q1 / np.linalg.norm(q1, axis=1, keepdims=True)
    q2 = q2 / np.linalg.norm(q2, axis=1, keepdims=True)
    dot = np.abs(np.sum(q1 * q2, axis=1))
    dot = np.clip(dot, -1.0, 1.0)
    return np.degrees(2 * np.arccos(dot))

# gt_quat_at_arcore is (w,x,y,z); convert to (x,y,z,w) for consistency
gt_quat_xyzw = gt_quat_at_arcore[:, [1, 2, 3, 0]]
ori_error = quat_angle_deg(arcore_quat_aligned, gt_quat_xyzw)

# ---------------------------------------------------------------------------
# Results
# ---------------------------------------------------------------------------

df = pd.DataFrame({
    "t": arcore_t,
    "gt_x": gt_at_arcore[:, 0],
    "gt_y": gt_at_arcore[:, 1],
    "gt_z": gt_at_arcore[:, 2],
    "arcore_x_aligned": arcore_aligned[:, 0],
    "arcore_y_aligned": arcore_aligned[:, 1],
    "arcore_z_aligned": arcore_aligned[:, 2],
    "pos_error_m": pos_error,
    "ori_error_deg": ori_error,
})
df.to_csv(OUT / "advio_trajectory_aligned.csv", index=False)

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

pd.DataFrame([summary]).to_csv(OUT / "advio_trajectory_aligned_summary.csv", index=False)

print("=" * 80)
print("ALIGNED RESULTS (Umeyama)")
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
print(f"Saved: advio_trajectory_aligned.csv")
print(f"Saved: advio_trajectory_aligned_summary.csv")
print()
print("NEES: DEFERRED (no covariance in arcore.csv)")
