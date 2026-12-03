# B3-R — VO Data-Lineage and Covariance Readiness Inspection

**Project:** DeepSpace
**Experiment:** DS-EXP-02
**Track:** B — NEES Validation
**Document Type:** Readiness Inspection Report
**Status:** COMPLETED
**Classification:** NOT READY
**Date:** 2026-12-02
**Author:** Samir Baladi
**Decision:** B3-R-α (PI)

---

## 1. Purpose

This inspection determines whether the existing Visual Odometry simulation
outputs in the DeepSpace repository can support an empirical NEES evaluation.

**Question:** Does the existing codebase contain actual Visual Odometry
estimates, with per-estimate covariance, aligned with 6-DOF Ground Truth and
timestamps?

**Mode:** Inspection only. No implementation. No modification. No experiment.

---

## 2. Scope of Inspection

### 2.1 Files Inspected

| Category | Count | Path |
|---|---|---|
| Python files | 11 | `simulation/localization/*.py` |
| CSV output files | 19 | `simulation/localization/output/*.csv` |
| Recorded datasets | 0 | — |
| Image datasets | 0 | — |
| Ground Truth 6-DOF files | 0 | — |
| VO covariance outputs | 0 | — |

### 2.2 Python Files

```

simulation/localization/
├── test_position_error.py
├── test_position_error_seed_sweep.py
├── test_vo_noise_sensitivity.py
├── test_vo_crossover.py
├── test_vo_crossover_refined.py
├── test_vo_crossover_direct.py
├── test_nees_synthetic.py
├── test_nees_covariance_validity.py
├── test_nees_chi2.py
├── audit_rng_consistency.py
└── audit_crossover_distribution.py

```

No file named `vo_estimator.py`, `visual_odometry.py`, `vo_pipeline.py`, or
similar exists.

---

## 3. What Was Found

### 3.1 The "VO" estimates are synthetic noise, not an algorithm

**Source:** `test_position_error.py`, lines 60–72

```python
vo_positions = np.zeros((N_STEPS, 2))
for i in range(1, N_STEPS):
    heading = headings[i]
    delta = STEP_LENGTH * np.array([np.cos(heading), np.sin(heading)])
    noise = rng.normal(0, VO_NOISE_STD, size=2)
    vo_positions[i] = vo_positions[i - 1] + delta + noise
```

Mathematical definition:

```
vo[i] = vo[i-1] + delta[i] + noise[i]
noise[i] ~ N(0, VO_NOISE_STD² I₂)
```

This is a synthetic noise model, not a Visual Odometry algorithm. It does
not use images, camera models, epipolar geometry, feature matching, or any
estimation procedure.

3.2 No covariance is produced by any VO code

A grep on covariance|Sigma|cov( across simulation/localization/*.py
returns results only from three files:

File Covariance present Purpose
test_nees_synthetic.py ✅ Synthetic test fixtures (Sigma_true_2d, Sigma_true_6d)
test_nees_covariance_validity.py ✅ Synthetic test fixtures (Sigma_2d_valid, Sigma_nonsym, ...)
test_nees_chi2.py ✅ Synthetic test fixtures (Sigma_2d, Sigma_6d, Sigma_declared)

None of these covariance matrices is associated with any VO estimate. They
are all generated inside their respective tests to validate NEES tooling.

The Track A files (test_position_error.py, test_vo_crossover*.py, etc.)
produce vo_x, vo_y, vo_error only — no covariance.

3.3 Ground Truth is 2D only

position_error_results.csv columns:

```
step, gt_x, gt_y, wheel_x, wheel_y, wheel_error, vo_x, vo_y, vo_error
```

Only gt_x and gt_y exist. No gt_z, no roll, no pitch, no yaw.

A 6-DOF NEES requires 6-DOF Ground Truth. The existing data cannot support
6-DOF NEES.

3.4 No timestamps

All CSV files use step or sample as index. No acquisition time, no
processing time, no output time. Temporal alignment is not supported by the
existing data.

3.5 No recorded dataset, no images

No .bag, .h5, .hdf5, .npy, or .npz files exist in the repository
relating to Visual Odometry. No image data exists.

---

4. Distinctions Preserved

Category What exists What does not exist
Synthetic NEES validation B1, B1.1, B2 — validated —
Synthetic position-error experiments Track A — closed —
Real VO estimation ❌ No algorithm
VO-produced covariance ❌ No estimator covariance
6-DOF Ground Truth ❌ Only 2D
Timestamps ❌ Index only
Recorded image dataset ❌ No images

The success of B1/B1.1/B2 validates NEES tooling, not VO estimation.

---

5. Missing Elements for B3-E (Empirical NEES Evaluation)

# Element Status Required for
1 VO algorithm Missing All VO estimation
2 VO covariance per estimate Missing NEES computation
3 6-DOF Ground Truth Missing (2D only) 6-DOF NEES
4 Timestamps Missing Temporal alignment
5 Recorded or simulated dataset Missing Data source
6 Pose + covariance alignment Missing NEES per sample

B3-E cannot be opened until all six elements exist.

---

6. Readiness Classification

NOT READY

Reasons:

1. No actual VO algorithm exists — only synthetic noise.
2. No covariance is produced by any VO code — all Sigma_* are test fixtures.
3. Ground Truth is 2D only — 6-DOF NEES is not computable.
4. No timestamps — temporal alignment is not supported.
5. No recorded dataset, no images — no real VO evaluation possible.

---

7. Decision

B3-R-α (PI Decision):

· B3-R is COMPLETED as a readiness inspection.
· Track B is CLOSED AT B2.
· B3-E is NOT OPENED.
· No VO implementation is authorized by this closure.
· No external dataset acquisition is authorized by this closure.

The readiness question has been answered conclusively within the inspected
scope.

---

8. Status After This Report

```
B1    — CLOSED (CORE VALIDATION PASSED)
B1.1  — CLOSED (COVARIANCE HARDENING PASSED)
B2    — CLOSED (CHI-SQUARE VALIDATION PASSED)
B3-R  — COMPLETED (NOT READY)
B3-E  — NOT OPENED
Track B: CLOSED AT B2

Track A: CLOSED (2026-12-02)
```

---

9. What This Report Does Not Do

· ❌ Does not implement VO.
· ❌ Does not introduce external datasets.
· ❌ Does not open B3-E.
· ❌ Does not modify NEES calculations.
· ❌ Does not reopen B1, B1.1, or B2.
· ❌ Does not modify any experimental results or historical CSV files.
· ❌ Does not claim any VO capability.

---

10. Research Note

The success of NEES validation does not imply the success of VO estimation
validation.

B1/B1.1/B2 validated measurement tools in a synthetic scope. B3-R established
that transition to real VO evaluation requires a data source and estimator
structure that do not currently exist.

Closing Track B at B2 does not close DeepSpace. It closes a research track
within DeepSpace. A future decision on a VO data source is a separate research
decision, not an automatic extension of Track B.
