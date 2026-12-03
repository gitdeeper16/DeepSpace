# Project Inventory — DeepSpace v0.5.0

**Project:** DeepSpace — A Resource-Aware Framework for Coupled Visual
Navigation and Autonomous Replanning in GPS-Denied Environments
**Version:** v0.5.0
**Date:** 2026-12-03
**Author:** Samir Baladi
**License:** CC-BY-4.0

---

## Identifiers

| Resource | Identifier |
|---|---|
| Zenodo DOI | `10.5281/zenodo.24656840` |
| OSF DOI | `10.17605/OSF.IO/6WAQK` |
| Figshare DOI | `10.6084/m9.figshare.35173654` |
| GitHub | https://github.com/gitdeeper16/DeepSpace |
| GitLab | https://gitlab.com/gitdeeper16/DeepSpace |
| Gitea | https://gitea.com/gitdeeper16/DeepSpace |
| Codeberg | https://codeberg.org/gitdeeper16/DeepSpace |
| Bitbucket | https://bitbucket.org/gitdeeper16/deepspace |
| Website | https://deepspace-v2.netlify.app |
| ORCID | 0009-0003-8903-0029 |

---

## Root files

| # | File | Purpose |
|---|------|---------|
| 1 | `README.md` | Main project description, research scope, development sequence, and current status (v0.2.0) |
| 2 | `PROJECT_STATUS.md` | Detailed project-state and authorization record (v0.2.0) |
| 3 | `CHANGELOG.md` | Version history (v0.2.0) |
| 4 | `CITATION.cff` | Machine-readable citation |
| 5 | `LICENSE` | CC-BY-4.0 |
| 6 | `AUTHORS.md` | Author information |
| 7 | `INVENTORY.md` | This file (v0.2.0) |
| 8 | `K3_Experimental_Record.md` | Complete inventory and evidence classification of the K-3.x experimental series (v0.2.0) |
| 9 | `OSF_REGISTRATION.md` | OSF Preregistration record (v0.2.0) |

---

## Directories

| Directory | Contents |
|---|---|
| `docs/` | Protocol, reviews, decision log, methodological notes |
| `docs/decisions/` | Decision log, methodological freezes, `raw_minima_vs_tracked_note.md`, `evaluation_of_commitment_structures.md`, `conditional_closure_principle.md`, `separation_of_design_and_simulation.md` |
| `docs/protocol/` | Working protocol v0.1, reviews A–F |
| `docs/manuscript/` | Working manuscript draft |
| `design/` | Architecture, models, scenarios, ablations |
| `figures/` | Conceptual figures, generated figures, master captions |
| `experiments/` | Experimental execution (Exp_001 through Exp_043) |
| `netlify/` | Netlify site (public/ with index.html, dashboard.html, reports.html, documentation.html, assets/) |
| `simulation/` | Reserved simulation directory; implementation not authorized |
| `src/` | Reserved source-code directory; integrated implementation not authorized |
| `configs/` | Reserved configuration directory |
| `tests/` | Reserved testing directory |
| `data/` | Data directory; contents governed by the project records |
| `results/` | Results directory; contents governed by the project records |
| `analysis/` | Analysis directory; contents governed by the project records |
| `outputs/` | Outputs directory; contents governed by the project records |
| `logs/` | Execution traces directory; contents governed by the project records |
| `archive/` | Superseded protocols and designs |

---

## K-3.x experimental record

The repository contains 43 experiment directories (Exp_001–Exp_043),
organized into three geometric sub-series:

| Sub-series | Experimental range | Number of experiments |
|---|---|---:|
| K-3.1 | Exp_001–Exp_008 | 8 |
| K-3.2 | Exp_009–Exp_020 | 12 |
| K-3.3 | Exp_021–Exp_043 | 23 |
| **Total** | **Exp_001–Exp_043** | **43** |

Evidence classification (exclusive):

| Level | Count |
|---|---:|
| L1 only | 19 |
| L2 only | 23 |
| L3 | 1 |
| **Total** | **43** |

The complete experiment-by-experiment inventory, per-experiment
evidence references, and classification rules are maintained in:

`K3_Experimental_Record.md`

---

## v0.4.0 — Experimental Investigation and Documentation

**Status:** CLOSED (2026-12-03)

The v0.4.0 phase produced 10 documented experiments and a complete
coverage-tracking record.

### Documentation

| File | Purpose |
|---|---|
| `docs/v0.4.0/COVERAGE_GAPS.md` | Per-requirement coverage assessment for Roadmap v1.0 §5.2 |
| `docs/v0.4.0/COVERAGE_DECISIONS.md` | Per-row decision (COVER NOW / DEFER / ACCEPT) |
| `docs/v0.4.0/CLOSURE_v0.4.0.md` | Interim closure (first batch) |
| `docs/v0.4.0/INTERIM_CLOSURE_AND_RESUMPTION.md` | Resumption record |
| `docs/v0.4.0/FINAL_CLOSURE_v0.4.0.md` | Final closure |
| `docs/v0.4.0/DS-EXP-01_Measurement_Adequacy_Analysis.md` | Analytical adequacy analysis |
| `docs/v0.4.0/DS-EXP-07_3D_Consistency_Check.md` | 3D consistency check |
| `docs/v0.4.0/DS-EXP-08_Temporal_Localization_of_3D_Divergence.md` | Temporal divergence localization |
| `docs/v0.4.0/DS-EXP-07_08_Combined_Experimental_Record.md` | Combined DS-EXP-07/08 record |
| `docs/v0.4.0/DS-EXP-09_Estimator_Comparison_Baseline.md` | External estimator comparison (A2-R2) |
| `docs/v0.4.0/DS-EXP-10_Navigation_Output_Suitability.md` | Navigation output suitability (A5-R1..R4) |
| `docs/v0.4.0/B3R_VO_Data_Lineage_and_Covariance_Readiness.md` | VO covariance readiness inspection |
| `docs/v0.4.0/AQ-alpha1_Analytical_Correction_and_Classification_Review.md` | AQ analysis |
| `docs/v0.4.0/PI-beta_Independent_Review_of_AQ-alpha_and_AQ-alpha1.md` | PI review |
| `docs/v0.4.0/NASA_MER_Visual_Odometry_Protocol_Extraction.md` | External protocol reference |

