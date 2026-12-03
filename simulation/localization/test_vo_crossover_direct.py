"""
DS-EXP-01 — Direct VO Crossover Test around 0.050

Purpose:
    Direct measurement of crossover in the range 0.047-0.053,
    using 500 seeds and the same sequential RNG mechanism as
    the original test and the refined test.

    This does NOT modify any prior experiment.
    It provides direct evidence where the refined test provided
    only extrapolation.

RNG method:
    wheel_rng = default_rng(seed + 10000) : sequential per-step draws
    vo_rng    = default_rng(seed + 20000) : base draws once per seed,
                                             scaled by vo_std

    Same as refined test (vo_crossover_refined.py).
"""

import numpy as np
import pandas as pd
from pathlib import Path

N_STEPS = 100
N_SEEDS = 500
STEP_LENGTH = 0.5
WHEEL_STD = 0.05

VO_LEVELS = np.round(np.arange(0.047, 0.054, 0.001), 3)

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

    wheel_noise = np.zeros((N_STEPS, 2))
    vo_noise_base = np.zeros((N_STEPS, 2))

    for i in range(1, N_STEPS):
        delta = STEP_LENGTH * np.array([
            np.cos(headings[i]), np.sin(headings[i])
        ])

        gt[i] = gt[i - 1] + delta

        wheel_noise[i] = wheel_rng.normal(0, WHEEL_STD, 2)
        vo_noise_base[i] = vo_rng.normal(0, 1, 2)

        wheel[i] = wheel[i - 1] + delta + wheel_noise[i]

    wheel_error = np.linalg.norm(wheel - gt, axis=1)
    wheel_mean = float(wheel_error.mean())

    for vo_std in VO_LEVELS:
        vo = np.zeros((N_STEPS, 2))

        for i in range(1, N_STEPS):
            delta = STEP_LENGTH * np.array([
                np.cos(headings[i]), np.sin(headings[i])
            ])

            vo[i] = (
                vo[i - 1]
                + delta
                + vo_noise_base[i] * vo_std
            )

        vo_error = np.linalg.norm(vo - gt, axis=1)
        vo_mean = float(vo_error.mean())

        rows.append({
            "seed": seed,
            "vo_noise_std": vo_std,
            "vo_mean_error": vo_mean,
            "wheel_mean_error": wheel_mean,
            "difference": vo_mean - wheel_mean,
            "vo_better": vo_mean < wheel_mean
        })

df = pd.DataFrame(rows)
df.to_csv(OUT / "vo_crossover_direct_runs.csv", index=False)

summary = df.groupby("vo_noise_std").agg(
    runs=("seed", "count"),
    vo_mean=("vo_mean_error", "mean"),
    wheel_mean=("wheel_mean_error", "mean"),
    mean_difference=("difference", "mean"),
    median_difference=("difference", "median"),
    q25=("difference", lambda x: x.quantile(0.25)),
    q75=("difference", lambda x: x.quantile(0.75)),
    vo_wins=("vo_better", "sum"),
    vo_win_rate=("vo_better", "mean")
).reset_index()

summary["vo_win_rate"] *= 100
summary.to_csv(OUT / "vo_crossover_direct_summary.csv", index=False)

cross = None
for i in range(len(summary) - 1):
    a = summary.iloc[i]
    b = summary.iloc[i + 1]

    if a["mean_difference"] <= 0 <= b["mean_difference"]:
        fraction = (
            -a["mean_difference"]
            / (b["mean_difference"] - a["mean_difference"])
        )
        cross = (
            a["vo_noise_std"]
            + fraction * (b["vo_noise_std"] - a["vo_noise_std"])
        )
        break

print("=" * 110)
print("DS-EXP-01 — DIRECT VO CROSSOVER (range 0.047-0.053)")
print("=" * 110)
print(f"Seeds: {N_SEEDS}")
print(summary.to_string(index=False, float_format=lambda x: f"{x:.6f}"))
print()
print("Estimated mean-error crossover:",
      f"{cross:.6f} m/step" if cross is not None else "Not found in tested range")
print()
print("Saved: vo_crossover_direct_runs.csv")
print("Saved: vo_crossover_direct_summary.csv")
print("STATUS: COMPLETED")
