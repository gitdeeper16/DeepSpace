# DS-EXP-07 — 3D Consistency Check (ARCore vs ARKit vs GT)

**Sequence:** ADVIO-15 (Office 03)
**Status:** complete
**Scope:** single-sequence pilot; results do not generalize.

---

## 1. Objective

Determine whether the three trajectory sources in ADVIO-15 (ARCore,
ARKit, GT) exhibit **movement consistency in three dimensions** —
beyond the vertical-axis analysis of DS-EXP-03 through DS-EXP-06.

DS-EXP-03–06 established that:

- No tracking loss or timestamp irregularity is visible in ARCore.
- The vertical error is not a linear drift (R² = 0.10 in DS-EXP-03).
- ARCore and ARKit exhibit similar **net** vertical displacement, but
  their **incremental** vertical motion is nearly uncorrelated
  (r = 0.1445 across the full sequence, DS-EXP-06).

DS-EXP-07 extends the analysis to all three axes, using both
frame-dependent and frame-invariant metrics.

---

## 2. Data and temporal scope

| Source | Rows | Rate | Time span |
|--------|------|------|-----------|
| ARCore | 1529 | 30 Hz | 0.876 – 51.800 s |
| ARKit  | 3105 | 60 Hz | 0.316 – 52.038 s |
| GT     | 5206 | 100 Hz | 0.000 – 52.056 s |

**Shared interval:** 0.876 – 51.800 s. All sources interpolated onto
the ARKit 60 Hz timeline. Increments computed **after** interpolation.

---

## 3. Method

- **A. Per-axis increment correlation** (frame-dependent, diagnostic).
  `corr(Δa_axis, Δb_axis)` for each pair and axis.
- **B. 3D increment magnitude correlation** (rotation-invariant,
  scale-sensitive). `corr(‖Δa‖, ‖Δb‖)`.
- **C. Cumulative displacement norm** (rotation-invariant,
  scale-sensitive). `‖p(t) − p(t0)‖`.
- **D. Windowed (10 s) per-axis increment correlation.**
- **E. Umeyama per-platform → GT** (secondary diagnostic only).

Metrics B and C are the primary consistency signals because they are
invariant under rigid rotation. Metric A is diagnostic of axis
alignment.

---

## 4. Quantitative results

### 4.1 Per-axis increment correlation (A)

| Pair              | x        | y        | z        |
|-------------------|----------|----------|----------|
| ARCore ↔ ARKit    | +0.6617  | +0.1445  | +0.4031  |
| ARCore ↔ GT       | +0.5034  | +0.0184  | +0.1492  |
| ARKit  ↔ GT       | +0.7343  | +0.3016  | +0.3545  |

### 4.2 3D increment magnitude correlation (B)

| Pair              | r       |
|-------------------|---------|
| ARCore ↔ ARKit    | +0.4367 |
| ARCore ↔ GT       | +0.4246 |
| ARKit  ↔ GT       | +0.5266 |

### 4.3 Cumulative displacement norm (C)

| Source  | Final ‖d‖ (m) | Ratio vs GT |
|---------|---------------|-------------|
| ARCore  | 2.2479        | 0.7333      |
| ARKit   | 2.5009        | 0.8159      |
| GT      | 3.0653        | 1.0000      |

### 4.4 Windowed increment correlations (D)

See Fig 04. Representative values:

- **10.9–20.9 s**: ARKit ↔ GT reaches r = 0.618 (y) and r ≈ 0.75 (|d|);
  ARCore ↔ GT stays near 0.04.
- **20.9–30.9 s**: ARKit ↔ GT strongest (y = 0.752, |d| = high);
  ARCore ↔ GT weak (y = 0.160).
- **40.9–50.9 s**: ARKit ↔ GT rises to r = 0.871 (y) and 0.824 (|d|);
  ARCore ↔ ARKit remains ≤ 0.27.

### 4.5 Umeyama residuals (E, secondary)

