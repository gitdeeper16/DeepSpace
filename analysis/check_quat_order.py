"""
Check quaternion ordering: (x,y,z,w) vs (w,x,y,z)
"""

import numpy as np
import pandas as pd
from pathlib import Path

DATA_DIR = Path("/storage/emulated/0/Download/DeepSpace/data/advio/advio-15")
ARCORE_CSV = DATA_DIR / "pixel" / "arcore.csv"
GT_CSV = DATA_DIR / "ground-truth" / "pose.csv"

arcore = pd.read_csv(ARCORE_CSV, header=None, names=["t","x","y","z","a","b","c","d"])
gt = pd.read_csv(GT_CSV, header=None, names=["t","x","y","z","a","b","c","d"])

print("=" * 70)
print("QUATERNION ORDER CHECK")
print("=" * 70)
print()

print("ARCore first 5 quaternions (as [a,b,c,d]):")
print(arcore[["a","b","c","d"]].head().to_string())
print()

print("GT first 5 quaternions (as [a,b,c,d]):")
print(gt[["a","b","c","d"]].head().to_string())
print()

# Check norms (should be ~1 for unit quaternions)
def check_norm(df, label):
    q = df[["a","b","c","d"]].values
    norms = np.linalg.norm(q, axis=1)
    print(f"{label} quaternion norms: min={norms.min():.4f}, max={norms.max():.4f}, mean={norms.mean():.4f}")
    return norms

arcore_norm = check_norm(arcore, "ARCore")
gt_norm = check_norm(gt, "GT")
print()

# For a unit quaternion, the largest component is typically w (for small rotations)
# Check which component is largest on average
def check_largest_component(df, label):
    q = df[["a","b","c","d"]].values
    abs_q = np.abs(q)
    mean_abs = abs_q.mean(axis=0)
    print(f"{label} mean |components| (a,b,c,d): {mean_abs}")
    largest_idx = np.argmax(mean_abs)
    print(f"  Largest component index: {largest_idx} (a=0, b=1, c=2, d=3)")
    print(f"  If this is w, then order is (x,y,z,w) with w at index {largest_idx}")
    print()

check_largest_component(arcore, "ARCore")
check_largest_component(gt, "GT")

# Check rotation angle for interpretation
from scipy.spatial.transform import Rotation as R

print("=" * 70)
print("INTERPRETATION")
print("=" * 70)
print()

# Interpretation 1: (x,y,z,w)
rot_arcore_xyzw = R.from_quat(arcore[["a","b","c","d"]].values)
rot_gt_xyzw = R.from_quat(gt[["a","b","c","d"]].values)

# Interpretation 2: (w,x,y,z) -> convert to (x,y,z,w) by reordering
arcore_wxyz = arcore[["b","c","d","a"]].values  # b,c,d are x,y,z, a is w
gt_wxyz = gt[["b","c","d","a"]].values
rot_arcore_wxyz = R.from_quat(arcore_wxyz)
rot_gt_wxyz = R.from_quat(gt_wxyz)

print("First sample rotations:")
print(f"  ARCore (x,y,z,w): {rot_arcore_xyzw[0].as_euler('xyz', degrees=True)}")
print(f"  ARCore (w,x,y,z): {rot_arcore_wxyz[0].as_euler('xyz', degrees=True)}")
print(f"  GT     (x,y,z,w): {rot_gt_xyzw[0].as_euler('xyz', degrees=True)}")
print(f"  GT     (w,x,y,z): {rot_gt_wxyz[0].as_euler('xyz', degrees=True)}")
print()

# Compare first sample orientation errors under both interpretations
for label, rot_arcore, rot_gt in [
    ("(x,y,z,w)", rot_arcore_xyzw, rot_gt_xyzw),
    ("(w,x,y,z)", rot_arcore_wxyz, rot_gt_wxyz),
]:
    # Relative rotation
    rel = rot_arcore[0] * rot_gt[0].inv()
    angle = np.degrees(rel.magnitude())
    print(f"First sample orientation error under {label}: {angle:.2f} deg")
