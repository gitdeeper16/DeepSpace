# DeepSpace v0.4.0 — Coverage Gaps (Roadmap v1.0 §5.2 + §5.3)

**Version:** v0.4.0
**Date:** 2026-12-02
**Reference:** `docs/DeepSpace_Research_Roadmap_v1.0.md`, §5.2, §5.3
**Purpose:** Record, per roadmap requirement, what was experimentally
executed, what remains partially covered, and what was not performed.

---

## 0. Method

### 0.1 Classification

Each requirement row carries one of:

| Class | Meaning |
|-------|---------|
| `COMPLETED` | An experiment or analysis exists and provides evidence that the requirement was addressed. |
| `PARTIAL` | Something was executed, but it does not fully cover the requirement. |
| `NOT PERFORMED` | No experiment or analysis was executed for this requirement. |

### 0.2 Requirement source

Each requirement is quoted **verbatim** from Roadmap v1.0 §5.2. No
paraphrase replaces the roadmap text. Where the roadmap contains a
sub-clause ("Examine...", "Assess..."), each sub-clause is a separate
row.

### 0.3 Evidence source discipline

Each `COMPLETED` or `PARTIAL` row carries:

- **Experiment / analysis**: identifier (e.g., `DS-EXP-07`, `B1`,
  `B1.1`, `B2`, `B3-R`).
- **File:section**: path and section where the evidence is documented.
- **Kind**: `experimental` / `analytical` / `synthetic-validation` /
  `readiness-check`.

`COMPLETED` is only applied when the evidence source actually
demonstrates execution of the requirement. A source that demonstrates
**analysis only** (not execution) is classified separately and does
**not** count as experimental coverage.

### 0.4 Counting discipline

In the cross-axis summary (§6), counts are reported per class and
**not collapsed** into a single "coverage" number. Synthetic-validation
rows are counted separately from experimental rows.

---

## 1. A1 — Visual Observation

**Roadmap §5.2 — verbatim:**
> "Investigate the actual capacity to obtain, extract, and assess visual
> information under experimental conditions."
>
> "Examine the relationship between visual observability, information
> extraction, and the validity of extracted information."

| # | Requirement (verbatim) | Class | Experiment / analysis | File:section | Kind | Notes |
|---|------------------------|-------|-----------------------|--------------|------|-------|
| A1-R1 | Investigate the actual capacity to obtain visual information under experimental conditions | `NOT PERFORMED` | — | — | — | No independent experimental test exists |
| A1-R2 | Investigate the actual capacity to extract visual information under experimental conditions | `NOT PERFORMED` | — | — | — | No independent experimental test exists |
| A1-R3 | Investigate the actual capacity to assess visual information under experimental conditions | `NOT PERFORMED` | — | — | — | No independent experimental test exists |
| A1-R4 | Examine the relationship between visual observability and information extraction | `NOT PERFORMED` | — | — | — | No experimental test exists |
| A1-R5 | Examine the relationship between information extraction and the validity of extracted information | `NOT PERFORMED` | — | — | — | No experimental test exists |
| A1-A1 | (analytical, not required by §5.2) Analytical requirements development for A1 | `COMPLETED` (analytical) | v0.3.0 A1 session; DS-EXP-01 | `docs/v0.4.0/DS-EXP-01_Measurement_Adequacy_Analysis.md` (Category A entries in `EVIDENCE_REGISTER.md` §1.1) | analytical | Analytical only; **not** experimental coverage |
| A1-A2 | (analytical, not required by §5.2) A1-to-A2 interface readiness assessment | `COMPLETED` (analytical) | READY — with PARTIAL (IR-2) | v0.3.0 A1 closure record | analytical | Analytical only; **not** experimental coverage |

> **A1 status:** All experimental requirements (§5.2 clauses) are
> `NOT PERFORMED`. The two analytical entries are recorded for
> completeness but do not count as experimental coverage.

---

## 2. A2 — State Estimation

**Roadmap §5.2 — verbatim:**
> "Investigate the capacity to estimate the relevant system state from
> available observations and compare estimated states against
> independently established reference information."

