# K-3.x Experimental Record

**Version:** v0.2.0
**Date:** 2026-12-01
**Status:** Reference document — not a status change
**Scope:** The K-3.x experimental series (Exp_001–Exp_043)

---

## 1. Purpose

This document records the K-3.x experimental series as present in this
repository. It does not change the status of any experiment, does not
reinterpret prior results, and does not authorize new work.

Its aim is to provide a single, auditable reference for the K-3.x
series, replacing the abbreviated and incomplete experiment lists
currently present in `README.md`, `PROJECT_STATUS.md`, and
`INVENTORY.md`. Those documents should point to this record, rather
than repeat partial summaries.

---

## 2. Scope

This record covers:

- The three K-3.x sub-series: K-3.1, K-3.2, K-3.3.
- The 43 experiment directories with code and result files present
  under `experiments/` (Exp_001 through Exp_043).
- The evidence levels (L1/L2/L3) of each experiment, based on
  files actually present in the repository.
- The analytical evolution across the three sub-series.
- The documented relationship between K-3.x and Review C.

This record does not cover:

- Experiments outside the K-3.x series.
- The B0–B3 baselines or their experimental comparison.
- The integrated model (Coupled Visual Navigation + Autonomous
  Replanning).
- Any authorization for new implementation or simulation.

---

## 3. Definitions

The three K-3.x sub-series are defined as in Review C:

| ID    | Definition                                                        |
|-------|-------------------------------------------------------------------|
| K-3.1 | Relative distance change between two reference points             |
| K-3.2 | Relative angle change between two axes                            |
| K-3.3 | Relative configuration change between two components              |

The K-3.x series uses a geometric model of a 3-contact rover
(equilateral support triangle, `base_radius = 0.25 m`). The metric
used across the series is **Static Stability Margin**, defined as
the signed distance from the center-of-mass (COM) projection to the
support-polygon boundary.

---

## 4. Experimental Inventory

Each experiment is assigned to one evidence level:

- **L1:** code + results present.
- **L2:** L1 + a documented summary (`summary.txt` or `summary.json`).
- **L3:** L2 + a documented post-run audit (`audit/` directory).

