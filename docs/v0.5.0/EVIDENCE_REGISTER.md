# DeepSpace v0.5.0 — Evidence Register

**Version:** v0.5.0
**Status:** OPEN — evidence extended with DS-EXP-09 and DS-EXP-10
**Created:** 2026-12-02
**Stage:** evidence inventory (no interpretation)

---

## 0. Purpose and discipline

This register is an **inventory** of the evidence produced and
documented in v0.4.0. It is **not** an interpretation stage. Every
numeric value recorded here carries a source reference. Observations
are logged; conclusions are deferred.

Discipline rules applied throughout this document:

1. Each value is quoted **as documented** in the source report.
2. If a value exists in CSV but was not transcribed into the report,
   the CSV is cited as the source, not a manually copied number.
3. No value is recomputed here.
4. No observation is upgraded to a finding in this document.
5. Any proof gap is recorded explicitly.

---

## 1. Evidence table

Columns:

- **ID** — stable identifier.
- **Recorded result** — numeric value or statement, as documented.
- **Source** — file, section, figure (or CSV column).
- **Measurement type** — correlation / distance / rate / displacement / other.
- **Derivation** — raw / derived / post-alignment.
- **Invariance / Dependency** — frame-dependent, rotation-invariant,
  scale-sensitive, etc.
- **Reproducibility** — `from-source` (value is directly in the cited
  source) or `not-independently-verified` (no independent numerical
  check exists).
- **Limitations** — known caveats specific to this entry.

### 1.1 DS-EXP-01 — Measurement Adequacy Analysis (Category A)

DS-EXP-01 is a **measurement adequacy analysis**, not an executed
experiment. Its content is analytical and methodological; there are
no numeric measurements to inventory. Entries here are recorded
under **Category A — Analytical Evidence** (§2), distinct from E1,
E2, E3.

Source file: `docs/v0.4.0/DS-EXP-01_Measurement_Adequacy_Analysis.md`.
Source status remains **DRAFT — ANALYSIS**. No modification to v0.4.0.

| ID | Recorded result | Source | Type | Derivation | Invariance | Reproducibility | Limitations |
|----|-----------------|--------|------|------------|------------|-----------------|-------------|
| E-01-01 | Constraint C-01: no field robotic platform available | DS-EXP-01 §(C-01) | constraint | n/a | n/a | from-source | project constraint, not a measurement |
| E-01-02 | Four measurement levels L1–L4 defined | DS-EXP-01 §(levels) | methodological classification | n/a | n/a | from-source | analytical construct |
| E-01-03 | Track A: verifiable at L1 and L3; conditional at L2 | DS-EXP-01 (Track A) | adequacy assessment | n/a | n/a | from-source | depends on L1–L4 definitions |
| E-01-04 | Track B: verifiable at L1 and L3; conditional at L2 on a 6-DOF reference | DS-EXP-01 (Track B) | adequacy assessment | n/a | n/a | from-source | depends on L1–L4 definitions |
| E-01-05 | L4 out of scope per C-01 | DS-EXP-01 §(L4) | scope limitation | n/a | n/a | from-source | derives from C-01 |
| E-01-06 | Checkability preconditions: D-9, D-10, D-11, D-16, δ, α, β | DS-EXP-01 §(Checkability) | preconditions | n/a | n/a | from-source | conditions, not results |
| E-01-07 | AQ-1 through AQ-7 remain preconditions for decisions D-1 through D-16 | DS-EXP-01 §(AQ) | open preconditions | n/a | n/a | from-source | status as of the analysis date |

> **Classification note:** entries E-01-01 through E-01-07 are
> **analytical and methodological records**, not raw measurements.
> They are recorded here under **Category A**, distinct from E1, E2,
> E3. Their purpose is to inventory the analytical foundations of
> DS-EXP-01, not to promote its statements to experimental findings.

> **External reference (not DeepSpace result):** §5.2 of DS-EXP-01
> cites NASA MER data — specifically, that wheel odometry error
> exceeds 10 % while VO error stays below 1 %. This is an
> **external reference** used as context in the adequacy analysis.
> It is **not** a DeepSpace experimental result and is **not**
> recorded as an evidence entry in this register. Its source is
> NASA MER; its role in DS-EXP-01 is contextual, not evidentiary.

