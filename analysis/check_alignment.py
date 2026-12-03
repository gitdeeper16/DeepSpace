"""
Check whether R_align is correct or inverted.
"""

import numpy as np
import pandas as pd
from pathlib import Path
from scipy.spatial.transform import Rotation as R
from scipy.interpolate import interp1d

DATA_DIR = Path("/storage/emulated/0/Download/DeepSpace/data/advio/advio-15")
ARCORE_CSV = DATA_DIR / "pixel" / "arcore.csv"
GT_CSV = DATA_DIR / "ground-truth" / "pose.csv"

COLS = ["t", "x", "y", "z", "qw", "qx", "qy", "qz"]

arcore_raw = pd.read_csv(ARCORE_CSV, header=None, names=COLS)
gt_raw = pd.read_csv(GT_CSV, header=None, names=COLS)

# Time overlap
t_start = max(arcore_raw["t"].min(), gt_raw["t"].min())
t_end = min(arcore_raw["t"].max(), gt_raw["t"].max())

arcore = arcore_raw[(arcore_raw["t"] >= t_start) & (arcore_raw["t"] <= t_end)].reset_index(drop=True)
gt = gt_raw[(gt_raw["t"] >= t_start) & (gt_raw["t"] <= t_end)].reset_index(drop=True)

# Interpolate GT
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

gt_quat_at_arcore = np.zeros((len(arcore_t), 4))
for i, t in enumerate(arcore_t):
    idx = np.argmin(np.abs(gt_t - t))
    gt_quat_at_arcore[i] = gt_quat[idx]

# Umeyama
def umeyama_alignment(source, target):
    mu_s = source.mean(axis=0)
    mu_t = target.mean(axis=0)
    s_centered = source - mu_s
    t_centered = target - mu_t
    Sigma = (t_centered.T @ s_centered) / len(source)
    U, D, Vt = np.linalg.svd(Sigma)
    S = np.eye(3)
    if np.linalg.det(U) * np.linalg.det(Vt) < 0:
        S[2, 2] = -1
    R = U @ S @ Vt
    t = mu_t - R @ mu_s
    return R, t

arcore_xyz = arcore[["x", "y", "z"]].values
R_align, t_align = umeyama_alignment(arcore_xyz, gt_at_arcore)

print("=" * 80)
print("ALIGNMENT DIAGNOSTICS")
print("=" * 80)
print()

print("R_align (3x3):")
print(R_align)
print()

print("det(R_align):", np.linalg.det(R_align))
print("Should be +1.0 for proper rotation")
print()

print("t_align:", t_align)
print()

# Check: does R_align map ARCore positions to GT?
arcore_aligned = (R_align @ arcore_xyz.T).T + t_align

# Center both
arcore_aligned_centered = arcore_aligned - arcore_aligned.mean(axis=0)
gt_at_arcore_centered = gt_at_arcore - gt_at_arcore.mean(axis=0)

# Check correlation
def direction_check(a, b, label):
    a_norm = a / np.linalg.norm(a, axis=1, keepdims=True)
    b_norm = b / np.linalg.norm(b, axis=1, keepdims=True)
    dots = np.sum(a_norm * b_norm, axis=1)
    print(f"{label}: mean dot = {dots.mean():.4f} (should be ~1.0 for aligned)")
    print(f"  Fraction of directions aligned (dot > 0.9): {np.mean(dots > 0.9):.2%}")

direction_check(arcore_aligned_centered, gt_at_arcore_centered, "Aligned ARCore vs GT (positions)")
print()

# Check first sample orientation errors under both interpretations
arcore_quat_wxyz = arcore[["qw", "qx", "qy", "qz"]].values
gt_quat_wxyz = gt_quat_at_arcore

# Convert to (x,y,z,w) for scipy
arcore_quat_xyzw = arcore_quat_wxyz[:, [1, 2, 3, 0]]
gt_quat_xyzw = gt_quat_wxyz[:, [1, 2, 3, 0]]

arcore_rot = R.from_quat(arcore_quat_xyzw)
gt_rot = R.from_quat(gt_quat_xyzw)

# Relative rotation without alignment
rel_original = arcore_rot * gt_rot.inv()
angles_original = np.degrees(rel_original.magnitude())

print("Orientation error WITHOUT alignment:")
print(f"  Mean: {angles_original.mean():.2f} deg")
print(f"  Median: {np.median(angles_original):.2f} deg")
print(f"  Min: {angles_original.min():.2f} deg")
print(f"  Max: {angles_original.max():.2f} deg")
print()

# Check with first-sample alignment
# Find relative rotation between first samples
rel_first = arcore_rot[0] * gt_rot[0].inv()
print("First sample relative rotation (ARCore * GT^-1):")
print(f"  Euler (xyz, deg): {rel_first.as_euler('xyz', degrees=True)}")
print()

# Apply this rotation to all ARCore
arcore_rot_aligned_first = rel_first.inv() * arcore_rot * rel_first
# Or try the other direction
arcore_rot_aligned_first2 = rel_first * arcore_rot

for label, arcore_rot_test in [
    ("rel_first.inv() * arcore * rel_first", arcore_rot_aligned_first),
    ("rel_first * arcore", arcore_rot_aligned_first2),
]:
    rel_test = arcore_rot_test * gt_rot.inv()
    angles_test = np.degrees(rel_test.magnitude())
    print(f"Orientation error with {label}:")
    print(f"  Mean: {angles_test.mean():.2f} deg")
    print(f"  Median: {np.median(angles_test):.2f} deg")
    print()