| Exp ID  | Sub-series | Topic                                        | Level | Evidence Reference                          |
|---------|------------|----------------------------------------------|-------|---------------------------------------------|
| exp_001 | K-3.1      | Relative distance perturbation               | L2    | results/summary.txt                         |
| exp_002 | K-3.1      | Delta sweep                                  | L1    | results/*.csv                               |
| exp_003 | K-3.1      | Direction sweep                              | L1    | results/*.csv                               |
| exp_004 | K-3.1      | Joint sweep                                  | L1    | results/*.csv                               |
| exp_005 | K-3.1      | Boundary localization                        | L1    | results/*.csv                               |
| exp_006 | K-3.1      | Angular structure                            | L1    | results/*.csv                               |
| exp_007 | K-3.1      | Extended boundary                            | L1    | results/*.csv                               |
| exp_008 | K-3.1      | Geometric validity                           | L1    | results/*.csv                               |
| exp_009 | K-3.2      | Relative angle perturbation                  | L2    | results/summary.txt                         |
| exp_010 | K-3.2      | Geometric analysis                           | L1    | results/*.csv                               |
| exp_011 | K-3.2      | Angular sweep                                | L1    | results/*.csv                               |
| exp_012 | K-3.2      | Boundary localization                        | L1    | results/*.csv                               |
| exp_013 | K-3.2      | Response curve                               | L1    | results/*.csv                               |
| exp_014 | K-3.2      | Limiting edge                                | L1    | results/*.csv                               |
| exp_015 | K-3.2      | Geometric verification                       | L1    | results/*.csv                               |
| exp_016 | K-3.2      | Full path reconstruction                     | L1    | results/*.csv                               |
| exp_017 | K-3.2      | Edge distribution                            | L1    | results/*.csv                               |
| exp_018 | K-3.2      | Transition geometry                          | L1    | results/*.csv                               |
| exp_019 | K-3.2      | Resolution convergence                       | L1    | results/*.csv                               |
| exp_020 | K-3.2      | Continuous localization                      | L1    | results/*.csv                               |
| exp_021 | K-3.3      | Radial position                              | L2    | results/summary.txt                         |
| exp_022 | K-3.3      | Limiting edge attribution                    | L1    | results/*.csv                               |
| exp_023 | K-3.3      | Edge transition                              | L2    | results/summary.txt                         |
| exp_024 | K-3.3      | Validity boundary                            | L2    | results/summary.txt                         |
| exp_025 | K-3.3      | Response characterization                    | L2    | results/summary.txt                         |
| exp_026 | K-3.3      | Mean growth                                  | L2    | results/summary.txt                         |
| exp_027 | K-3.3      | Mechanism decomposition                      | L2    | results/summary.txt                         |
| exp_028 | K-3.3      | Pointwise contribution                       | L2    | results/summary.json                        |
| exp_029 | K-3.3      | Switching structure                          | L2    | results/summary.json                        |
| exp_030 | K-3.3      | Continuous boundaries                        | L2    | results/summary.json                        |
| exp_031 | K-3.3      | Symmetry verification                        | L2    | results/summary.json                        |
| exp_032 | K-3.3      | Symmetry breaking                            | L2    | results/summary.json                        |
| exp_033 | K-3.3      | Signed response                              | L2    | results/summary.json                        |
| exp_034 | K-3.3      | Min margin transition                        | L2    | results/summary.json                        |
| exp_035 | K-3.3      | Edge transition localization                 | L2    | results/summary.json                        |
| exp_036 | K-3.3      | Global min attribution                       | L2    | results/summary.json                        |
| exp_037 | K-3.3      | Critical location                            | L2    | results/summary.json                        |
| exp_038 | K-3.3      | Competing minima                             | L2    | results/summary.json                        |
| exp_039 | K-3.3      | Crossover verification                       | L2    | results/summary.json                        |
| exp_040 | K-3.3      | Direction dependence                         | L2    | results/summary.json                        |
| exp_041 | K-3.3      | Lower envelope                               | L2    | results/summary.json                        |
| exp_042 | K-3.3      | Envelope stability                           | L2    | results/summary.json                        |
| exp_043 | K-3.3      | Magnitude dependence                         | L3    | results/summary.json + audit/results/       |

**Summary of evidence levels (exclusive classification):**

| Sub-series | L1 only | L2 only | L3  | Total |
|------------|---------|---------|-----|-------|
| K-3.1      | 7       | 1       | 0   | 8     |
| K-3.2      | 11      | 1       | 0   | 12    |
| K-3.3      | 1       | 21      | 1   | 23    |
| **Total**  | 19      | 23      | 1   | 43    |

**Cumulative coverage (levels are cumulative):**

- L1 coverage: 43 experiments
- L2 coverage: 24 experiments
- L3 coverage: 1 experiment

The evidence levels describe the documentation present. They are not
judgments of scientific quality, nor of experimental adequacy.

**Note on Exp_014:** Exp_014 contains `analysis_summary.txt` and
`limiting_edge_summary.csv`, but does not meet the specific L2
summary-file criterion defined in this record. Its classification as
L1 reflects this record's criterion, not an absence of any summary
material.

---

## 5. Evidence Levels

The three levels are descriptive, not evaluative:

- **L1** records that code and results are present. It does not
  establish that the results were analyzed, interpreted, or accepted.
- **L2** records that a summary is present in addition. It does not
  establish that the summary was reviewed or approved.
- **L3** records that a documented post-run audit is present. It does
  not establish that the audit's findings were endorsed.

The distribution across levels is a statement about documentation,
not about experimental maturity.

---

## 6. Experimental Evolution

The K-3.x series evolved across three sub-series. This section records
the observed evolution; it does not assert why the number of
experiments increased.

### 6.1 K-3.1 — Relative Distance

Eight experiments (Exp_001–Exp_008) examine the effect of changing
the distance between two reference points. The analysis covers
sweeps (delta, direction, joint), boundary localization, and
geometric validity.

### 6.2 K-3.2 — Relative Angle

Twelve experiments (Exp_009–Exp_020) extend the analysis to relative
angle changes between two axes. The topics include angular sweeps,
response curves, edge distribution, and resolution convergence.

### 6.3 K-3.3 — Relative Configuration

Twenty-three experiments (Exp_021–Exp_043) extend the analysis to
relative configuration changes between two components. The series
covers radial position, symmetry, crossovers, envelope stability,
and magnitude dependence.

The increase in the number of experiments from K-3.1 (8) to K-3.3
(23) is documented here as an observation. The reason for this
increase — whether it reflects a broader analytical scope, a
deeper investigation, or another factor — is not established by the
available documentation and remains an open question.

---

## 7. Relationship to Review C

### 7.1 K-3.x in Review C

Review C discusses K-3.1, K-3.2, and K-3.3 under its Stability
Margin track. Section C.33 opens the experimental operationalization
gate for K-3.3.

### 7.2 Measurement divergence

The metric used across the K-3.x experiments is **Static Stability
Margin** — the signed distance from the COM projection to the
support-polygon boundary.

The metric adopted (provisionally) in Section C.8 of Review C is
**Torque Margin** — the difference between the restoring torque and
the overturning torque.

These are different physical quantities. They are not two names for
the same thing, and the K-3.x experiments are not an implementation
of the C.8 measurement.

### 7.3 K-3.x experiments and C.33

The existence of K-3.3 experiments in the repository does not
establish that the requirements of C.33 are satisfied. C.33 requires
an adopted experimental protocol; the repository contains executed
experiments but no protocol adopted under C.33.

The timing of the K-3.3 experiments relative to C.33 is not
established by the available documentation. This record neither
asserts that the experiments predate C.33, nor that they follow it.

---

## 8. Open Questions

The following questions are not resolved by this record:

1. What criterion — if any — led to the highlighting of certain
   experiments in the project's top-level documentation?
2. Are the 19 experiments without a summary complete, or do they
   represent work in progress?
3. What is the relationship between the K-3.x series and the B0–B3
   baselines defined in Review A?
4. Does C.33 require re-evaluation of K-3.3 experiments already
   executed?
5. What is the timing of K-3.3 experiments relative to C.33?

---

## 9. Change Log

| Version | Date       | Change                              |
|---------|------------|-------------------------------------|
| v0.1    | 2026-12-01 | Initial version                     |