### 1.2 DS-EXP-07 — 3D Consistency Check

| ID | Recorded result | Source | Type | Derivation | Invariance | Reproducibility | Limitations |
|----|-----------------|--------|------|------------|------------|-----------------|-------------|
| E-07-01 | ARCore↔ARKit: x=+0.6617, y=+0.1445, z=+0.4031 | DS-EXP-07 §4.1 | per-axis increment correlation | derived | frame-dependent | from-source | axes must agree between sources |
| E-07-02 | ARCore↔GT: x=+0.5034, y=+0.0184, z=+0.1492 | DS-EXP-07 §4.1 | per-axis increment correlation | derived | frame-dependent | from-source | axes must agree between sources |
| E-07-03 | ARKit↔GT: x=+0.7343, y=+0.3016, z=+0.3545 | DS-EXP-07 §4.1 | per-axis increment correlation | derived | frame-dependent | from-source | axes must agree between sources |
| E-07-04 | ARCore↔ARKit: r=+0.4367 | DS-EXP-07 §4.2, Fig 02 | 3D increment magnitude correlation | derived | rotation-invariant, scale-sensitive | from-source | scale mismatch contributes |
| E-07-05 | ARCore↔GT: r=+0.4246 | DS-EXP-07 §4.2, Fig 02 | 3D increment magnitude correlation | derived | rotation-invariant, scale-sensitive | from-source | scale mismatch contributes |
| E-07-06 | ARKit↔GT: r=+0.5266 | DS-EXP-07 §4.2, Fig 02 | 3D increment magnitude correlation | derived | rotation-invariant, scale-sensitive | from-source | scale mismatch contributes |
| E-07-07 | ARCore final ‖d‖ = 2.2479 m (ratio 0.7333 vs GT) | DS-EXP-07 §4.3 | cumulative displacement norm | derived | rotation-invariant, scale-sensitive | from-source | start-anchored |
| E-07-08 | ARKit final ‖d‖ = 2.5009 m (ratio 0.8159 vs GT) | DS-EXP-07 §4.3 | cumulative displacement norm | derived | rotation-invariant, scale-sensitive | from-source | start-anchored |
| E-07-09 | GT final ‖d‖ = 3.0653 m | DS-EXP-07 §4.3 | cumulative displacement norm | derived | rotation-invariant, scale-sensitive | from-source | start-anchored |
| E-07-10 | ARCore: Umeyama mean 1.0884 m, median 1.1192 m, final 0.4576 m | DS-EXP-07 §4.5 | post-alignment position error | post-alignment | post-alignment (N/A) | from-source | alignment-dependent; secondary |
| E-07-11 | ARKit: Umeyama mean 0.7720 m, median 0.7020 m, final 0.3489 m | DS-EXP-07 §4.5 | post-alignment position error | post-alignment | post-alignment (N/A) | from-source | alignment-dependent; secondary |
| E-07-12 | Window 10.9–20.9 s: ARKit↔GT y r=0.618, ‖Δ‖ r≈0.75; ARCore↔GT y r≈0.04 | DS-EXP-07 §4.4, Fig 04 | windowed increment correlation | derived | per-metric | from-source | window size, axis-dependence |

> **Note:** DS-EXP-07 §4.5 explicitly flags the Umeyama R, t matrices
> as **not preserved in a separate log file** (Combined Record §8).
> Entry E-07-10/E-07-11 record the residual statistics only. The
> matrices themselves are a documented evidence gap.

### 1.3 DS-EXP-08 — Temporal Localization of 3D Divergence

