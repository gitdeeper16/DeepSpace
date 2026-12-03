# DS-EXP-07 & DS-EXP-08 — Combined Experimental Record

**Version:** v0.4.0
**Sequence:** ADVIO-15 (Office 03)
**Scope:** single-sequence pilot; not generalizable.
**Status:** both experiments complete; documentation closed.

---

## 1. Purpose of this record

Consolidated scientific documentation for:

- **DS-EXP-07 — 3D Consistency Check**
- **DS-EXP-08 — Temporal Localization of 3D Divergence**

Individual reports:

- `DS-EXP-07_3D_Consistency_Check.md`
- `DS-EXP-08_Temporal_Localization_of_3D_Divergence.md`

This combined record ties them together.

---

## 2. Data

| Source | File | Rate | Rows |
|--------|------|------|------|
| ARCore | `data/advio/advio-15/pixel/arcore.csv`      | 30 Hz  | 1529 |
| ARKit  | `data/advio/advio-15/iphone/arkit.csv`       | 60 Hz  | 3105 |
| GT     | `data/advio/advio-15/ground-truth/pose.csv`  | 100 Hz | 5206 |

Derived artifacts:

- `advio_3d_consistency.csv` (from DS-EXP-07)
- `advio_3d_divergence.csv` (from DS-EXP-08)

Scripts:

- `analyze_advio_3d_consistency.py`
- `analyze_advio_3d_divergence.py`
- `docs/v0.4.0/generate_figures.py`

---

## 3. Metrics — what they measure and what they do not

| Metric | Frame-invariant? | Scale-sensitive? | Purpose |
|--------|------------------|------------------|---------|
| Per-axis increment correlation | No | Yes | Diagnostic (axis agreement) |
| 3D increment magnitude correlation (||d||) | Yes | Yes | Primary consistency signal |
| Cumulative displacement norm | Yes | Yes | Shape + scale consistency |
| Pairwise 3D gap | Yes | Yes | Divergence localization |
| Gap rate d(gap)/dt | Yes | Yes | Timing of divergence |
| Umeyama residual | N/A (post-alignment) | N/A | Secondary only |

No metric here uses covariance or any probabilistic consistency
statistic. NEES is not applicable — no valid covariance source exists
in `arcore.csv`.

---

## 4. Consolidated figures

All figures regenerated from original CSVs via
`docs/v0.4.0/generate_figures.py`. No manually-copied data.

**DS-EXP-07**

- `DS07_fig01_per_axis_increment_corr.png`
- `DS07_fig02_3d_increment_magnitude_corr.png`
- `DS07_fig03_cumulative_displacement_norm.png`
- `DS07_fig04_windowed_increment_corr.png`
- `DS07_fig05_umeyama_residuals.png`

**DS-EXP-08**

- `DS08_fig06_pairwise_gaps_over_time.png`
- `DS08_fig07_mean_gaps_by_window.png`
- `DS08_fig08_final_period_1s_divergence.png`
- `DS08_fig09_gap_rate_time_series.png`

---

## 5. Consolidated findings

1. **No strong 3D motion agreement** between any pair of sources
   (max ||d|| correlation = 0.5266, ARKit <-> GT).
2. **ARCore <-> ARKit net vertical agreement (DS-EXP-05) does not
   survive incremental analysis** (r_y = 0.1445, DS-EXP-06/07).
3. **Umeyama does not close the gap** (mean residual 0.77–1.09 m).
4. **Divergence is non-monotonic and occurs in two regimes:**
   early (~20–23 s) VIO-GT divergence, late (~40–46 s)
   re-organization coincident with the ARCore vertical event.
5. **No ranking of ARCore vs ARKit is supported** by the data.
6. **No cause attribution is supported.** Relocalization, scale
   drift, axis mis-definition, and GT artifact all remain possible.

---

## 6. Explicit non-claims

The following are **not** established and must not be inferred:

- Neither platform is "more accurate" than the other.
- GT is not a MoCap-quality reference (see Section 7).
- Decreasing 3D gap does **not** mean accuracy recovery.
- The vertical event at 40–46 s is **not** attributed to
  relocalization (no log evidence), to drift (no linear model), or
  to axis mismatch (would affect all axes equally; the ||d|| deficit
  is present on x and z too).
- No consistency covariance can be computed (no covariance columns
  in `arcore.csv`).

---

## 7. GT reference caveat

ADVIO ground truth is built from **fiducial markers plus
interpolation**, not from an independent motion-capture system.
It is the **best available reference** for this sequence, but it is
not a MoCap-quality ground truth. All residuals and gaps reported
here inherit this limitation.

---

## 8. Known documentation gaps

- **Gap-rate statistics per pair** (Section 4.5 of DS-EXP-08):
  exact mean/std/max values exist in `advio_3d_divergence.csv`;
  not transcribed into the report to avoid copy errors.
- **Final gaps** (Section 4.2 of DS-EXP-08): available in
  `advio_3d_divergence.csv`; not transcribed for the same reason.
- **Umeyama R, t matrices** (Section 4.5 of DS-EXP-07): printed at
  runtime. Not saved in a separate log file. If needed, re-run
  `analyze_advio_3d_consistency.py` and capture stdout.

---

## 9. Status

- DS-EXP-07: complete
- DS-EXP-08: complete
- Figures: generated from raw CSVs
- Original result files: unmodified
- DS-EXP-09: **not started**
