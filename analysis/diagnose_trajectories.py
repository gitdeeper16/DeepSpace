"""
Diagnose trajectory quality: check for jumps, drift, sync issues.
"""

import numpy as np
import pandas as pd
from pathlib import Path

DATA_DIR = Path("/storage/emulated/0/Download/DeepSpace/data/advio/advio-15")
ARCORE_CSV = DATA_DIR / "pixel" / "arcore.csv"
GT_CSV = DATA_DIR / "ground-truth" / "pose.csv"

COLS = ["t", "x", "y", "z", "qw", "qx", "qy", "qz"]

arcore = pd.read_csv(ARCORE_CSV, header=None, names=COLS)
gt = pd.read_csv(GT_CSV, header=None, names=COLS)

print("=" * 80)
print("TRAJECTORY DIAGNOSTICS")
print("=" * 80)
print()

print(f"ARCore: {len(arcore)} rows, t=[{arcore['t'].min():.3f}, {arcore['t'].max():.3f}]")
print(f"GT:     {len(gt)} rows, t=[{gt['t'].min():.3f}, {gt['t'].max():.3f}]")
print()

# Position ranges
print("ARCore position range:")
print(f"  x: [{arcore['x'].min():.3f}, {arcore['x'].max():.3f}], range={arcore['x'].max()-arcore['x'].min():.3f}")
print(f"  y: [{arcore['y'].min():.3f}, {arcore['y'].max():.3f}], range={arcore['y'].max()-arcore['y'].min():.3f}")
print(f"  z: [{arcore['z'].min():.3f}, {arcore['z'].max():.3f}], range={arcore['z'].max()-arcore['z'].min():.3f}")
print()

print("GT position range:")
print(f"  x: [{gt['x'].min():.3f}, {gt['x'].max():.3f}], range={gt['x'].max()-gt['x'].min():.3f}")
print(f"  y: [{gt['y'].min():.3f}, {gt['y'].max():.3f}], range={gt['y'].max()-gt['y'].min():.3f}")
print(f"  z: [{gt['z'].min():.3f}, {gt['z'].max():.3f}], range={gt['z'].max()-gt['z'].min():.3f}")
print()

# Check for jumps in ARCore position
arcore_xyz = arcore[["x", "y", "z"]].values
gt_xyz = gt[["x", "y", "z"]].values

arcore_dt = np.diff(arcore["t"].values)
gt_dt = np.diff(gt["t"].values)
arcore_dp = np.linalg.norm(np.diff(arcore_xyz, axis=0), axis=1)
gt_dp = np.linalg.norm(np.diff(gt_xyz, axis=0), axis=1)

print("ARCore timestep:")
print(f"  dt: mean={arcore_dt.mean()*1000:.2f} ms, std={arcore_dt.std()*1000:.2f} ms")
print(f"  dp: mean={arcore_dp.mean()*1000:.2f} mm, max={arcore_dp.max()*1000:.2f} mm")
print(f"  dp/dt (velocity): mean={np.mean(arcore_dp/arcore_dt)*1000:.2f} m/s, max={np.max(arcore_dp/arcore_dt)*1000:.2f} m/s")
print()

print("GT timestep:")
print(f"  dt: mean={gt_dt.mean()*1000:.2f} ms, std={gt_dt.std()*1000:.2f} ms")
print(f"  dp: mean={gt_dp.mean()*1000:.2f} mm, max={gt_dp.max()*1000:.2f} mm")
print(f"  dp/dt (velocity): mean={np.mean(gt_dp/gt_dt)*1000:.2f} m/s, max={np.max(gt_dp/gt_dt)*1000:.2f} m/s")
print()

# Detect large jumps in ARCore
jump_threshold = 0.5  # 0.5 m in one step
jumps = np.where(arcore_dp > jump_threshold)[0]
print(f"ARCore jumps > {jump_threshold} m: {len(jumps)}")
if len(jumps) > 0:
    print(f"  Indices: {jumps[:10]}")
    print(f"  Jump sizes: {arcore_dp[jumps[:10]]}")
print()

# Trajectory shape comparison
# Normalize both to [0, 1] range
arcore_xyz_norm = (arcore_xyz - arcore_xyz.min(axis=0)) / (arcore_xyz.max(axis=0) - arcore_xyz.min(axis=0) + 1e-10)
gt_xyz_norm = (gt_xyz - gt_xyz.min(axis=0)) / (gt_xyz.max(axis=0) - gt_xyz.min(axis=0) + 1e-10)

# Aspect ratios
print("Trajectory aspect ratios (range_x / range_y):")
print(f"  ARCore: {(arcore['x'].max()-arcore['x'].min())/(arcore['y'].max()-arcore['y'].min()+1e-10):.3f}")
print(f"  GT:     {(gt['x'].max()-gt['x'].min())/(gt['y'].max()-gt['y'].min()+1e-10):.3f}")
print()

# First 10 points comparison
print("First 10 ARCore positions:")
print(arcore[["x", "y", "z"]].head(10).to_string())
print()

print("First 10 GT positions (raw):")
print(gt[["x", "y", "z"]].head(10).to_string())
print()

# Check velocity direction consistency
# (are both trajectories going in same direction on average?)
arcore_direction = arcore_xyz[-1] - arcore_xyz[0]
gt_direction = gt_xyz[-1] - gt_xyz[0]
print("Net displacement (start -> end):")
print(f"  ARCore: {arcore_direction}, norm={np.linalg.norm(arcore_direction):.3f}")
print(f"  GT:     {gt_direction}, norm={np.linalg.norm(gt_direction):.3f}")
print()

# Angle between net displacement directions
cos_angle = np.dot(arcore_direction, gt_direction) / (np.linalg.norm(arcore_direction) * np.linalg.norm(gt_direction))
angle = np.degrees(np.arccos(np.clip(cos_angle, -1, 1)))
print(f"Angle between net displacement directions: {angle:.2f} deg")
print()

# Check if ARCore has a "reset" (large jump)
if len(jumps) > 0:
    print("ARCore appears to have jumps - possible tracking loss / relocalization")
else:
    print("No large jumps detected in ARCore")
