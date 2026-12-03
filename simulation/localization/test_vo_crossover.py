"""
DS-EXP-01 — VO / Wheel Odometry Crossover Test

RNG method: SEQUENTIAL (per RNG_CONVENTION.md)
Reason: comparability with Seed Sweep and Noise Sensitivity experiments.

Prior version of this test used vectorized noise, producing a different
wheel-odometry baseline (0.46742) than the sequential experiments (0.45991).
This version re-runs the test using sequential draws.
"""

import numpy as np
import pandas as pd
from pathlib import Path

N_STEPS = 100
STEP_LENGTH = 0.5
N_SEEDS = 30

WHEEL_STD = 0.05
VO_LEVELS = [0.050, 0.055, 0.060, 0.065, 0.070, 0.075]

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

rows = []

for seed in range(N_SEEDS):
    heading_rng = np.random.default_rng(seed)
    wheel_rng = np.random.default_rng(seed + 10000)
    vo_rng = np.random.default_rng(seed + 20000)

    headings = heading_rng.normal(0, 0.05, N_STEPS)

    gt = np.zeros((N_STEPS, 2))
    wheel = np.zeros((N_STEPS, 2))

    # Sequential draws for wheel (per RNG_CONVENTION)
    for i in range(1, N_STEPS):
        delta = STEP_LENGTH * np.array([
            np.cos(headings[i]), np.sin(headings[i])
        ])
        gt[i] = gt[i - 1] + delta
        noise = wheel_rng.normal(0, WHEEL_STD, 2)
        wheel[i] = wheel[i - 1] + delta + noise

    wheel_error = np.linalg.norm(wheel - gt, axis=1)
    wheel_mean = float(wheel_error.mean())

    for vo_std in VO_LEVELS:
        # Reset VO rng to same seed for each vo_std level.
        # This ensures the SAME base random sequence is used, scaled by vo_std,
        # so crossover location reflects vo_std only, not RNG stream differences.
        vo_rng_level = np.random.default_rng(seed + 20000)
        vo = np.zeros((N_STEPS, 2))

        for i in range(1, N_STEPS):
            delta = STEP_LENGTH * np.array([
                np.cos(headings[i]), np.sin(headings[i])
            ])
            noise = vo_rng_level.normal(0, vo_std, 2)
            vo[i] = vo[i - 1] + delta + noise

        vo_error = np.linalg.norm(vo - gt, axis=1)
        vo_mean = float(vo_error.mean())

        rows.append({
            "seed": seed,
            "vo_noise_std": vo_std,
            "vo_mean_error": vo_mean,
            "wheel_mean_error": wheel_mean,
            "vo_minus_wheel": vo_mean - wheel_mean,
            "vo_better": vo_mean < wheel_mean
        })

df = pd.DataFrame(rows)
df.to_csv(OUT / "vo_crossover_runs.csv", index=False)

summary = df.groupby("vo_noise_std").agg(
    runs=("seed", "count"),
    vo_mean_error=("vo_mean_error", "mean"),
    wheel_mean_error=("wheel_mean_error", "mean"),
    mean_difference=("vo_minus_wheel", "mean"),
    vo_win_count=("vo_better", "sum"),
    vo_win_rate=("vo_better", "mean")
).reset_index()

summary["vo_win_rate"] *= 100
summary.to_csv(OUT / "vo_crossover_summary.csv", index=False)

print("=" * 90)
print("DS-EXP-01 — VO / WHEEL ODOMETRY CROSSOVER (sequential RNG)")
print("=" * 90)
print(summary.to_string(index=False, float_format=lambda x: f"{x:.5f}"))
print()
print("Saved: vo_crossover_runs.csv")
print("Saved: vo_crossover_summary.csv")
print("RNG method: SEQUENTIAL")
print("STATUS: COMPLETED")
