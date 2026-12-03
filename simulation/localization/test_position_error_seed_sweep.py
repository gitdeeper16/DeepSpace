import numpy as np
import pandas as pd
from pathlib import Path

N_STEPS = 100
STEP_LENGTH = 0.5
N_SEEDS = 30

WHEEL_NOISE_STD = 0.05
VO_NOISE_STD = 0.005

OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

rows = []

for seed in range(N_SEEDS):
    heading_rng = np.random.default_rng(seed)
    wheel_rng = np.random.default_rng(seed + 10000)
    vo_rng = np.random.default_rng(seed + 20000)

    headings = heading_rng.normal(0.0, 0.05, N_STEPS)

    gt = np.zeros((N_STEPS, 2))
    wheel = np.zeros((N_STEPS, 2))
    vo = np.zeros((N_STEPS, 2))

    for i in range(1, N_STEPS):
        delta = STEP_LENGTH * np.array([
            np.cos(headings[i]),
            np.sin(headings[i])
        ])

        gt[i] = gt[i - 1] + delta

        wheel_noise = wheel_rng.normal(
            0, WHEEL_NOISE_STD, size=2
        )
        wheel[i] = wheel[i - 1] + delta + wheel_noise

        vo_noise = vo_rng.normal(
            0, VO_NOISE_STD, size=2
        )
        vo[i] = vo[i - 1] + delta + vo_noise

    wheel_error = np.linalg.norm(wheel - gt, axis=1)
    vo_error = np.linalg.norm(vo - gt, axis=1)

    for method, errors in [
        ("wheel_odometry", wheel_error),
        ("visual_odometry", vo_error)
    ]:
        rows.append({
            "seed": seed,
            "method": method,
            "mean_error_m": float(np.mean(errors)),
            "median_error_m": float(np.median(errors)),
            "std_error_m": float(np.std(errors)),
            "max_error_m": float(np.max(errors)),
            "final_error_m": float(errors[-1])
        })

df = pd.DataFrame(rows)

runs_file = OUTPUT_DIR / "seed_sweep_runs.csv"
df.to_csv(runs_file, index=False)

summary = df.groupby("method").agg(
    runs=("seed", "count"),
    mean_of_run_means=("mean_error_m", "mean"),
    std_of_run_means=("mean_error_m", "std"),
    mean_final_error=("final_error_m", "mean"),
    std_final_error=("final_error_m", "std"),
    mean_max_error=("max_error_m", "mean")
).reset_index()

summary_file = OUTPUT_DIR / "seed_sweep_summary.csv"
summary.to_csv(summary_file, index=False)

print("=" * 76)
print("DS-EXP-01 — POSITION ERROR SEED SWEEP")
print("=" * 76)
print(f"Seeds:              {N_SEEDS}")
print(f"Steps per run:      {N_STEPS}")
print(f"Transitions:        {N_STEPS - 1}")
print(f"Actual path length: {(N_STEPS - 1) * STEP_LENGTH:.2f} m")
print(f"Wheel noise std:    {WHEEL_NOISE_STD} m/step")
print(f"VO noise std:       {VO_NOISE_STD} m/step")
print()
print(summary.to_string(index=False, float_format=lambda x: f"{x:.5f}"))
print()
print(f"Run-level results: {runs_file}")
print(f"Aggregate summary: {summary_file}")
print("STATUS: COMPLETED")
