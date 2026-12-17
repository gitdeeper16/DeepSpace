# DS-EXP-10 — Navigation Output Suitability (A5-R1..R4)

**Version:** v0.4.0
**Date:** 2026-12-03
**Coverage target:** A5-R1, A5-R2, A5-R3, A5-R4 (from `COVERAGE_GAPS.md`)
**Authorization:** `COVERAGE_DECISIONS.md` §5.1
**Status:** COMPLETED — 2026-12-03

---

## 1. Objective

Test whether the ARCore and ARKit trajectory outputs support a
minimal, defined navigation function: **waypoint following**.

This addresses A5-R1..R4:

- **A5-R1:** Investigate the production of navigation outputs.
- **A5-R2:** Investigate the functional suitability of navigation outputs.
- **A5-R3:** Examine how the outputs relate to the preceding research axes.
- **A5-R4:** Examine whether the outputs support the intended navigation functions.

The "intended navigation function" is defined here as:
> **A trajectory output supports waypoint following if, for every
> waypoint sampled from the reference trajectory at fixed intervals,
> the estimated trajectory passes within a declared tolerance of
> that waypoint.**

---

## 2. Data and temporal scope

- **Sequence:** `advio-15` (Office 03). Only this sequence is
  available in the repository.
- **ARCore trajectory:** `data/advio/advio-15/pixel/arcore.csv`.
- **ARKit trajectory:** `data/advio/advio-15/iphone/arkit.csv`.
- **GT trajectory:** `data/advio/advio-15/ground-truth/pose.csv`.
- **Common window:** 0.876–51.800 s, interpolated to ARKit
  timeline (60 Hz).

No new data acquisition.

---

## 3. Method

### 3.1 Waypoint extraction

Waypoints are sampled from the **GT trajectory** at **0.5 m
arc-length intervals**. Each waypoint is a point in GT 3D space.

### 3.2 Tolerance

A waypoint is considered **reached** by an estimated trajectory if
the estimated trajectory passes within **0.5 m** of it at any
timestamp in the common window.

### 3.3 Comparison

Both ARCore and ARKit are compared **against the same GT-derived
waypoints**, after optimal Umeyama rigid alignment of each platform
to GT (the same alignment procedure used in DS-EXP-09).

### 3.4 Metrics

For each platform:

1. **Pass rate** — fraction of GT waypoints reached within 0.5 m.
2. **Per-waypoint minimum distance** — smallest distance from the
   platform trajectory to each GT waypoint.
3. **Worst-waypoint distance** — maximum of the minimum distances.
4. **Distribution of minimum distances** across waypoints.

### 3.5 What is **not** tested

- No obstacle avoidance, dynamic replanning, or richer navigation.
- No DeepSpace navigation module is implemented or evaluated.
- ADVIO-15 is not a navigation mission; it is a fixed recorded path.
- The definition of "waypoint following" is a minimal criterion,
  not a full navigation-system validation.

---

## 4. Expected outputs

- This file, populated with results.
- Figure: `docs/v0.4.0/figures/DS10_fig01_waypoint_distances.png`
  (per-waypoint minimum distance for each platform).
- Figure: `docs/v0.4.0/figures/DS10_fig02_waypoint_map.png`
  (top-down view: GT, waypoints, ARCore, ARKit).
- `docs/v0.4.0/DS-EXP-10_summary.csv` (per-platform metrics +
  per-waypoint minimum distances).

---

## 5. Limitations (declared before execution)

- **Single sequence:** only `advio-15`.
- **External platforms:** ARCore and ARKit are not DeepSpace
  navigation modules.
- **Waypoint criterion is minimal:** no dynamic replanning, no
  obstacle avoidance, no goal-directed behavior.
- **GT-based waypoints:** waypoints are derived from GT, so
  GT quality directly affects the metric. This does not introduce
  a bias in favor of either platform (both are compared against
  the same waypoints), but it does mean the metric measures
  "GT-following" as much as "waypoint-following."
- **Umeyama alignment** removes scale; if a platform has a
  different scale, this is not corrected and would appear as
  waypoint misses.

---

## 6. Results

### 6.1 Setup

