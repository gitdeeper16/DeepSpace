# Track B2 Closure — Statistical Chi-square Validation

**Experiment:** DS-EXP-02
**Track:** B2 — Statistical Chi-square Validation
**Status:** CLOSED — 2026-12-02
**Decision by:** Samir Baladi — Principal Investigator

---

## 1. Scope

B2 validated that the empirical distribution of NEES is statistically
consistent with the theoretical chi-square distribution chi2_k for
correctly calibrated covariance, and that chi-square-based tests detect
miscalibration in both directions.

B2 is a **synthetic validation**. It does not evaluate any real VO system.

---

## 2. What B2 Tested

| Case | Covariance declared | Expected E[NEES] |
|---|---|---|
| 2d_correct | = Sigma_true | 2.0 |
| 2d_x2 | = 2 * Sigma_true | 1.0 |
| 2d_x0.5 | = 0.5 * Sigma_true | 4.0 |
| 6d_correct | = Sigma_true | 6.0 |
| 6d_x2 | = 2 * Sigma_true | 3.0 |
| 6d_x0.5 | = 0.5 * Sigma_true | 12.0 |

Sample size: 2000 per case. Seed: 42. SciPy: 1.18.0.

---

## 3. Results

### 3.1 Correct cases

| Case | Mean NEES | KS p-value | Coverage 95% |
|---|---|---|---|
| 2d_correct | 1.9997 | 0.8752 | 94.15% |
| 6d_correct | 6.0549 | 0.4023 | 95.50% |

Both correct cases are statistically consistent with chi2_k (KS p > 0.05),
and their means, variances, and empirical coverages are within accepted bands.

### 3.2 Miscalibrated cases

| Case | Mean NEES | Ratio to expected | KS p-value |
|---|---|---|---|
| 2d_x2 | 0.9998 | 0.4999 | ~0 (rejected) |
| 2d_x0.5 | 3.9994 | 1.9997 | ~0 (rejected) |
| 6d_x2 | 3.0274 | 0.5046 | ~0 (rejected) |
| 6d_x0.5 | 12.1097 | 2.0183 | ~0 (rejected) |

All four miscalibrated cases are rejected by KS test, confirming that the
chi-square framework detects both over-conservative and over-optimistic
covariance.

### 3.3 Summary checks

14/14 checks passed (7 per dimension).

---

## 4. What B2 Establishes

| ✅ Established | ❌ Not established |
|---|---|
| NEES distribution matches chi2_k for correct covariance | That any real VO covariance is calibrated |
| chi2 test detects over-conservative covariance | That VO on real data behaves this way |
| chi2 test detects over-optimistic covariance | That simulation noise model is realistic |
| Coverage matches theoretical quantiles | That findings generalize beyond synthetic |

**B2 validates the NEES measurement framework, not any physical system.**

---

## 5. Limitations

- **Synthetic data only.** No VO system was evaluated.
- **Gaussian noise model only.** Non-Gaussian, time-correlated, or state-dependent
  noise is not covered.
- **Independent samples assumed.** Within-trial correlation is not modeled.
- **2D and 6D only.** Other dimensions are not tested.

---

## 6. Files Preserved

```

simulation/localization/output/nees_chi2_results.csv
Rows: 6
Cases: 2d_correct, 2d_x2, 2d_x0.5, 6d_correct, 6d_x2, 6d_x0.5
Columns: 22
Status: 6/6 OK

```

No B1, B1.1, or Track A file was modified.

---

## 7. Track B Status After B2

```

B1    — CLOSED (CORE VALIDATION PASSED)
B1.1  — CLOSED (COVARIANCE HARDENING PASSED)
B2    — CLOSED (CHI-SQUARE VALIDATION PASSED)

B3    — NOT OPENED (readiness check pending)
Real VO NEES: NOT EVALUATED

```

---

## 8. What B3 Would Require

Before opening B3 (NEES on real VO data), the following must be verified:

1. **VO outputs exist** with per-estimate pose and covariance.
2. **Ground truth exists** with 6-DOF (position + orientation) reference.
3. **Timestamps align** between VO outputs and ground truth.
4. **Covariance representation** is consistent with the NEES formula used.

If any of these is missing, B3 cannot proceed and the gap must be documented.

**B3 is NOT opened by this closure.** A separate readiness check precedes it.
