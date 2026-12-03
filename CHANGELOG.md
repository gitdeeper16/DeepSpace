# Changelog

All notable changes to DeepSpace are documented here.
Format based on [Keep a Changelog](https://keepachangelog.com/).
Versioning follows [Semantic Versioning](https://semver.org/).

---

## [0.5.0] — 2026-12-03

### Added

- `docs/v0.5.0/EVIDENCE_REGISTER.md` — 43 evidence entries across
  DS-EXP-01, DS-EXP-07, DS-EXP-08, DS-EXP-09, DS-EXP-10, and the
  Combined record. Entries classified as E1 (direct), E2 (derived),
  E3 (post-alignment), A (analytical), or O (operational context).
- `docs/v0.5.0/SCIENTIFIC_EXTRACTION.md` — 6 findings, 4
  contributions, 6 open questions, 8 non-supported claims.
- `docs/v0.5.0/CLOSURE_v0.5.0.md` — final closure record.
- `docs/v0.5.0/RESUMPTION_v0.5.0.md` — resumption record.

### Changed

- v0.5.0 opened, suspended (pending v0.4.0 coverage), resumed
  after v0.4.0 closure, and closed.

---

## [0.4.0] — 2026-12-03

### Added

- 10 documented experiments: DS-EXP-01, DS-EXP-07, DS-EXP-08,
  DS-EXP-09, DS-EXP-10, B1, B1.1, B2, B3-R.
- 13 figures in `docs/v0.4.0/figures/`.
- `docs/v0.4.0/COVERAGE_GAPS.md` — per-requirement coverage
  assessment for Roadmap v1.0 §5.2.
- `docs/v0.4.0/COVERAGE_DECISIONS.md` — per-row decisions
  (COVER NOW / DEFER / ACCEPT).
- `docs/v0.4.0/CLOSURE_v0.4.0.md` — interim closure.
- `docs/v0.4.0/INTERIM_CLOSURE_AND_RESUMPTION.md` — resumption
  record.
- `docs/v0.4.0/FINAL_CLOSURE_v0.4.0.md` — final closure.
- `docs/v0.4.0/DS-EXP-09_Estimator_Comparison_Baseline.md` —
  external estimator comparison (A2-R2).
- `docs/v0.4.0/DS-EXP-10_Navigation_Output_Suitability.md` —
  waypoint-following test (A5-R1..R4).

### Changed

- v0.4.0 first batch closed (interim), recharacterized,
  resumed, extended with DS-EXP-09 and DS-EXP-10, and finally
  closed.

### Notes

- Final coverage: 5 COVERED, 7 DEFER, 4 ACCEPT, 1 already complete.
- All COVER NOW rows executed and documented.
- Single sequence (`advio-15`) only.

---

## [0.3.0] — 2026-12-02

### Added

- `docs/v0.3.0/` — Analytical requirements documents.
- A1 (Visual Observation) closed.
- A1-to-A2 interface readiness: READY with PARTIAL (IR-2).
- Decision A2-δ recorded.

### Notes

- A2 (State Estimation) remains LOCKED.
- A3–A5 remain NOT OPENED.
- No experimental activity authorized by this version.

---

## [0.2.0] — 2026-12-01

### Added

- `K3_Experimental_Record.md` — complete inventory and evidence
  classification of the K-3.x experimental series (Exp_001–Exp_043),
  including L1/L2/L3 evidence levels, per-experiment references, and
  the Exp_014 qualification note.

### Changed

- `README.md` — rewritten as the main project description. Preserves
  the original research identity; documents the K-3.x record without
  reducing it to a selected subset; distinguishes the geometric
  experimental record from the integrated navigation and replanning
  model; delegates review-level status to individual review records;
  removes the previous `Status: Research Design` badge; restructures
  the research direction as a conditional procedural sequence.
- `PROJECT_STATUS.md` — revised to v0.2.0. Replaces the three-experiment
  framing with the full K-3.x record (43 experiments); adds evidence
  classification (L1/L2/L3); delegates review-level status to individual
  records; restructures the authorization principle into three distinct
  categories (existing records / review completion / new implementation).
- Review-level status is no longer replicated in `README.md` or
  `PROJECT_STATUS.md`. It is maintained in each review's corresponding
  record.

### Notes

- The 43 K-3.x experiment directories are recorded as an existing
  geometric research record. Their existence does not authorize new
  work.
- The distinction between Static Stability Margin (K-3.x experiments)
  and Torque Margin (Review C, Section C.8) is made explicit in the
  README and in `K3_Experimental_Record.md`.
- K-3.x does not constitute implementation of the C.8 measurement. The
  existence of K-3.3 experiments does not establish satisfaction of
  the C.33 experimental requirements.
- New implementation and new simulation remain unauthorized until
  all six reviews (A–F) reach their defined closure states, Protocol
  v0.2 is published, and explicit project-level authorization is
  issued.

---

## [0.1.2] — 2026-12-01

### Recorded

- Methodological evaluation of commitment structures (B1–B4) and
  protection objectives (H1–H5) documented
  (`docs/decisions/evaluation_of_commitment_structures.md`).
- Adoption of the Conditional Closure Principle for Reviews A–F
  (`docs/decisions/conditional_closure_principle.md`).
- Separation of Research Design Phase from Simulation/Implementation
  Phase (`docs/decisions/separation_of_design_and_simulation.md`).

### Changed

- `INVENTORY.md`: Review D status updated to **CLOSED (Conditional)**.
  Review E status updated to **Open (A3 pending)**.
- `INVENTORY.md`: New decision files added to the directory listing.

### Notes

- Review D is considered closed for structural and methodological
  decisions. D-1.6.7 (Operational Measure for Execution Resource)
  remains deferred until A3 is resolved in Review E.
- Implementation and simulation remain unauthorized until Protocol
  v0.2 is published.

---

## [0.1.1] — 2026-11-30

### Recorded

- Three experiments documented in-repo:
  - Exp_014 (K-3.2 limiting edge) — executed; outputs at
    `experiments/exp_014_k32_limiting_edge/results/`
  - Exp_042 (K-3.3 envelope stability) — executed; outputs at
    `experiments/exp_042_k33_envelope_stability/results/`
  - Exp_043 (K-3.3 magnitude dependence) — executed; outputs at
    `experiments/exp_043_k33_magnitude_dependence/results/`
- Post-run audit of Exp_043 (stages 4.0–4.2) — closed and documented
  (`experiments/exp_043_k33_magnitude_dependence/audit/results/FINAL_audit_summary.txt`)
- Methodological note distinguishing detected local minima (`n_minima`)
  from tracked branches (`branches_tracked`)
  (`docs/decisions/raw_minima_vs_tracked_note.md`)

### Changed

- `PROJECT_STATUS.md`: Phase Tracking updated to reflect documented
  work; "Completed Work" and "Pending Work" sections added.
- `README.md`: references to the three documented experiments and
  audit artifacts added under Repository Layers and a "Completed
  Experiments" section.

### Notes

- **Historical note (added 2026-12-01):** The three experiments
  listed in the 0.1.1 project-level documentation did not constitute
  the complete K-3.x experimental record. The repository inventory
  subsequently documented 43 experiment directories, with the
  complete inventory and evidence classification maintained in
  `K3_Experimental_Record.md` as of v0.2.0.
- The executed experiments were recorded as completed work, not as
  authorization for new experiments.
- New implementation and new simulation remain unauthorized until
  Reviews A–F close and Protocol v0.2 is published.

---

## [0.1.0] — 2026-11-30

### Added

- Research-first repository structure (v0.1)
- Project identity: README, PROJECT_STATUS, CHANGELOG, CITATION.cff
- Research question and scope
- Preliminary research gap matrix
- Protocol working draft v0.1 (`docs/protocol/`)
- Manuscript working draft v0.1-working (`docs/manuscript/`)
- Decision log (Q1–Q5 fixed)
- TBD register
- Figures organization:
  - `figures/conceptual/` (12 planned figures)
  - `figures/generated/` (empty, reserved)
  - `figures/Figure_Captions.md` (master index)
- Archive structure for superseded protocols and designs

### Changed

- Protocol moved from `experiments/` to `docs/protocol/`
- Figures consolidated in `figures/` at root (not duplicated in `docs/`
  or `outputs/`)

### Not Added

- Implementation
- Simulation
- Experimental data
- Results

### Notes

- No experimental results were claimed in this version.
- Implementation and simulation remained unauthorized until Reviews
  A–F closed.
