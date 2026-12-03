# Track A Closure — Position Estimation Accuracy

**Experiment:** DS-EXP-01
**Track:** A — Position Estimation Accuracy
**Status:** CLOSED — 2026-12-02
**Decision by:** Samir Baladi — Principal Investigator

---

## 1. Scope of Track A

Track A evaluated whether Visual Odometry (VO) position error differs from
Wheel Odometry position error under controlled slip conditions in a synthetic
simulation environment.

**Question:** Is there a detectably significant difference between
wheel-odometry position error and VO position error under controlled slip?

**Track B (covariance calibration) was NOT part of Track A and remains
separate.**

---

## 2. Experiments Completed

| # | Experiment | Range | Key result |
|---|---|---|---|
| 1 | test_position_error.py | Single seed | Position error tool works |
| 2 | test_position_error_seed_sweep.py | 30 seeds | Difference consistent across seeds |
| 3 | test_vo_noise_sensitivity.py | 7 levels × 30 seeds | Linear relation noise-to-error |
| 4 | test_vo_crossover.py | 30 seeds | Apparent crossover ~0.060 |
| 5 | audit_rng_consistency.py | Method comparison | Sequential ≠ Vectorized |
| 6 | audit_crossover_distribution.py | Distribution analysis | VO wins count, loses magnitude |
| 7 | test_vo_crossover_refined.py | 500 seeds, 0.055-0.066 | No crossover in range |
| 8 | test_vo_crossover_direct.py | 500 seeds, 0.047-0.053 | **Crossover confirmed: 0.049997** |

---

## 3. Key Results

### 3.1 RNG Convention

All experiments after RNG unification use **sequential draws**.
See `RNG_CONVENTION.md`.

### 3.2 Reference values (500 seeds)

| Quantity | Value |
|---|---|
| Wheel odometry mean error | 0.420164 m |
| VO mean error at vo_std = 0.050 | 0.420192 m |
| VO mean error at vo_std = 0.047 | 0.394980 m |
| VO mean error at vo_std = 0.053 | 0.445404 m |

### 3.3 Crossover (mean error)

**Direct measured crossover:** 0.049997 m/step

Confirmed by:
- Extrapolation from refined test (~0.049997)
- Direct measurement in 0.047-0.053 range (500 seeds)
- At vo_std = 0.050: difference = +0.000028 m (within display precision)

### 3.4 Previous extrapolation confirmed

The crossover estimate from the refined test (extrapolated to ~0.049997) is
confirmed by direct measurement. No extrapolation is now relied upon.

---

## 4. What Track A Establishes

| ✅ Established | ❌ Not established |
|---|---|
| Position error tool works (Level 1) | That VO is better than wheel odometry in reality |
| Difference is consistent across seeds | That VO outperforms under real conditions |
| Linear relation between noise and error | That noise model reflects real sensors |
| Crossover at ~0.050 m/step | That 0.050 is a universal threshold |
| RNG method affects comparability | That any specific VO algorithm was tested |

**Track A is a measurement tool validation, not a VO performance claim.**

---

## 5. What Track A Does Not Establish

- **Generalization beyond this simulation:** The crossover value 0.049997 is
  specific to this noise model (additive Gaussian, sequential draws), this
  trajectory model (2D, 100 steps, 0.5 m/step), and this RNG mechanism.
- **Real VO performance:** No actual VO algorithm was tested. The "VO" in
  Track A is a synthetic noise process, not a real estimator.
- **Covariance calibration:** Track A measured mean error only. It did not
  evaluate whether any declared covariance is consistent with observed error.
- **Universal applicability:** The finding that VO loses advantage at vo_std ≈
  wheel_std is a property of the linear noise model, not a general law.

---

## 6. Files Preserved (Not Modified)

All Track A output files remain in `simulation/localization/output/`:

- position_error_results.csv
- seed_sweep_runs.csv, seed_sweep_summary.csv
- vo_noise_sensitivity_runs.csv, vo_noise_sensitivity_summary.csv
- vo_crossover_runs.csv, vo_crossover_summary.csv
- vo_crossover_distribution_summary.csv
- vo_crossover_refined_runs.csv, vo_crossover_refined_summary.csv
- vo_crossover_direct_runs.csv, vo_crossover_direct_summary.csv

No file is overwritten. No experiment is re-run.

---

## 7. Track B

Track B (covariance calibration via NEES) is a **separate track**.
Track A results do not constitute evidence for Track B.
Track B does not reopen Track A.

---

## 8. Status

```

Track A: CLOSED — 2026-12-02
Track B: OPEN — awaiting first experiment

```

Track A is frozen. No modification to Track A experiments or results
is authorized without a separate explicit PI decision.