| ID | Recorded result | Source | Type | Derivation | Invariance | Reproducibility | Limitations |
|----|-----------------|--------|------|------------|------------|-----------------|-------------|
| E-08-01 | ARCore↔ARKit: mean gap 0.8102 m, max gap 1.5273 m @ t=45.10 s | DS-EXP-08 §4.1 | pairwise 3D gap | derived | rotation-invariant, scale-sensitive | from-source | translation-only anchoring |
| E-08-02 | ARCore↔GT: mean gap 2.0812 m, max gap 4.1233 m @ t=23.01 s | DS-EXP-08 §4.1 | pairwise 3D gap | derived | rotation-invariant, scale-sensitive | from-source | translation-only anchoring |
| E-08-03 | ARKit↔GT: mean gap 1.8241 m, max gap 3.3993 m @ t=20.98 s | DS-EXP-08 §4.1 | pairwise 3D gap | derived | rotation-invariant, scale-sensitive | from-source | translation-only anchoring |
| E-08-04 | Initial gaps: all three pairs = 0 (by anchoring construction) | DS-EXP-08 §4.2 | pairwise 3D gap | derived | rotation-invariant | from-source | construction artifact |
| E-08-05 | Final gaps at t=51.78841s: ARCore↔ARKit=0.4407504410m; ARCore↔GT=1.5033419758m; ARKit↔GT=1.2456122115m | `advio_3d_divergence.csv`, last data row | pairwise 3D gap | derived | rotation-invariant, scale-sensitive | direct transcription from CSV | translation-only initial anchoring; no independent figure-value verification |
| E-08-06 | Gap-rate statistics per pair (mean/std/max, max\|rate\| @ t) | DS-EXP-08 §4.5 (deferred to `advio_3d_divergence.csv`) | gap rate d(gap)/dt | derived | rotation-invariant, scale-sensitive | from-source (CSV) | value not transcribed to Markdown |
| E-08-07 | Top-10 \|rate\| events: ARCore↔ARKit clustered ~40–46 s; ARCore↔GT ~22–23 s; ARKit↔GT ~20–21 s | DS-EXP-08 §4.6 | event timing | derived | rotation-invariant, scale-sensitive | from-source (runtime output) | exact times per event not transcribed to Markdown |
| E-08-08 | Two temporal regimes identified: early (~20–23 s) VIO↔GT divergence; late (~40–46 s) re-organization | DS-EXP-08 §6 | pattern | derived | n/a | from-source | regime boundaries qualitative |

> **Note:** Entries E-08-05 through E-08-07 use `advio_3d_divergence.csv`
> as the authoritative source, per DS-EXP-08 §4.5 and Combined Record
> §8. No values are copied here.

### 1.4 DS-EXP-09 — Estimator Comparison Baseline (A2-R2)

Source: `docs/v0.4.0/DS-EXP-09_Estimator_Comparison_Baseline.md`.
Data: `docs/v0.4.0/DS-EXP-09_summary.csv`.

| ID | Recorded result | Source | Type | Derivation | Invariance | Reproducibility | Limitations |
|----|-----------------|--------|------|------------|------------|-----------------|-------------|
| E-09-01 | ARCore vs GT: mean=1.0884, median=1.1192, RMSE=1.2150, max=2.3010, final=0.4576 (m) | DS-EXP-09 §6.1 | post-alignment position error | post-alignment | post-alignment (N/A) | from-source | single sequence; Umeyama rigid; external platform |
| E-09-02 | ARKit vs GT: mean=0.7720, median=0.7020, RMSE=0.9036, max=2.2369, final=0.3489 (m) | DS-EXP-09 §6.1 | post-alignment position error | post-alignment | post-alignment (N/A) | from-source | single sequence; Umeyama rigid; external platform |
| E-09-03 | ARCore vs ARKit: mean=0.7027, median=0.7649, RMSE=0.7787, max=1.2458, final=0.0891 (m) | DS-EXP-09 §6.1 | inter-estimator difference | post-alignment | post-alignment (N/A) | from-source | single sequence; no GT; Umeyama rigid |
| E-09-04 | Inter-estimator mean (0.7027) lower than each platform's error vs GT | DS-EXP-09 §6.3 | derived comparison | derived | N/A | from-source | single sequence; not a ranking |
| E-09-05 | Final errors much lower than mean errors for all three comparisons | DS-EXP-09 §6.3 | derived comparison | derived | N/A | from-source | consistent with DS-EXP-08 gap peak |

