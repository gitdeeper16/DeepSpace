# DeepSpace v0.4.0 — Coverage Decisions

**Version:** v0.4.0
**Date:** 2026-12-03
**Authority:** Principal Investigator
**Reference:** `docs/v0.4.0/COVERAGE_GAPS.md`

---

## 0. Decision framework

Every experimental requirement row in `COVERAGE_GAPS.md` receives
one of three decisions:

| Decision | Meaning |
|----------|---------|
| `COVER NOW` | An experiment is authorized and will be executed under v0.4.0 before final closure. |
| `DEFER` | Coverage is acknowledged as required but postponed pending additional resources, data, or PI decision. The reason is recorded. |
| `ACCEPT` | The current state is accepted as the final state for v0.4.0. The gap is documented as a limitation. |

Discipline rules:

1. No `COVER NOW` decision is made unless the required data is
   confirmed available.
2. No `COVER NOW` decision is made without a named experiment
   identifier.
3. Every `DEFER` decision states what is missing and what would
   unblock it.
4. Every `ACCEPT` decision states what is being accepted and why
   further coverage is out of scope for v0.4.0.

### Resource state at decision time

- **ADVIO sequences available:** `advio-15` only. Sequences
  `advio-1` through `advio-14` and `advio-16` through `advio-27`
  are not present in the repository.
- **Raw image data:** not present (`B3R_VO_Data_Lineage_and_Covariance_Readiness.md` §3.5).
- **Covariance in `arcore.csv`:** absent (B3-R §3.2).
- **GT dimensionality:** 2D only (B3-R §3.3).
- **DeepSpace native estimator:** not implemented (B3-R §3.1).

These constraints determine which rows can be `COVER NOW`.

---

## 1. A1 — Visual Observation

| Row | Decision | Reason |
|-----|----------|--------|
| A1-R1 | `DEFER` | No raw image data in repository. Requires image dataset acquisition. |
| A1-R2 | `DEFER` | Same as A1-R1. |
| A1-R3 | `DEFER` | Same as A1-R1. |
| A1-R4 | `DEFER` | Same as A1-R1. |
| A1-R5 | `DEFER` | Same as A1-R1. |

**Unblocking condition:** acquisition of a documented image dataset
with per-frame timestamps and camera parameters. Not authorized by
this record.

---

## 2. A2 — State Estimation

| Row | Current | Decision | Reason |
|-----|---------|----------|--------|
| A2-R1 | `PARTIAL` | `ACCEPT` | Synthetic validation (B1, B1.1, B2) is the maximum coverage achievable without a DeepSpace native estimator. No such estimator exists (B3-R §3.1). |
| A2-R2 | `NOT PERFORMED` | `COVER NOW` | See §2.1. |

### 2.1 A2-R2 — COVER NOW via DS-EXP-09

**What will be executed:**

Reclassification of the ARCore and ARKit trajectories as
**external state estimators** and ADVIO GT as an **independent
reference**. The estimation error of each platform against GT
will be characterized through DS-EXP-07/08 data already produced,
presented as a formal estimator comparison.

**Scope limits, stated explicitly:**

- ARCore and ARKit are **external** estimators, not DeepSpace
  native. The experiment tests whether their reported state
  estimates track GT; it does **not** evaluate a DeepSpace-designed
  estimator.
- ADVIO GT is **not MoCap** (recorded as a caveat in
  `EVIDENCE_REGISTER.md` §3 and `COVERAGE_GAPS.md` §3). It is the
  best available reference for ADVIO-15 but not a perfect one.
- No new data is required. The experiment reuses `advio-15`.
- This decision does not reopen DS-EXP-07 or DS-EXP-08. It
  performs a re-presentation of their results under the A2-R2
  framing.

**Experiment ID:** DS-EXP-09
**Coverage target:** A2-R2 only.

---

## 3. A3 — Localization

