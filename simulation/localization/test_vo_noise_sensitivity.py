import numpy as np
import pandas as pd
from pathlib import Path

N_STEPS = 100
STEP_LENGTH = 0.5
N_SEEDS = 30

WHEEL_NOISE_STD = 0.05
VO_NOISE_LEVELS = [0.005, 0.01, 0.02, 0.03, 0.05, 0.075, 0.10]

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

rows = []

for vo_std in VO_NOISE_LEVELS:
    for seed in range(N_SEEDS):
        heading_rng = np.random.default_rng(seed)
        wheel_rng = np.random.default_rng(seed + 10000)
        vo_rng = np.random.default_rng(seed + 20000)

        headings = heading_rng.normal(0, 0.05, N_STEPS)

        gt = np.zeros((N_STEPS, 2))
        wheel = np.zeros((N_STEPS, 2))
        vo = np.zeros((N_STEPS, 2))

        for i in range(1, N_STEPS):
            delta = STEP_LENGTH * np.array([
                np.cos(headings[i]),
                np.sin(headings[i])
            ])

            gt[i] = gt[i - 1] + delta

            wheel[i] = (
                wheel[i - 1] + delta
                + wheel_rng.normal(0, WHEEL_NOISE_STD, 2)
            )

            vo[i] = (
                vo[i - 1] + delta
                + vo_rng.normal(0, vo_std, 2)
            )

        wheel_error = np.linalg.norm(wheel - gt, axis=1)
        vo_error = np.linalg.norm(vo - gt, axis=1)

        rows.append({
            "seed": seed,
            "vo_noise_std": vo_std,
            "wheel_mean_error": float(wheel_error.mean()),
            "vo_mean_error": float(vo_error.mean()),
            "wheel_final_error": float(wheel_error[-1]),
            "vo_final_error": float(vo_error[-1]),
            "wheel_max_error": float(wheel_error.max()),
            "vo_max_error": float(vo_error.max())
        })

df = pd.DataFrame(rows)
df.to_csv(OUT / "vo_noise_sensitivity_runs.csv", index=False)

summary = df.groupby("vo_noise_std").agg(
    runs=("seed", "count"),
    vo_mean_error=("vo_mean_error", "mean"),
    vo_mean_error_std=("vo_mean_error", "std"),
    vo_final_error=("vo_final_error", "mean"),
    wheel_mean_error=("wheel_mean_error", "mean"),
    wheel_final_error=("wheel_final_error", "mean")
).reset_index()

summary.to_csv(OUT / "vo_noise_sensitivity_summary.csv", index=False)

print("=" * 90)
print("DS-EXP-01 — VO NOISE SENSITIVITY")
print("=" * 90)
print(summary.to_string(index=False, float_format=lambda x: f"{x:.5f}"))
print()
print("Saved: vo_noise_sensitivity_runs.csv")
print("Saved: vo_noise_sensitivity_summary.csv")
print("STATUS: COMPLETED")
