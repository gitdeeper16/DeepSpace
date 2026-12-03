"""
DS-EXP-01 — Audit of vo_crossover_runs.csv distribution

Reads existing vo_crossover_runs.csv (does not re-run the experiment).
Reports, for each vo_noise_std level:
  - count, mean, median, min, max of (vo_mean_error - wheel_mean_error)
  - quartiles (Q1, Q3)
  - count of wins (VO < Wheel), losses (VO > Wheel), ties (VO == Wheel)
  - largest win margin, largest loss margin
"""

import numpy as np
import pandas as pd
from pathlib import Path

OUT = Path(__file__).parent / "output"
runs_file = OUT / "vo_crossover_runs.csv"

if not runs_file.exists():
    raise SystemExit(f"Missing: {runs_file}")

df = pd.read_csv(runs_file)

summary_rows = []

for vo_std, group in df.groupby("vo_noise_std"):
    diff = group["vo_minus_wheel"].values  # negative = VO better

    wins = np.sum(diff < 0)
    losses = np.sum(diff > 0)
    ties = np.sum(diff == 0)

    # Largest win = most negative diff
    # Largest loss = most positive diff
    largest_win = np.min(diff)   if wins > 0 else np.nan
    largest_loss = np.max(diff) if losses > 0 else np.nan

    summary_rows.append({
        "vo_noise_std": vo_std,
        "n": len(diff),
        "mean_diff": float(np.mean(diff)),
        "median_diff": float(np.median(diff)),
        "q1_diff": float(np.percentile(diff, 25)),
        "q3_diff": float(np.percentile(diff, 75)),
        "min_diff": float(np.min(diff)),
        "max_diff": float(np.max(diff)),
        "wins": int(wins),
        "losses": int(losses),
        "ties": int(ties),
        "largest_win_margin": float(largest_win),
        "largest_loss_margin": float(largest_loss),
    })

summary = pd.DataFrame(summary_rows)
summary_file = OUT / "vo_crossover_distribution_summary.csv"
summary.to_csv(summary_file, index=False)

print("=" * 110)
print("DS-EXP-01 — CROSSOVER DIFFERENCE DISTRIBUTION AUDIT")
print("=" * 110)
print()
print("diff = vo_mean_error - wheel_mean_error   (negative = VO better)")
print()

for _, r in summary.iterrows():
    print(f"--- vo_noise_std = {r['vo_noise_std']:.3f}  (n = {int(r['n'])}) ---")
    print(f"  mean diff:    {r['mean_diff']:+.5f}")
    print(f"  median diff:  {r['median_diff']:+.5f}")
    print(f"  Q1 / Q3:      {r['q1_diff']:+.5f}  /  {r['q3_diff']:+.5f}")
    print(f"  min / max:    {r['min_diff']:+.5f}  /  {r['max_diff']:+.5f}")
    print(f"  wins:         {int(r['wins'])}")
    print(f"  losses:       {int(r['losses'])}")
    print(f"  ties:         {int(r['ties'])}")
    if not np.isnan(r["largest_win_margin"]):
        print(f"  largest win:  {r['largest_win_margin']:+.5f}")
    if not np.isnan(r["largest_loss_margin"]):
        print(f"  largest loss: {r['largest_loss_margin']:+.5f}")
    print()

print("=" * 110)
print(f"Saved: {summary_file}")
print("STATUS: AUDIT COMPLETE (no re-run)")
