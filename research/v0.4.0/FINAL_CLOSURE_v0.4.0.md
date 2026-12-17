# DeepSpace v0.4.0 — Final Closure

**Version:** v0.4.0
**Date:** 2026-12-03
**Authority:** Principal Investigator
**Status after this record:** CLOSED

---

## 1. Executive summary

v0.4.0 (Experimental Investigation and Documentation) is **closed**
after completion of all authorized experiments and documentation
of coverage decisions.

During v0.4.0, the following experiments were executed and
documented:

- DS-EXP-01 — Measurement Adequacy Analysis (analytical)
- DS-EXP-07 — 3D Consistency Check
- DS-EXP-08 — Temporal Localization of 3D Divergence
- DS-EXP-09 — Estimator Comparison Baseline (A2-R2)
- DS-EXP-10 — Navigation Output Suitability (A5-R1..R4)

B1, B1.1, B2 (synthetic NEES validation) were executed and
documented under `simulation/localization/`.

The coverage of Roadmap v1.0 §5.2 was assessed per requirement
in `COVERAGE_GAPS.md`, decided per row in `COVERAGE_DECISIONS.md`,
and executed for all `COVER NOW` rows.

---

## 2. Final coverage status

| Axis | COVERED | DEFER | ACCEPT | Already complete |
|------|---------|-------|--------|------------------|
| A1 — Visual Observation | 0 | 5 | 0 | 0 |
| A2 — State Estimation | 1 | 0 | 1 | 0 |
| A3 — Localization | 0 | 1 | 2 | 1 |
| A4 — Uncertainty | 0 | 1 | 1 | 0 |
| A5 — Navigation Outputs | 4 | 0 | 0 | 0 |
| **Total** | **5** | **7** | **4** | **1** |

**Rows subject to COVER NOW:** A2-R2, A5-R1, A5-R2, A5-R3, A5-R4.
**All COVER NOW rows completed.**

---

## 3. Experiment register

| ID | Title | Coverage target | Status |
|----|-------|-----------------|--------|
| DS-EXP-01 | Measurement Adequacy Analysis | A1 (analytical) | COMPLETED |
| B1, B1.1, B2 | Synthetic NEES validation | A2-R1, A4-R1 (synthetic) | COMPLETED (synthetic) |
| B3-R | VO covariance readiness | A4-A2, A4-A3 | COMPLETED (readiness-check) |
| DS-EXP-07 | 3D Consistency Check | A3-R3 | COMPLETED |
| DS-EXP-08 | Temporal Localization of 3D Divergence | A3-R1, A3-R2 (partial) | COMPLETED |
| DS-EXP-09 | Estimator Comparison Baseline | A2-R2 | COMPLETED |
| DS-EXP-10 | Navigation Output Suitability | A5-R1..R4 | COMPLETED |

---

## 4. Produced artifacts

### v0.4.0 documentation

- `CLOSURE_v0.4.0.md` — interim closure of first batch
- `INTERIM_CLOSURE_AND_RESUMPTION.md` — resumption record
- `COVERAGE_GAPS.md` — per-requirement coverage assessment
- `COVERAGE_DECISIONS.md` — per-row coverage decisions
- `DS-EXP-01_Measurement_Adequacy_Analysis.md`
- `DS-EXP-07_3D_Consistency_Check.md`
- `DS-EXP-08_Temporal_Localization_of_3D_Divergence.md`
- `DS-EXP-07_08_Combined_Experimental_Record.md`
- `DS-EXP-09_Estimator_Comparison_Baseline.md`
- `DS-EXP-10_Navigation_Output_Suitability.md`
- `B3R_VO_Data_Lineage_and_Covariance_Readiness.md`
- `FINAL_CLOSURE_v0.4.0.md` (this file)

### Figures

- `figures/DS07_fig01..05_*.png` (5 figures)
- `figures/DS08_fig06..09_*.png` (4 figures)
- `figures/DS09_fig01..02_*.png` (2 figures)
- `figures/DS10_fig01..02_*.png` (2 figures)

### Data

- `DS-EXP-09_summary.csv`
- `DS-EXP-10_summary.csv`
- `DS-EXP-10_perwaypoint.csv`

### Scripts

- `generate_figures.py` (DS-EXP-07/08 figures)
- `run_ds_exp_09.py`
- `run_ds_exp_10.py`

---

## 5. Inherited limitations

The following limitations apply to **all** v0.4.0 results:

- **Single sequence:** all experimental work uses `advio-15` only.
  Results do not generalize.
- **GT is not MoCap:** ADVIO GT is fiducial-marker-derived, not
  motion-capture. All residuals inherit this limitation.
- **No covariance:** `arcore.csv` provides no covariance. NEES
  and consistency metrics cannot be computed.
- **GT is 2D-only:** 6-DOF NEES is not computable.
- **External platforms only:** ARCore and ARKit are not DeepSpace
  native estimators. No DeepSpace estimator was implemented or
  evaluated.
- **No scale correction:** Umeyama alignment is rigid. Scale
  mismatch appears as residual error.
- **No inter-platform synchronization:** ARCore and ARKit are
  independently timestamped. Only common window is used.
- **DEFER reasons:** A1-R1..R5 require image data not present in
  the repository; A3-R4 requires additional ADVIO sequences;
  A4-R2 requires covariance and 6-DOF GT. None of these were
  authorized by this closure.

---

## 6. What this closure does not do

- It does **not** claim completeness of A1–A5 coverage. Coverage
  was partial, and the partial state is documented.
- It does **not** rank the platforms.
- It does **not** attribute residual errors to specific causes.
- It does **not** implement or evaluate any DeepSpace estimator or
  navigation module.
- It does **not** authorize acquisition of new data.
- It does **not** reopen DS-EXP-07, DS-EXP-08, DS-EXP-09, or
  DS-EXP-10.
- It does **not** modify any previously recorded result.

---

## 7. Closure decision

**v0.4.0 is hereby CLOSED.**

- The first batch (DS-EXP-01, 07, 08) and the resumed batch
  (DS-EXP-09, 10) are both complete.
- All `COVER NOW` decisions from `COVERAGE_DECISIONS.md` were
  executed and documented.
- All `DEFER` decisions are documented with unblocking conditions.
- All `ACCEPT` decisions are documented as final state for v0.4.0.
- PI coverage review: **performed and approved**.

No further experimental work is authorized under v0.4.0.

---

## 8. Effect on v0.5.0

The suspension of v0.5.0 (`docs/v0.5.0/SUSPENSION_v0.5.0.md`) can
now be lifted. The resumption of v0.5.0 requires:

1. A resumption record `docs/v0.5.0/RESUMPTION_v0.5.0.md`.
2. An updated `OPENING_v0.5.0.md` status if needed.
3. Extension (not replacement) of `EVIDENCE_REGISTER.md` with
   new v0.4.0 evidence (DS-EXP-09, DS-EXP-10).

These are separate decisions and are not authorized by this
closure alone. They are the natural next step.

---

## 9. Change history

- 2026-12-02: v0.4.0 first batch closed (interim closure).
- 2026-12-03: interim closure recharacterized; v0.4.0 resumed.
- 2026-12-03: `COVERAGE_GAPS.md` and `COVERAGE_DECISIONS.md`
  recorded.
- 2026-12-03: DS-EXP-09 and DS-EXP-10 executed and documented.
- 2026-12-03: v0.4.0 final closure recorded (this file).

---

**Decision:** APPROVED — PI
**Date:** 2026-12-03
**Status:** CLOSED
