# DeepSpace — Project Status

**Version:** v0.5.0
**Date:** 2026-12-03
**Status:** Experimental Investigation and Scientific Extraction Complete — Integrated Model Not Authorized

---

## 1. Project State

The project combines two states that should not be conflated:

1. A **geometric experimental record** (K-3.x): 43 experiment
   directories with code and result files, inventoried in
   `K3_Experimental_Record.md`.

2. An **integrated navigation and replanning model** that remains in
   the design and review phase.

The presence of the K-3.x record does not establish completion of the
integrated model. The absence of integrated-model outputs does not
invalidate the K-3.x record.

---

## 1.1 v0.4.0 Experimental Investigation (CLOSED 2026-12-03)

10 documented experiments covering the five research axes
(A1–A5) at coverage levels determined by available resources:

| Experiment | Coverage target | Status |
|---|---|---|
| DS-EXP-01 | A1 (analytical) | COMPLETED |
| DS-EXP-07 | A3-R3 | COMPLETED |
| DS-EXP-08 | A3-R1, A3-R2 | COMPLETED |
| DS-EXP-09 | A2-R2 | COMPLETED |
| DS-EXP-10 | A5-R1..R4 | COMPLETED |
| B1, B1.1, B2 | A2-R1, A4-R1 (synthetic) | COMPLETED |
| B3-R | A4-A2, A4-A3 (readiness) | COMPLETED |

Final coverage: 5 COVERED, 7 DEFER, 4 ACCEPT, 1 already complete.

See `docs/v0.4.0/COVERAGE_GAPS.md`,
`docs/v0.4.0/COVERAGE_DECISIONS.md`, and
`docs/v0.4.0/FINAL_CLOSURE_v0.4.0.md`.

---

## 1.2 v0.5.0 Scientific Extraction (CLOSED 2026-12-03)

43 evidence entries extracted from v0.4.0 results, yielding:

- 6 findings (F1–F6).
- 4 contributions (C1–C4).
- 6 open questions (OQ1–OQ6).
- 8 non-supported claims.

See `docs/v0.5.0/SCIENTIFIC_EXTRACTION.md` and
`docs/v0.5.0/CLOSURE_v0.5.0.md`.

---

## 2. K-3.x Experimental Record

The repository contains 43 experiment directories, organized into
three geometric sub-series:

| Sub-series | Experimental range | Number of experiments |
|---|---|---:|
| K-3.1 | Exp_001–Exp_008 | 8 |
| K-3.2 | Exp_009–Exp_020 | 12 |
| K-3.3 | Exp_021–Exp_043 | 23 |
| **Total** | **Exp_001–Exp_043** | **43** |

### 2.1 Evidence classification (exclusive)

| Level | Evidence criterion | Count |
|---|---|---:|
| L1 only | Code and results present | 19 |
| L2 only | L1 + designated summary | 23 |
| L3 | L2 + documented post-run audit | 1 |
| **Total** | | **43** |

Cumulative coverage:

| Level | Coverage |
|---|---:|
| L1 | 43 |
| L2 | 24 |
| L3 | 1 |

These levels are descriptive. They do not establish scientific
quality, adequacy, or formal acceptance.

The complete inventory, per-experiment evidence references, and
classification rules are maintained in:

`K3_Experimental_Record.md`

### 2.2 Note on Exp_014

Exp_014 contains `analysis_summary.txt` and `limiting_edge_summary.csv`,
but does not meet the specific L2 summary-file criterion adopted in
`K3_Experimental_Record.md`. Its classification as L1 reflects this
criterion, not an absence of any summary material.

---

## 3. Review Architecture

The development sequence is:

**Review A → Review B → Review C → Review D → Review E → Review F
→ Protocol v0.2 → Experimental Phase**

Review-level status is maintained in each review's corresponding
record. This document does not replicate or override those records.

### 3.1 Protocol status

- Protocol v0.1 is present as a specification template. It is not an
  adopted experimental protocol.
- Protocol v0.2 has not yet been published.

---

## 4. Authorization State

The project follows a staged authorization principle.

**New implementation and simulation of the integrated framework
remain unauthorized until all six reviews (A–F) are closed and
Protocol v0.2 has been published.**

This restriction distinguishes three separate matters:

1. **Existing records.** The K-3.x geometric experiments and their
   outputs constitute an existing research record. Their existence
   does not authorize new work.

2. **Review completion.** The closure of each review is documented
   in its corresponding record. Closure of an individual review
   does not, by itself, authorize new implementation or integrated
   experimental work.

3. **New implementation.** Authorization to begin new
   implementation, simulation, or integrated experimental work
   requires all six reviews (A–F) to reach their defined closure
   states, Protocol v0.2 to be published, and explicit
   project-level authorization to be issued.

The existence or completion of research records does not substitute
for any of these authorization conditions.

Progress in any one category does not automatically establish
completion or authorization in another.

---

## 5. Fixed Decisions

| ID | Decision |
|---|---|
| Q1 | B4 not added; keep B0–B3 |
| Q2 | H2 reframed as trade-off |
| Q3 | B1 defined as blind to Sigma_hat_loc |
| Q4 | All unresolved items marked [TBD] |
| Q5 | L1–L5 and four-state framework integrated |

---

## 6. Identifiers

- **Project DOI:** [10.5281/zenodo.24656840](https://doi.org/10.5281/zenodo.24656840)
- **ORCID (PI):** [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029)
- **License:** CC-BY-4.0

---

## 7. Methodological Principle

Creating directories, experiment scripts, or documentation artifacts
does not constitute authorization for new work.

The K-3.x experimental record and its outputs are documented above as
existing work. New implementation and new simulation remain
unauthorized until Reviews A–F reach their defined closure states and
Protocol v0.2 is published.

The documentation of completed work is not an authorization for new
work. It is a record of what has been done, so that the project's
actual state is not misrepresented by its governance documents.

---

## 8. Change Log

| Version | Date | Change |
|---|---|---|
| 0.1.1 | 2026-11-30 | Earlier experimental documentation and audit record |
| 0.2.0 | 2026-12-01 | Aligned with K3_Experimental_Record.md; Review-level status delegated to individual records; Authorization principle restructured into three distinct categories; Reduced duplication of review statuses |
| 0.3.0 | 2026-12-02 | Analytical requirements: A1 closed; A2-δ decision; A1-to-A2 interface readiness |
| 0.4.0 | 2026-12-03 | Experimental investigation: DS-EXP-01..10; coverage tracking; final closure |
| 0.5.0 | 2026-12-03 | Scientific extraction: 43 evidence entries; 6 findings; 4 contributions; final closure |