| Row | Current | Decision | Reason |
|-----|---------|----------|--------|
| A3-R1 | `PARTIAL` | `ACCEPT` | Single-sequence coverage (ADVIO-15) accepted. Multi-sequence extension is `DEFER` under A3-R4. |
| A3-R2 | `PARTIAL` | `ACCEPT` | Same as A3-R1. |
| A3-R3 | `COMPLETED` | (no decision required) | Already complete. |
| A3-R4 | `NOT PERFORMED` | `DEFER` | Requires additional ADVIO sequences (1–14, 16–27), not present in the repository. |

**Unblocking condition (A3-R4):** acquisition of additional ADVIO
sequences. Not authorized by this record.

---

## 4. A4 — Uncertainty

| Row | Current | Decision | Reason |
|-----|---------|----------|--------|
| A4-R1 | `PARTIAL` | `ACCEPT` | Synthetic validation only. No real-estimator NEES is possible without covariance (B3-R §3.2). |
| A4-R2 | `NOT PERFORMED` | `DEFER` | Requires original covariance from a real estimator, and 6-DOF GT. Both are absent. |

**Unblocking condition (A4-R2):** a data source providing
per-estimate covariance **and** 6-DOF ground truth. Not authorized
by this record.

---

## 5. A5 — Navigation Outputs

| Row | Current | Decision | Reason |
|-----|---------|----------|--------|
| A5-R1 | `NOT PERFORMED` | `COVER NOW` | See §5.1. |
| A5-R2 | `NOT PERFORMED` | `COVER NOW` | See §5.1. |
| A5-R3 | `NOT PERFORMED` | `COVER NOW` | See §5.1. |
| A5-R4 | `NOT PERFORMED` | `COVER NOW` | See §5.1. |

### 5.1 A5-R1..R4 — COVER NOW via DS-EXP-10

**What will be executed:**

A **waypoint-following** suitability test on ADVIO-15:

- Extract a sequence of waypoints from GT trajectory at fixed
  intervals.
- For each platform (ARCore, ARKit), check whether its trajectory
  passes within a declared tolerance (default 0.5 m) of each
  waypoint.
- Report per-platform pass rate and spatial distribution of misses.

**Scope limits, stated explicitly:**

- The waypoint-following criterion is **defined here** as the
  operational "navigation function" for A5 purposes. It is a
  minimal, testable definition, not a full navigation-system
  validation.
- ADVIO-15 is an **indoor office trajectory**, not a navigation
  mission. The experiment tests whether the platform outputs
  support waypoint passage; it does **not** test obstacle
  avoidance, dynamic replanning, or any richer navigation function.
- ARCore and ARKit are **external** platforms; the experiment does
  not evaluate a DeepSpace navigation module.
- No new data is required. The experiment reuses `advio-15`.

**Experiment ID:** DS-EXP-10
**Coverage target:** A5-R1, A5-R2, A5-R3, A5-R4.

---

## 6. Summary table

| Axis | COVER NOW | DEFER | ACCEPT | Already complete |
|------|-----------|-------|--------|------------------|
| A1 | 0 | 5 | 0 | 0 |
| A2 | 1 | 0 | 1 | 0 |
| A3 | 0 | 1 | 2 | 1 |
| A4 | 0 | 1 | 1 | 0 |
| A5 | 4 | 0 | 0 | 0 |
| **Total** | **5** | **7** | **4** | **1** |

**Rows subject to COVER NOW:** A2-R2, A5-R1, A5-R2, A5-R3, A5-R4.
**Experiments authorized:** DS-EXP-09 (A2-R2), DS-EXP-10 (A5-R1..R4).

---

## 7. Constraints on execution

- Both experiments reuse `advio-15` only. No new data acquisition.
- No experiment opens DS-EXP-09-adjacent work (e.g., a native
  estimator implementation). A2-R2 is a re-presentation, not a new
  estimator.
- No experiment defines a navigation function beyond waypoint
  following. A5 coverage is limited to that definition.
- Results will be documented under `docs/v0.4.0/` in the standard
  DS-EXP format.
- No Git commit or push without explicit authorization.
- v0.4.0 closes finally only after:
  (a) DS-EXP-09 and DS-EXP-10 are documented,
  (b) PI performs final coverage review,
  (c) `FINAL_CLOSURE_v0.4.0.md` is recorded.

---

**Decision:** APPROVED — PI
**Date:** 2026-12-03
