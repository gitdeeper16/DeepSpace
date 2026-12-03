# DS-EXP-09 — Estimator Comparison Baseline (A2-R2)

**Version:** v0.4.0
**Date:** 2026-12-03
**Coverage target:** A2-R2 (from `COVERAGE_GAPS.md`)
**Authorization:** `COVERAGE_DECISIONS.md` §2.1
**Status:** COMPLETED — 2026-12-03

---

## 1. Objective

Formalize ARCore and ARKit as **external state estimators** and
ADVIO GT as an **independent reference**, then characterize the
estimation error of each platform against GT.

This addresses A2-R2:

> "Compare estimated states against independently established
> reference information."

DS-EXP-07 and DS-EXP-08 already produced the underlying evidence.
DS-EXP-09 **re-presents** that evidence under the estimator-
comparison framing that A2-R2 requires, with explicit scope
limits.

---

## 2. Data and temporal scope

- **Sequence:** `advio-15` (Office 03). Only this sequence is
  available in the repository (confirmed by resource check).
- **ARCore trajectory:** `data/advio/advio-15/pixel/arcore.csv`
  (30 Hz, 0.876–51.800 s).
- **ARKit trajectory:** `data/advio/advio-15/iphone/arkit.csv`
  (60 Hz, 0.316–52.038 s).
- **GT trajectory:** `data/advio/advio-15/ground-truth/pose.csv`
  (100 Hz, 0.000–52.056 s).
- **Common window:** 0.876–51.800 s, interpolated to ARKit
  timeline (60 Hz).

No new data acquisition. No sequence changes.

---

## 3. Method

### 3.1 Estimators and reference

- **Estimator E1:** ARCore (external platform).
- **Estimator E2:** ARKit (external platform).
- **Reference R:** ADVIO GT (fiducial-marker-derived, not MoCap).

### 3.2 Metrics

For each estimator against R:

1. **Position error at each timestamp:**
   `e(t) = ‖ p_est(t) − p_ref(t) ‖`
   after optimal Umeyama rigid alignment
   (rotation + translation, no scale).

2. **Error characterization (mean, median, RMSE, max, final).**

3. **Error time-series** (Fig 1).

4. **Inter-estimator difference** (ARCore vs ARKit, no GT):
   `d(t) = ‖ p_ARCore(t) − p_ARKit(t) ‖`
   after optimal rigid alignment between the two platforms.

### 3.3 What is **not** tested

- No DeepSpace native estimator is implemented or evaluated.
- No estimator redesign, tuning, or comparison to internal
  DeepSpace modules.
- ADVIO GT is not treated as MoCap.

---

## 4. Expected outputs

- `docs/v0.4.0/DS-EXP-09_Estimator_Comparison_Baseline.md`
  (this file, populated with results).
- Figure: `docs/v0.4.0/figures/DS09_fig01_position_error_timeseries.png`.
- Figure: `docs/v0.4.0/figures/DS09_fig02_inter_estimator_difference.png`.
- Summary table (mean / median / RMSE / max / final per
  estimator).

---

## 5. Limitations (declared before execution)

- **Single sequence:** only `advio-15`. Results do not generalize.
- **External platforms:** ARCore and ARKit are not DeepSpace's
  estimators. The experiment measures how well their reported
  states track GT.
- **GT quality:** ADVIO GT is fiducial-marker-derived, not MoCap.
  All residuals inherit this limitation.
- **Scale:** Umeyama alignment is rigid (no scale). Scale mismatch
  between platform output and GT will appear as residual error
  and is not corrected.
- **No covariance:** ARCore provides no covariance; NEES cannot
  be computed.
- **No inter-platform synchronization:** ARCore and ARKit are
  independently timestamped and may have offset. Only common
  window is used.

---

## 6. Results

### 6.1 Summary table

| Comparison | mean | median | RMSE | max | final |
|------------|------|--------|------|-----|-------|
| ARCore vs GT | 1.0884 m | 1.1192 m | 1.2150 m | 2.3010 m | 0.4576 m |
| ARKit vs GT | 0.7720 m | 0.7020 m | 0.9036 m | 2.2369 m | 0.3489 m |
| ARCore vs ARKit | 0.7027 m | 0.7649 m | 0.7787 m | 1.2458 m | 0.0891 m |

Saved: `docs/v0.4.0/DS-EXP-09_summary.csv`.

### 6.2 Figures

![Fig 01](figures/DS09_fig01_position_error_timeseries.png)

*Fig 01 — Position error after Umeyama alignment. x: time [s], y: error [m].*

![Fig 02](figures/DS09_fig02_inter_estimator_difference.png)

*Fig 02 — Inter-estimator difference (ARCore vs ARKit). x: time [s], y: difference [m].*

### 6.3 Observations

- **Both platforms track GT within ~0.7–1.1 m mean error.** This is
  the expected order of magnitude for VIO on a 50 s indoor sequence
  without scale correction and without MoCap reference.
- **ARKit has lower mean/median/RMSE than ARCore on this sequence.**
  This is a single-sequence observation, not a general ranking.
  The difference could be due to platform hardware, tracking
  quality, timestamp synchronization, or scene-specific factors.
  None of these is isolated in this experiment.
- **ARCore and ARKit are closer to each other than to GT.** The
  inter-estimator mean (0.7027 m) is *lower* than both platforms'
  error vs GT (0.7720 m, 1.0884 m). This is consistent with GT
  representing a different reference frame or trajectory path
  (see DS-EXP-07/08 findings on GT divergence).
- **Final errors are much lower than mean errors for all three
  comparisons.** The error is concentrated in the middle of the
  sequence, not accumulating at the end. This is consistent with
  DS-EXP-08's finding that the VIO-GT gap peaks around
  t ≈ 20–23 s and partly recovers.

### 6.4 What this experiment establishes

- A2-R2 (compare estimated states against independently established
  reference) is **addressed** under the scope defined in §2.1 of
  `COVERAGE_DECISIONS.md`.
- Both external platforms produce state estimates that track the
  ADVIO-15 GT within a measurable but non-trivial error band.

### 6.5 What this experiment does **not** establish

- **No ranking of ARCore vs ARKit** as estimators is supported by
  a single sequence. The observed ARKit-better-than-ARCore result
  is one data point.
- **No cause attribution.** The origin of the residual error (GT
  quality, platform-specific drift, timestamp offset, scale) is
  not isolated.
- **No DeepSpace estimator was evaluated.** Both platforms are
  external.
- **No covariance, no NEES.** ARCore provides no covariance;
  consistency metrics are not computable.

---

## 7. Experimental conclusion

DS-EXP-09 addresses A2-R2 by formalizing ARCore and ARKit as
external state estimators against ADVIO GT, with explicit scope
limits. The experiment confirms that both platforms track GT
within a ~0.7–1.1 m mean error band on this single sequence, and
that both are closer to each other than to GT.

The result does not rank the platforms and does not attribute
the residual error to a specific mechanism. These limits are
declared in §5 and reinforced by §6.5.

**Coverage status for A2-R2:** `COVERED` — with the scope limits
declared in §2.1 of `COVERAGE_DECISIONS.md`.

---

**Authorization:** `COVERAGE_DECISIONS.md` §2.1 — APPROVED
**Status:** COMPLETED — 2026-12-03