### 1.5 DS-EXP-10 — Navigation Output Suitability (A5-R1..R4)

Source: `docs/v0.4.0/DS-EXP-10_Navigation_Output_Suitability.md`.
Data: `docs/v0.4.0/DS-EXP-10_summary.csv`, `docs/v0.4.0/DS-EXP-10_perwaypoint.csv`.

| ID | Recorded result | Source | Type | Derivation | Invariance | Reproducibility | Limitations |
|----|-----------------|--------|------|------------|------------|-----------------|-------------|
| E-10-01 | ARCore pass rate = 71.43 % (30/42 waypoints), mean min dist = 0.4052 m, worst = 1.6846 m | DS-EXP-10 §6.2 | waypoint-following metric | derived | translation-only | from-source | single sequence; external platform; GT-derived waypoints |
| E-10-02 | ARKit pass rate = 71.43 % (30/42 waypoints), mean min dist = 0.3992 m, worst = 1.4864 m | DS-EXP-10 §6.2 | waypoint-following metric | derived | translation-only | from-source | single sequence; external platform; GT-derived waypoints |
| E-10-03 | Both platforms: 12/42 waypoints (28.57 %) missed at 0.5 m tolerance | DS-EXP-10 §6.4 | derived comparison | derived | translation-only | from-source | same waypoint set for both; misses not necessarily same set |
| E-10-04 | GT arc length = 21.176 m; waypoint count = 42 (0.5 m spacing) | DS-EXP-10 §6.1 | setup parameter | derived | N/A | from-source | full 3D path, includes turns |
| E-10-05 | ARKit slightly lower mean/median/worst min distances than ARCore | DS-EXP-10 §6.2 | derived comparison | derived | translation-only | from-source | differences small; single sequence; not a ranking |

### 1.6 Combined Record (DS-EXP-07 & DS-EXP-08)

| ID | Recorded result | Source | Type | Derivation | Invariance | Reproducibility | Limitations |
|----|-----------------|--------|------|------------|------------|-----------------|-------------|
| E-C-01 | No strong 3D motion agreement between any pair (max ‖Δ‖ r = 0.5266) | Combined §5 | cross-experiment synthesis | derived | rotation-invariant, scale-sensitive | from-source | inherits all upstream limits |
| E-C-02 | ARCore↔ARKit net vertical agreement (DS-EXP-05) does not survive incremental analysis (r_y=0.1445) | Combined §5 | cross-experiment synthesis | derived | n/a | from-source | DS-EXP-05 itself is operational, not a standalone record |
| E-C-03 | Umeyama does not close the gap (mean residual 0.77–1.09 m) | Combined §5 | synthesis | post-alignment | post-alignment | from-source | inherits E-07-10/E-07-11 limits |
| E-C-04 | Divergence is non-monotonic; two regimes | Combined §5 | synthesis | derived | rotation-invariant | from-source | inherits E-08-08 |
| E-C-05 | No ranking of ARCore vs ARKit is supported | Combined §5 | synthesis | n/a | n/a | from-source | — |
| E-C-06 | No cause attribution is supported | Combined §5 | synthesis | n/a | n/a | from-source | — |

---

## 2. Evidence classification

- **E1 — Direct Observations.** Raw data recorded directly in CSV files
  (positions, timestamps, coordinates). Loaded but not analysed at
  this stage. No E1 entries are transcribed in §1 because §1 lists
  derived and post-alignment results; E1 is the input to every
  downstream measurement.
- **E2 — Derived Measurements.** Quantities computed from the raw
  data: increment correlations, 3D gaps, cumulative displacement,
  gap rate. Entries: E-07-01..E-07-09, E-08-01..E-08-08, E-C-01,
  E-C-02, E-C-04.
- **E3 — Alignment-dependent Diagnostics.** Umeyama residuals and
  any statistic whose value depends on the alignment procedure.
  Entries: E-07-10, E-07-11, E-C-03.