### Figures (13)

- `docs/v0.4.0/figures/DS07_fig01..05_*.png` (5)
- `docs/v0.4.0/figures/DS08_fig06..09_*.png` (4)
- `docs/v0.4.0/figures/DS09_fig01..02_*.png` (2)
- `docs/v0.4.0/figures/DS10_fig01..02_*.png` (2)

### Data

- `docs/v0.4.0/DS-EXP-09_summary.csv`
- `docs/v0.4.0/DS-EXP-10_summary.csv`
- `docs/v0.4.0/DS-EXP-10_perwaypoint.csv`

### Scripts

- `docs/v0.4.0/generate_figures.py`
- `docs/v0.4.0/run_ds_exp_09.py`
- `docs/v0.4.0/run_ds_exp_10.py`

### Coverage status (final)

| Axis | COVERED | DEFER | ACCEPT | Already complete |
|------|---------|-------|--------|------------------|
| A1 | 0 | 5 | 0 | 0 |
| A2 | 1 | 0 | 1 | 0 |
| A3 | 0 | 1 | 2 | 1 |
| A4 | 0 | 1 | 1 | 0 |
| A5 | 4 | 0 | 0 | 0 |
| **Total** | **5** | **7** | **4** | **1** |

---

## v0.5.0 — Scientific Extraction

**Status:** CLOSED (2026-12-03)

### Documentation

| File | Purpose |
|---|---|
| `docs/v0.5.0/OPENING_v0.5.0.md` | Opening record |
| `docs/v0.5.0/SUSPENSION_v0.5.0.md` | Suspension (historical) |
| `docs/v0.5.0/RESUMPTION_v0.5.0.md` | Resumption record |
| `docs/v0.5.0/EVIDENCE_REGISTER.md` | 43 evidence entries |
| `docs/v0.5.0/SCIENTIFIC_EXTRACTION.md` | 6 findings, 4 contributions, 6 open questions |
| `docs/v0.5.0/CLOSURE_v0.5.0.md` | Closure record |

### Evidence register summary

| Source | Entries |
|---|---|
| DS-EXP-01 | 7 (Category A) |
| DS-EXP-07 | 12 |
| DS-EXP-08 | 8 |
| DS-EXP-09 | 5 |
| DS-EXP-10 | 5 |
| Combined | 6 |
| **Total** | **43** |

---

## Roadmap

`docs/DeepSpace_Research_Roadmap_v1.0.md` — Research trajectory from
v0.2.0 through v0.5.0, with axis coverage tracking, authorization
principle, and transition conditions.

---

## Review status

Review-level status is maintained in each review's corresponding
record. This inventory does not replicate or override those records.

The development sequence is:

**Review A → Review B → Review C → Review D → Review E → Review F
→ Protocol v0.2 → Experimental Phase**

### Protocol status

- Protocol v0.1 is present as a specification template. It is not an
  adopted experimental protocol.
- Protocol v0.2 has not yet been published.

---

## External mirrors

| Platform | DOI / URL | Contents |
|---|---|---|
| Zenodo | `10.5281/zenodo.24656840` | Primary archival record |
| OSF | `10.17605/OSF.IO/6WAQK` | Preregistration record |
| Figshare | `10.6084/m9.figshare.35173654` | Archival record |
| GitHub | `gitdeeper16/DeepSpace` | Source files, scripts, data |
| GitLab | `gitdeeper16/DeepSpace` | Mirror |
| Gitea | `gitdeeper16/DeepSpace` | Mirror |
| Codeberg | `gitdeeper16/DeepSpace` | Mirror |
| Bitbucket | `gitdeeper16/deepspace` | Mirror |
| Website | `deepspace-v2.netlify.app` | Project website |

---

## Version history

| Version | Date | Notes |
|---|---|---|
| 0.1.0 | 2026-11-30 | Project initialized: README, PROJECT_STATUS, CHANGELOG, CITATION.cff, protocol v0.1 working draft, manuscript v0.1-working, decision log Q1–Q5 |
| 0.1.1 | 2026-11-30 | Earlier experimental documentation and audit record |
| 0.1.2 | 2026-12-01 | Conditional Closure Principle adopted; evaluation of commitment structures documented; separation of design and simulation documented; INVENTORY updated for Review D and E |
| 0.2.0 | 2026-12-01 | Aligned with K3_Experimental_Record.md; K-3.x inventory (43 experiments) documented; review-level status delegated to individual records; README, PROJECT_STATUS, CHANGELOG updated; K3_Experimental_Record.md added to root files; OSF_REGISTRATION.md added; Netlify site added; external mirrors added |
| 0.3.0 | 2026-12-02 | Analytical requirements: A1 closed, A2-δ decision, A1-to-A2 interface readiness (READY with PARTIAL IR-2) |
| 0.4.0 | 2026-12-03 | Experimental investigation: 10 experiments (DS-EXP-01..10), 13 figures, coverage tracking; final closure |
| 0.5.0 | 2026-12-03 | Scientific extraction: 43 evidence entries, 6 findings, 4 contributions, 6 open questions; final closure |