| Platform | mean err (m) | median err (m) | final err (m) |
|----------|--------------|----------------|---------------|
| ARCore   | 1.0884       | 1.1192         | 0.4576        |
| ARKit    | 0.7720       | 0.7020         | 0.3489        |

Full R and t matrices are preserved in the original run log
(`docs/v0.4.0/run_logs/` — to be populated if not already present).

---

## 5. Figures

### Fig 01 — Per-axis increment correlation
![Fig 01](figures/DS07_fig01_per_axis_increment_corr.png)

*Pearson r for per-axis increments. Frame-dependent: only meaningful
if the two sources share axes. Diagnostic, not conclusive.*

### Fig 02 — 3D increment magnitude correlation
![Fig 02](figures/DS07_fig02_3d_increment_magnitude_corr.png)

*Pearson r for ‖Δp‖. Rotation-invariant. Sensitive to scale.*

### Fig 03 — Cumulative displacement norm over time
![Fig 03](figures/DS07_fig03_cumulative_displacement_norm.png)

*x: time [s], y: ‖displacement‖ [m]. Start-anchored, no rotation.*

### Fig 04 — Windowed increment correlations
![Fig 04](figures/DS07_fig04_windowed_increment_corr.png)

*Pearson r in 10 s windows, per axis and for ‖Δ‖.*

### Fig 05 — Umeyama residuals vs GT
![Fig 05](figures/DS07_fig05_umeyama_residuals.png)

*Position error after independent Umeyama alignment of each platform
to GT. Secondary diagnostic; not a ranking metric.*

---

## 6. Interpretation

- **All three pairwise 3D increment-magnitude correlations are in the
  moderate-to-weak range (0.42–0.53).** No pair of sources tracks the
  same 3D motion cleanly.
- **ARCore and ARKit are the closest pair** on |Δ| (r = 0.4367) — but
  still far from the >0.9 agreement expected if both tracked the same
  motion. Their apparent agreement in **net** vertical displacement
  (noted in DS-EXP-05) is not reflected in incremental motion.
- **ARCore ↔ GT is the weakest pair** on |Δ| (r = 0.4246). ARKit ↔ GT
  is stronger (0.5266).
- **Cumulative displacement:** ARCore reaches 73.3% of GT's final
  ‖d‖, ARKit 81.6%. The gap is not constant in time — Fig 03 shows
  the two VIO sources trail GT by different amounts throughout.
- **Umeyama does not close the gap:** residual means remain 0.77–1.09
  m, an order of magnitude larger than typical VO evaluation values
  for a 50 s sequence.

---

## 7. Limitations

- **Frame-dependence of Section A.** Per-axis correlation depends on
  axis agreement between sources, which is not guaranteed. Only
  Sections B and C are frame-invariant.
- **Scale-dependence of Sections B and C.** VIO scale is not identical
  to GT scale; part of the |Δ| correlation deficit may come from
  scale mismatch rather than tracking error.
- **Translation-only anchoring** (used in DS-EXP-08) does not remove
  rotation; DS-EXP-07 Section E applies Umeyama but only as a
  secondary diagnostic.
- **No covariance** available in `arcore.csv`. NEES and consistency
  covariances are therefore **deferred**.
- **GT is not a MoCap reference.** ADVIO GT is built from fiducial
  markers and interpolation; it is not an independent MoCap ground
  truth. Treating it as a perfect reference is not justified.
- **Single sequence.** These results do not generalize beyond
  ADVIO-15.

---

## 8. Experimental conclusion

DS-EXP-07 establishes that ARCore, ARKit, and GT do **not** exhibit
strong 3D motion consistency on ADVIO-15. The finding holds under a
rotation-invariant metric (|Δ|), so it cannot be explained by frame
mismatch alone.

The experiment **does not** rank the platforms, does **not** attribute
the divergence to a specific technical cause, and does **not** allow
any accuracy claim. It establishes a **measurable divergence** that
must be localized in time — which is exactly the purpose of DS-EXP-08.