| # | Requirement (verbatim) | Class | Experiment / analysis | File:section | Kind | Notes |
|---|------------------------|-------|-----------------------|--------------|------|-------|
| A2-R1 | Investigate the capacity to estimate the relevant system state from available observations | `PARTIAL` | B1, B1.1, B2 | `simulation/localization/test_nees_{synthetic,covariance_validity,chi2}.py` + `output/nees_*.csv`; see A2-A1..A2-A3 | synthetic-validation | Synthetic validation only; no real visual estimator was exercised |
| A2-R2 | Compare estimated states against independently established reference information | `NOT PERFORMED` | — | — | — | No DeepSpace estimator was compared against an independent reference. Umeyama in DS-EXP-07 §4.5 is a diagnostic alignment of existing trajectories, **not** an estimator evaluation |
| A2-A1 | (synthetic) NEES 2D/6D framework validation | `COMPLETED` (synthetic) | B1 | `simulation/localization/test_nees_synthetic.py`; `simulation/localization/output/nees_synthetic_{2d,6d}_summary.csv`; status in `docs/v0.4.0/B3R_VO_Data_Lineage_and_Covariance_Readiness.md` §8 | synthetic-validation | Within its scope; validates NEES tooling only |
| A2-A2 | (synthetic) Covariance validity tests | `COMPLETED` (synthetic) | B1.1 | `simulation/localization/test_nees_covariance_validity.py`; `simulation/localization/output/nees_covariance_validity_results.csv`; status in B3-R §8 | synthetic-validation | Within its scope; validates covariance-check tooling only |
| A2-A3 | (synthetic) Chi-square tests | `COMPLETED` (synthetic) | B2 | `simulation/localization/test_nees_chi2.py`; `simulation/localization/output/nees_chi2_results.csv`; status in B3-R §8 | synthetic-validation | Within its scope; validates chi-square tooling only |

> **A2 status:** Synthetic validation of the measurement and analysis
> toolkit is `COMPLETED` within its scope. The experimental
> requirements of §5.2 (real estimator evaluation and comparison
> against an independent reference) are `PARTIAL`/`NOT PERFORMED`.
> Umeyama is recorded as a diagnostic, not as A2 evidence.

---

## 3. A3 — Localization

**Roadmap §5.2 — verbatim:**
> "Investigate localization performance, position estimation,
> positional deviation, and behavior under changing observational and
> environmental conditions."

| # | Requirement (verbatim) | Class | Experiment / analysis | File:section | Kind | Notes |
|---|------------------------|-------|-----------------------|--------------|------|-------|
| A3-R1 | Investigate localization performance | `PARTIAL` | DS-EXP-02..08 | `docs/v0.4.0/` DS-EXP-02..08 records; `docs/v0.4.0/DS-EXP-07_3D_Consistency_Check.md`, `docs/v0.4.0/DS-EXP-08_Temporal_Localization_of_3D_Divergence.md` | experimental | Single sequence (ADVIO-15) |
| A3-R2 | Investigate position estimation | `PARTIAL` | DS-EXP-07 §4.5; DS-EXP-08 §4.1 | DS-EXP-07 §4.5; DS-EXP-08 §4.1 | experimental | Single sequence |
| A3-R3 | Investigate positional deviation | `COMPLETED` | DS-EXP-07 §4.5; DS-EXP-08 §4.1 | DS-EXP-07 §4.5; DS-EXP-08 §4.1 | experimental | ADVIO-15 only, but the deviation was measured and documented |
| A3-R4 | Investigate behavior under changing observational and environmental conditions | `NOT PERFORMED` | — | — | — | No variation in conditions (lighting, motion profile, scene texture, indoor/outdoor) was tested |
| A3-A1 | (diagnostic, not an A3 requirement) Umeyama alignment of existing trajectories against GT | `DIAGNOSTIC` | DS-EXP-07 §4.5 | `docs/v0.4.0/DS-EXP-07_3D_Consistency_Check.md` §4.5 | diagnostic | Auxiliary diagnostic only; **does not** constitute estimator evaluation |

> **A3 status:** Localization was experimentally addressed on
> ADVIO-15 only. The "changing conditions" clause of §5.2 is
> `NOT PERFORMED`.

---

## 4. A4 — Uncertainty

**Roadmap §5.2 — verbatim:**
> "Investigate uncertainty estimation and its relationship to actual
> observed errors."
>
> "Examine whether uncertainty representations adequately reflect the
> reliability and limitations of the system's estimates."

| # | Requirement (verbatim) | Class | Experiment / analysis | File:section | Kind | Notes |
|---|------------------------|-------|-----------------------|--------------|------|-------|
| A4-R1 | Investigate uncertainty estimation and its relationship to actual observed errors | `PARTIAL` | B1, B1.1, B2 | B1/B1.1/B2 records | synthetic-validation | Synthetic only; no real-estimator NEES |
| A4-R2 | Examine whether uncertainty representations adequately reflect the reliability and limitations of the system's estimates | `NOT PERFORMED` | — | — | — | Requires original covariance for a real estimator; `arcore.csv` has no covariance |
| A4-A1 | (synthetic) Covariance validity tests | `COMPLETED` (synthetic) | B1.1 | `simulation/localization/test_nees_covariance_validity.py`; `simulation/localization/output/nees_covariance_validity_results.csv` | synthetic-validation | Within its scope |
| A4-A2 | (readiness) VO covariance readiness assessment | `COMPLETED` (readiness-check) | B3-R | `docs/v0.4.0/B3R_VO_Data_Lineage_and_Covariance_Readiness.md` | readiness-check | Assessment executed; **result** was `NOT READY` |
| A4-A3 | (readiness result) VO covariance availability | `NOT READY` | B3-R result | `docs/v0.4.0/B3R_VO_Data_Lineage_and_Covariance_Readiness.md` | readiness-result | `arcore.csv` contains no covariance columns |