- GT arc length: **21.176 m** (full 3D path, including turns).
- Waypoints: **42** (spacing 0.5 m).
- Tolerance: **0.5 m**.
- Common window: 0.876–51.800 s (3056 samples).

### 6.2 Summary table

| Metric | ARCore | ARKit |
|--------|--------|-------|
| pass rate | 71.43 % (30/42) | 71.43 % (30/42) |
| mean min distance | 0.4052 m | 0.3992 m |
| median min distance | 0.3695 m | 0.3188 m |
| worst min distance | 1.6846 m | 1.4864 m |

Saved: `docs/v0.4.0/DS-EXP-10_summary.csv`,
`docs/v0.4.0/DS-EXP-10_perwaypoint.csv`.

### 6.3 Figures

![Fig 01](figures/DS10_fig01_waypoint_distances.png)

*Fig 01 — Per-waypoint minimum distance. x: waypoint index, y: minimum distance [m]. Red dashed: tolerance (0.5 m).*

![Fig 02](figures/DS10_fig02_waypoint_map.png)

*Fig 02 — Top-down map (x–y). GT trajectory (black), ARCore aligned (blue), ARKit aligned (orange), GT waypoints (red ×).*

### 6.4 Observations

- **Identical pass rate (71.43 %) for both platforms.** 30 of 42
  waypoints are reached within 0.5 m by both ARCore and ARKit.
- **12 of 42 waypoints (28.57 %) are missed by both platforms** —
  the same threshold produces the same count, but the missed
  sets are not necessarily identical (see
  `DS-EXP-10_perwaypoint.csv` for per-waypoint pass flags).
- **ARKit has slightly smaller distances across all three
  aggregated metrics** (mean, median, worst), but the differences
  are small (≤ 0.20 m in the worst case).
- **Worst-case distances exceed 1.4 m** for both platforms. This
  indicates that some sections of the ADVIO-15 trajectory are not
  followed accurately by either platform.
- **Path length is 21.176 m** (not the 3.065 m net displacement).
  The trajectory includes turns; VIO platforms typically degrade
  in turns, which is consistent with the observed misses.

### 6.5 What this experiment establishes

- A5-R1 (production of navigation outputs) — **addressed**: both
  platforms produce trajectory outputs that function as
  navigation outputs.
- A5-R2 (functional suitability) — **addressed within the minimal
  waypoint-following definition**: ~71 % of GT-derived waypoints
  are reached within 0.5 m.
- A5-R3 (relation to preceding axes) — **addressed**: the
  waypoint-following performance is consistent with the
  localization error already characterized in DS-EXP-07/08/09.
  Platforms that deviate from GT (DS-EXP-09) will miss
  GT-derived waypoints.
- A5-R4 (support for intended navigation function) — **addressed
  within the waypoint-following definition**: the outputs support
  partial waypoint following (~71 %) but not full coverage.

### 6.6 What this experiment does **not** establish

- **No ranking of ARCore vs ARKit** on navigation suitability.
  Pass rates are identical; distance differences are small on a
  single sequence.
- **No claim about obstacle avoidance, dynamic replanning, or
  richer navigation functions.** The experiment tests only
  waypoint following.
- **No DeepSpace navigation module was evaluated.** Both platforms
  are external.
- **No attribution of the 28.57 % failures** to a specific cause
  (turns, drift, scale, GT quality).

---

## 7. Experimental conclusion

DS-EXP-10 addresses A5-R1 through A5-R4 by defining a minimal,
testable navigation function — waypoint following with 0.5 m
spacing and 0.5 m tolerance — and measuring how well ARCore and
ARKit trajectory outputs support it on ADVIO-15.

Both platforms reach 30 of 42 GT-derived waypoints (71.43 %).
Distance-based metrics favor ARKit slightly (lower mean, median,
and worst-case minimum distances), but the difference is small
and pass rates are identical. The result does **not** rank the
platforms and does **not** attribute the 12 misses to a specific
mechanism.

**Coverage status for A5-R1..A5-R4:** `COVERED` — with the scope
limits declared in §3.5 and §5 of this report and in
`COVERAGE_DECISIONS.md` §5.1.

---

**Authorization:** `COVERAGE_DECISIONS.md` §5.1 — APPROVED
**Status:** COMPLETED — 2026-12-03