- **A — Analytical Evidence.** Analytical and methodological
  records from DS-EXP-01: constraints, level definitions,
  adequacy assessments, scope limitations, preconditions, and
  open preconditions. Entries: E-01-01..E-01-07. These are not
  measurements and are not raw data; they document the analytical
  foundations on which later experimental work rests.
- **O — Operational Context.** DS-EXP-02 through DS-EXP-06.
  Consulted where output is available and relevant (e.g., DS-EXP-05
  net vertical agreement, DS-EXP-06 vertical correlations) but
  **not promoted to independent evidence records**. Referenced in
  E-C-02 as context, not as evidence in its own right.

---

## 3. Evidence boundaries

Recorded explicitly, per v0.4.0 closure:

- **No covariance** available in `arcore.csv`. NEES and consistency
  covariances are **deferred** and cannot be computed from the
  current data.
- **GT is not MoCap.** ADVIO GT is built from fiducial markers plus
  interpolation. It is the best available reference for this
  sequence but is not a motion-capture-quality ground truth.
- **No independent numerical verification** exists between rendered
  figures and CSV values, nor between CSV values and Markdown
  transcriptions. This is a **proof gap**, not evidence of a
  discrepancy (Combined Record §3; CLOSURE_v0.4.0 §3).
- **Frame-dependence** affects per-axis correlation entries
  (E-07-01..E-07-03). Those metrics are valid only if the two
  sources share axes.
- **Scale-dependence** affects ‖Δ‖ correlations and cumulative
  displacement (E-07-04..E-07-09, E-08-01..E-08-07). VIO scale is not
  identical to GT scale.
- **Translation-only anchoring** in DS-EXP-08 does not remove
  rotation. Gap-based entries E-08-01..E-08-07 inherit this.
- **Umeyama R, t matrices** are not preserved in a separate log
  file (Combined §8). Only residual statistics are recorded
  (E-07-10, E-07-11).
- **Runtime-only values** (Top-10 rate events; DS-EXP-08 §4.5
  statistics) are stored in CSV and console output but not
  transcribed into Markdown. CSV is authoritative (E-08-05..E-08-07).

---

## 4. Non-supported claims

The evidence in this register **does not support** any of the
following. Recording these here is part of the register, not an
interpretation:

- **Ranking ARCore vs ARKit by accuracy.** No entry establishes a
  defensible ordering.
- **Attributing the source of divergence.** No entry identifies
  relocalization, drift, axis mismatch, or GT artifact as the cause.
- **Proving tracking failure or causal drift.** DS-EXP-03 already
  rejected the linear-drift model (R² = 0.10); absence of tracking
  loss was noted in operational analysis, not established here.
- **Computing NEES without a reliable covariance source.**
- **Treating convergence of two trajectories as accuracy recovery.**
  A decreasing gap is compatible with coincidental agreement of
  motion, not with improved estimator accuracy (DS-EXP-08 §6).

---

## 5. Register status

- **Register open.** This document is an inventory, not a synthesis.
- **Extended 2026-12-03:** DS-EXP-09 (5 entries) and DS-EXP-10 (5
  entries) added after v0.4.0 final closure. These experiments
  were executed after the initial v0.5.0 suspension; their
  evidence is now part of the register.
- **DS-EXP-01 block** is a placeholder; population requires a fresh
  read of `docs/v0.4.0/DS-EXP-01_Measurement_Adequacy_Analysis.md`.
  No values have been copied into the placeholder.
- **No derived analysis** has been performed in creating this
  register.
- **No claim** has been promoted from observation to finding.

---

## 6. Known gaps

1. DS-EXP-01 is fully inventoried under Category A (§1.1); no
   numeric experimental results exist to transcribe.
2. E-08-05 final gaps transcribed from the last CSV row.
   E-08-06 aggregate gap-rate statistics remain untranscribed.
3. DS-EXP-08 Top-10 rate events exist in console output only;
   timings not transcribed (E-08-07).
4. Umeyama R, t matrices not stored (Combined §8).
5. No independent numerical verification of figures ↔ CSV ↔
   Markdown (CLOSURE_v0.4.0 §3).