> **A4 status:** Synthetic uncertainty-validation work was completed
> within its defined scope. The overall §5.2 requirement is
> `PARTIAL`: synthetic validation provides limited coverage, while
> validation against a real estimator's original covariance and
> actual observed errors remains `NOT PERFORMED`. The B3-R readiness
> inspection was completed and returned `NOT READY`.

---

## 5. A5 — Navigation Outputs

**Roadmap §5.2 — verbatim:**
> "Investigate the production and functional suitability of navigation
> outputs."
>
> "Examine how the outputs relate to the preceding research axes and
> whether they support the intended navigation functions."

| # | Requirement (verbatim) | Class | Experiment / analysis | File:section | Kind | Notes |
|---|------------------------|-------|-----------------------|--------------|------|-------|
| A5-R1 | Investigate the production of navigation outputs | `NOT PERFORMED` | — | — | — | No navigation-output experiment exists |
| A5-R2 | Investigate the functional suitability of navigation outputs | `NOT PERFORMED` | — | — | — | No intended navigation function was defined and tested |
| A5-R3 | Examine how the outputs relate to the preceding research axes | `NOT PERFORMED` | — | — | — | Not tested |
| A5-R4 | Examine whether the outputs support the intended navigation functions | `NOT PERFORMED` | — | — | — | Not tested |

> **A5 status:** No experimental coverage exists. No experiment in
> v0.4.0 defined or evaluated a navigation function.

---

## 6. Cross-axis summary

Counts are reported **per class** and **not collapsed**. Synthetic,
analytical, and readiness rows are shown separately from experimental
rows.

### 6.1 Experimental rows only (§5.2 clauses)

| Axis | COMPLETED | PARTIAL | NOT PERFORMED | Total |
|------|-----------|---------|---------------|-------|
| A1 | 0 | 0 | 5 | 5 |
| A2 | 0 | 1 | 1 | 2 |
| A3 | 1 | 2 | 1 | 4 |
| A4 | 0 | 1 | 1 | 2 |
| A5 | 0 | 0 | 4 | 4 |
| **Total** | **1** | **4** | **12** | **17** |

### 6.2 Synthetic-validation and analytical rows (not experimental coverage)

| Axis | COMPLETED (synthetic) | COMPLETED (readiness-check) | COMPLETED (analytical) | DIAGNOSTIC |
|------|-----------------------|-----------------------------|------------------------|------------|
| A1 | 0 | 0 | 2 | 0 |
| A2 | 3 | 0 | 0 | 0 |
| A3 | 0 | 0 | 0 | 1 |
| A4 | 1 | 1 | 0 | 0 |
| A5 | 0 | 0 | 0 | 0 |

> **Reading discipline:** §6.1 counts **experimental coverage** of
> §5.2 clauses. §6.2 counts supporting activities. The two are
> **not combined into a single "coverage" figure**. A synthetic
> validation does not constitute experimental coverage.

---

## 7. What this document does not do

- It does **not** propose experiments.
- It does **not** rank axes by importance.
- It does **not** prioritize the order of future work.
- It does **not** declare any axis "ready" or "impossible".
- It does **not** invalidate the results documented in v0.4.0.
- It does **not** reclassify DS-EXP-01, DS-EXP-07, or DS-EXP-08 as
  experimental coverage of requirements they do not address.

---

## 8. Next steps (outside this document)

1. For each `NOT PERFORMED` row, decide (separately) whether the
   requirement will be covered, and if so, with what data and scope.
2. For each `PARTIAL` row, decide whether the current coverage is
   sufficient, or whether additional experiments are needed.
3. Each experiment must be opened individually
   (DS-EXP-09, DS-EXP-10, ...) with its own authorization record
   and roadmap traceability to a specific `A?-R?` row in this
   document.
4. v0.4.0 closes finally only after:
   (a) all rows have a recorded coverage decision,
   (b) authorized experiments are documented,
   (c) PI performs a final coverage review.

---

**Status:** COVERAGE GAPS DOCUMENTED — awaiting per-requirement decisions
**Date:** 2026-12-02
