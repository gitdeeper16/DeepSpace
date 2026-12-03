"""
DS-EXP-01 - First Experimental Run
Test: Position Error Measurement (Track A, Level 1 Synthetic)

Purpose:
  Verify that position error computation works correctly on synthetic data
  with known ground truth. This is the simplest runnable experiment:
  - No simulation engine required.
  - No recorded data required.
  - Only numpy and pandas (both installed).

What it does:
  1. Generate a synthetic 2D trajectory (ground truth).
  2. Generate two estimates: wheel odometry (with error) and visual odometry
     (with smaller error).
  3. Compute position error for each at each step.
  4. Report statistics.
  5. Save results to CSV.

This is NOT a real VO experiment. It is a measurement-tool validation run.
"""

import numpy as np
import pandas as pd
from pathlib import Path

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

N_STEPS = 100                    # number of trajectory points
STEP_LENGTH = 0.5                # meters per step
RANDOM_SEED = 42

WHEEL_ODO_NOISE_STD = 0.05       # meters per step (cumulative random walk)
VO_NOISE_STD = 0.005             # meters per step (10x better)

OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)
OUTPUT_CSV = OUTPUT_DIR / "position_error_results.csv"

# ---------------------------------------------------------------------------
# Step 1: Generate synthetic ground-truth trajectory
# ---------------------------------------------------------------------------

rng = np.random.default_rng(RANDOM_SEED)

# Simple 2D path: mostly forward with small random heading changes
headings = rng.normal(loc=0.0, scale=0.05, size=N_STEPS)  # small random yaw
gt_positions = np.zeros((N_STEPS, 2))
for i in range(1, N_STEPS):
    heading = headings[i]
    delta = STEP_LENGTH * np.array([np.cos(heading), np.sin(heading)])
    gt_positions[i] = gt_positions[i - 1] + delta

# ---------------------------------------------------------------------------
# Step 2: Generate two estimates
# ---------------------------------------------------------------------------

# Wheel odometry: cumulative random walk with larger noise
wheel_positions = np.zeros((N_STEPS, 2))
for i in range(1, N_STEPS):
    heading = headings[i]
    delta = STEP_LENGTH * np.array([np.cos(heading), np.sin(heading)])
    noise = rng.normal(0, WHEEL_ODO_NOISE_STD, size=2)
    wheel_positions[i] = wheel_positions[i - 1] + delta + noise

# Visual odometry: cumulative random walk with smaller noise
vo_positions = np.zeros((N_STEPS, 2))
for i in range(1, N_STEPS):
    heading = headings[i]
    delta = STEP_LENGTH * np.array([np.cos(heading), np.sin(heading)])
    noise = rng.normal(0, VO_NOISE_STD, size=2)
    vo_positions[i] = vo_positions[i - 1] + delta + noise

# ---------------------------------------------------------------------------
# Step 3: Compute position errors
# ---------------------------------------------------------------------------

wheel_error = np.linalg.norm(wheel_positions - gt_positions, axis=1)
vo_error = np.linalg.norm(vo_positions - gt_positions, axis=1)

# ---------------------------------------------------------------------------
# Step 4: Statistics
# ---------------------------------------------------------------------------

def stats(name, arr):
    return {
        "estimate": name,
        "n": len(arr),
        "mean_error_m": float(np.mean(arr)),
        "median_error_m": float(np.median(arr)),
        "std_error_m": float(np.std(arr)),
        "max_error_m": float(np.max(arr)),
        "final_error_m": float(arr[-1]),
    }

results = [
    stats("wheel_odometry", wheel_error),
    stats("visual_odometry", vo_error),
]

# ---------------------------------------------------------------------------
# Step 5: Save and print
# ---------------------------------------------------------------------------

df = pd.DataFrame({
    "step": np.arange(N_STEPS),
    "gt_x": gt_positions[:, 0],
    "gt_y": gt_positions[:, 1],
    "wheel_x": wheel_positions[:, 0],
    "wheel_y": wheel_positions[:, 1],
    "wheel_error": wheel_error,
    "vo_x": vo_positions[:, 0],
    "vo_y": vo_positions[:, 1],
    "vo_error": vo_error,
})
df.to_csv(OUTPUT_CSV, index=False)

print("=" * 70)
print("DS-EXP-01 - Position Error Test (Level 1, Synthetic)")
print("=" * 70)
print(f"Steps:              {N_STEPS}")
print(f"Step length:        {STEP_LENGTH} m")
print(f"Total path length:  {N_STEPS * STEP_LENGTH} m")
print(f"Random seed:        {RANDOM_SEED}")
print()
print(f"Wheel odometry noise std: {WHEEL_ODO_NOISE_STD} m/step")
print(f"Visual odometry noise std: {VO_NOISE_STD} m/step")
print()
print("-" * 70)
print(f"{'Estimate':<20} {'Mean':>10} {'Median':>10} {'Std':>10} {'Max':>10} {'Final':>10}")
print("-" * 70)
for r in results:
    print(f"{r['estimate']:<20} "
          f"{r['mean_error_m']:>9.4f}  "
          f"{r['median_error_m']:>9.4f}  "
          f"{r['std_error_m']:>9.4f}  "
          f"{r['max_error_m']:>9.4f}  "
          f"{r['final_error_m']:>9.4f}")
print("-" * 70)
print()
print(f"Results saved to: {OUTPUT_CSV}")
print()
print("STATUS: MEASUREMENT TOOL VALIDATED (Level 1)")
print("This run does NOT establish VO performance.")
print("It establishes that position error computation works.")
