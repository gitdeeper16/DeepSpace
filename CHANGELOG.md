# Changelog

All notable changes to DeepSpace are documented here.
Format based on [Keep a Changelog](https://keepachangelog.com/).
Versioning follows [Semantic Versioning](https://semver.org/).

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
