# Project Inventory — DeepSpace v0.2.0

**Project:** DeepSpace — A Resource-Aware Framework for Coupled Visual
Navigation and Autonomous Replanning in GPS-Denied Environments
**Version:** v0.2.0
**Date:** 2026-12-01
**Author:** Samir Baladi
**License:** CC-BY-4.0

---

## Identifiers

| Resource | Identifier |
|---|---|
| Zenodo DOI | `10.5281/zenodo.24656840` |
| GitHub | https://github.com/gitdeeper16/DeepSpace |
| Website | https://deepspace-v2.netlify.app |
| ORCID | 0009-0003-8903-0029 |

---

## Root files

| # | File | Purpose |
|---|------|---------|
| 1 | `README.md` | Main project description, research scope, development sequence, and current status (v1.0) |
| 2 | `PROJECT_STATUS.md` | Detailed project-state and authorization record (v0.2.0) |
| 3 | `CHANGELOG.md` | Version history (v0.2.0) |
| 4 | `CITATION.cff` | Machine-readable citation |
| 5 | `LICENSE` | CC-BY-4.0 |
| 6 | `AUTHORS.md` | Author information |
| 7 | `INVENTORY.md` | This file (v0.2.0) |
| 8 | `K3_Experimental_Record.md` | Complete inventory and evidence classification of the K-3.x experimental series (v0.1) |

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
| GitHub | `gitdeeper16/DeepSpace` | Source files, scripts, data |
| Website | `deepspace-v2.netlify.app` | Project website |

---

## Version history

| Version | Date | Notes |
|---|---|---|
| 0.1.0 | 2026-11-30 | Project initialized: README, PROJECT_STATUS, CHANGELOG, CITATION.cff, protocol v0.1 working draft, manuscript v0.1-working, decision log Q1–Q5 |
| 0.1.1 | 2026-11-30 | Earlier experimental documentation and audit record |
| 0.1.2 | 2026-12-01 | Conditional Closure Principle adopted; evaluation of commitment structures documented; separation of design and simulation documented; INVENTORY updated for Review D and E |
| 0.2.0 | 2026-12-01 | Aligned with K3_Experimental_Record.md; K-3.x inventory (43 experiments) documented; review-level status delegated to individual records; README, PROJECT_STATUS, CHANGELOG updated; K3_Experimental_Record.md added to root files |
