<div align="center">

# DeepSpace

### A Resource-Aware Framework for Coupled Visual Navigation and Autonomous Replanning in GPS-Denied Environments

*A research project on how visual navigation, autonomous replanning and resource constraints can be coordinated in a single framework for lunar surface rovers, developed review-first and not yet in its integrated experimental phase.*

[![Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.24656840-blue)](https://doi.org/10.5281/zenodo.24656840)
[![Figshare DOI](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35173654-orange)](https://doi.org/10.6084/m9.figshare.35173654)
[![OSF Preregistration](https://img.shields.io/badge/OSF-10.17605%2FOSF.IO%2F6WAQK-purple)](https://doi.org/10.17605/OSF.IO/6WAQK)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--8903--0029-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-8903-0029)
[![Version](https://img.shields.io/badge/Version-0.5.0-blue)](CHANGELOG.md)
[![K-3.x record](https://img.shields.io/badge/K--3.x%20record-43%20experiments-informational)](K3_Experimental_Record.md)
[![v0.4.0 experiments](https://img.shields.io/badge/v0.4.0-10%20experiments%20documented-blueviolet)](docs/v0.4.0/FINAL_CLOSURE_v0.4.0.md)
[![v0.5.0 extraction](https://img.shields.io/badge/v0.5.0-43%20evidence%20entries-green)](docs/v0.5.0/CLOSURE_v0.5.0.md)
[![Integrated model](https://img.shields.io/badge/Integrated%20model-not%20authorized-lightgrey)](#authorization-principle)

[**K-3.x Experimental Record**](K3_Experimental_Record.md) ·
[Website (primary)](https://gitdeeper16.github.io/DeepSpace/) · [Website (backup)](https://deepspace-v2.netlify.app/) ·
[GitHub](https://github.com/gitdeeper16/DeepSpace) ·
[Figures](figures/conceptual/) ·
[Data](data/)

</div>

---

> [!IMPORTANT]
> **What exists today.** A geometric experimental record (K-3.x, 43 experiment directories), a conceptual research design with twelve figures, an experimental investigation record (v0.4.0, 10 experiments: DS-EXP-01 through DS-EXP-10), and a scientific extraction record (v0.5.0, 43 evidence entries, 6 findings, 4 contributions). **What does not exist.** An integrated navigation-and-replanning implementation, an integrated simulation, a validated visual-navigation or replanning engine, and any experimental validation of the final model. Protocol v0.2 has not been published.

> [!NOTE]
> **Status snapshot: 2026-12-03 (v0.5.0).** v0.4.0 (Experimental Investigation) and v0.5.0 (Scientific Extraction) are both **CLOSED**. Review-level status (A–F) lives in each review's own record and in [`PROJECT_STATUS.md`](PROJECT_STATUS.md).

## Contents

- [Overview](#overview)
- [Research question](#research-question)
- [Objectives](#objectives)
- [Scope and non-claims](#scope-and-non-claims)
- [Conceptual framework](#conceptual-framework)
- [Development sequence](#development-sequence)
- [Authorization principle](#authorization-principle)
- [K-3.x geometric experimental record](#k-3x-geometric-experimental-record)
- [Experimental protocol](#experimental-protocol)
- [Conceptual figures](#conceptual-figures)
- [Current status](#current-status)
- [Repository structure](#repository-structure)
- [Documentation map](#documentation-map)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

DeepSpace studies **autonomous lunar surface rovers that must operate without satellite positioning**. Such a rover has to keep an operational picture of its surroundings, estimate where it is relative to them, and revise its route when conditions change.

The central concern is not visual navigation or replanning taken alone. It is how the two behave **when coupled under resource constraints**: replanning is not free, and its energy and compute costs depend on what the navigation process currently knows and how uncertain it is.

The intended outcome is an **experimentally assessable integrated model**, not a collection of independent navigation or geometry demonstrations.

## Research question

> **How can visual navigation and autonomous replanning be coupled within a resource-aware framework for lunar surface rover operation in GPS-denied environments?**

The question guides the design and the planned experimental evaluation. It is **not** presented as an already validated result.

The coupling has four interacting parts:

| Part | Role |
|---|---|
| Visual navigation | Supplies information about relative position and surroundings. |
| Autonomous replanning | Uses available information to revise navigation decisions. |
| Resource constraints | Limit the feasibility and timing of both processes. |
| Interaction | A change in one process can alter the operating conditions of the other. |

## Objectives

| # | Objective | Aim |
|:-:|---|---|
| 1 | Visual navigation | Establish the visual and geometric information needed for relative navigation without GPS. |
| 2 | Autonomous replanning | Define when a rover should revise its plan in response to changes in estimated state or environment. |
| 3 | Resource awareness | Account for the operational and computational resources used by navigation and replanning. |
| 4 | Coupled operation | Study the interaction of the two functions rather than evaluating them only independently. |
| 5 | Experimental evaluation | Build a protocol and an integrated model that can be tested under defined conditions, with explicit measurements, baselines and comparison criteria. |

## Scope and non-claims

**In scope**

- GPS-denied navigation of lunar surface rovers.
- Visual and relative geometric information.
- Autonomous navigation-plan revision.
- Coupling between navigation and replanning.
- Resource-aware operation.
- Experimental evaluation of the integrated framework.

**This project does not currently claim**

- ✖ A completed integrated rover navigation system.
- ✖ A validated visual-navigation engine.
- ✖ A validated autonomous-replanning engine.
- ✖ A completed coupled simulation campaign.
- ✖ Experimental validation of the final integrated model.
- ✖ Operational readiness for deployment on a lunar rover.

These remain objectives, or matters requiring later development and evaluation.

## Conceptual framework

The framework is described through twelve **conceptual** figures (see [Conceptual figures](#conceptual-figures)). They depict design intent only; none shows measured results. In summary:

- **Layered architecture.** A GPS-denied lunar environment is perceived by a rover platform with visual sensing. A localization and uncertainty estimator feeds a mission planner/replanner, a risk evaluation, and resource accounting and throttling. A safety and constraint-validation layer rejects unsafe commands (it does not replan). Execution and evaluator logging close the chain (Figure 1).
- **Anti-leakage boundary.** Ground truth and realized error are available to the *evaluator only* and never to the planner (Figure 2).
- **Structured uncertainty degradation.** Localization uncertainty is characterized along four non-interchangeable dimensions (magnitude, degradation rate, temporal change rate, persistence), which differ from i.i.d. white noise (Figure 3).
- **Four baselines, B0–B3.** Static; reactive and blind to the localization uncertainty; uncertainty-aware; uncertainty- *and* resource-aware. B2 and B3 share the same planner, utility function and risk evaluation, and differ only in L4 resource gating (Figures 4, 8).
- **Dual resource accounting.** Energy and compute are tracked separately and must not be assumed to decrease proportionally (Figure 7).
- **Outcome definitions.** Geographic proximity to a target is not scientific completion, and scientific utility cannot compensate for safety violations (Figures 5, 6).
- **Evaluation design.** Six scenarios (S0–S5), paired comparisons with the random seed as the unit of comparison, and a statistical framework that separates confirmatory from exploratory analysis, with hypotheses H1 and H2 and explicit falsification outcomes (Figures 9–12).

Thresholds, gating equations and the Minimum Practically Important Effect are marked **[TBD]** in the corresponding records and figures; no numerical thresholds are assigned here.

## Development sequence

DeepSpace is **review-driven**. The reviews establish the conceptual, methodological, measurement and experimental conditions that must hold before an integrated experiment is authorized. They are not the final research output.

```mermaid
flowchart LR
    A[Review A] --> B[Review B] --> C[Review C] --> D[Review D] --> E[Review E] --> F[Review F]
    F --> P["Protocol v0.2<br/>(not yet published)"]
    P --> X["Integrated experimental phase<br/>(not yet authorized)"]
    V3["v0.3.0 Analytical Requirements<br/>CLOSED 2026-12-02"] -.-> V4
    V4["v0.4.0 Experimental Investigation<br/>CLOSED 2026-12-03"] -.-> V5
    V5["v0.5.0 Scientific Extraction<br/>CLOSED 2026-12-03"] -.-> X
```

The order describes **procedural dependency**, not the current status of any review. Each review's status is recorded in its own record.

## Authorization principle

> **New implementation and simulation of the integrated framework remain unauthorized until all six reviews (A–F) are closed and Protocol v0.2 has been published.**

Three matters are kept separate:

| # | Matter | Note |
|:-:|---|---|
| 1 | Existing research records | Including the K-3.x series. Their existence does not authorize new work. |
| 2 | Review completion | Closing one review does not by itself authorize implementation or integrated experiments. |
| 3 | New implementation, simulation and integrated experiments | Requires all six reviews closed, Protocol v0.2 published, and explicit project-level authorization. |

Progress in one category does not establish completion or authorization in another. Creating directories, scripts or documents is not authorization.

## K-3.x geometric experimental record

The repository holds **43 experiment directories** with code and result files, in three geometric sub-series.

| Sub-series | Experiments | Count | Subject |
|---|---|:-:|---|
| K-3.1 | Exp_001–Exp_008 | 8 | Relative distance change between two reference points |
| K-3.2 | Exp_009–Exp_020 | 12 | Relative angle change between two axes |
| K-3.3 | Exp_021–Exp_043 | 23 | Relative configuration change between two components |
| **Total** | **Exp_001–Exp_043** | **43** | |

The experiments use a geometric model of a **three-contact rover** with an equilateral support triangle (base radius 0.25 m). Their metric is the **Static Stability Margin**: the signed distance from the center-of-mass projection to the support-polygon boundary.

### Evidence levels

| Level | Criterion | Exclusive count | Cumulative |
|:-:|---|:-:|:-:|
| L1 | Code and results present | 19 | 43 |
| L2 | L1 plus a designated summary (`summary.txt` or `summary.json`) | 23 | 24 |
| L3 | L2 plus a documented post-run audit (`audit/`) | 1 | 1 |
| | **Total** | **43** | |

These are **descriptive documentation levels only**. They do not establish scientific quality, adequacy or formal acceptance. The full experiment-by-experiment inventory is in [`K3_Experimental_Record.md`](K3_Experimental_Record.md).

> [!NOTE]
> **Exp_014** contains `analysis_summary.txt` and `limiting_edge_summary.csv` but does not meet the specific L2 summary-file criterion adopted in the record. Its L1 classification reflects that criterion, not an absence of summary material.

### What the K-3.x record is not

- **Different metric.** Review C, Section C.8 specifies **Torque Margin**; the K-3.x series uses **Static Stability Margin**. These are physically distinct quantities. K-3.x is not an implementation of the C.8 measurement.
- **Not C.33.** The existence of K-3.3 experiments does not establish that the C.33 experimental requirements are satisfied. How K-3.x, C.33 and the B0–B3 baselines relate remains subject to the documented reconciliation.
- **Not the integrated experiment.** The K-3.x outputs are a geometric research record and must not be confused with the final integrated visual-navigation and replanning experiment.

## Experimental protocol

The integrated experimental phase is intended to follow the review sequence and the publication of **Protocol v0.2**.

> Protocol v0.1 is a specification template, **not** an adopted protocol. Protocol v0.2 has **not** been published.

At minimum, the protocol must define:

- the experimental environment,
- the rover's initial and operational states,
- visual-navigation inputs and outputs,
- autonomous-replanning conditions,
- resource constraints and measurements,
- experimental baselines,
- evaluation metrics,
- failure and termination conditions,
- reproducibility requirements,
- result reporting and comparison procedures.

This list describes the intended role of the protocol. It is not evidence that the protocol has been adopted or the integrated experiment authorized.

## Conceptual figures

All figures below are **conceptual diagrams**. No experimental results are depicted, and no numerical parameters or thresholds are implied.

<p align="center">
  <a href="figures/conceptual/Figure_01_DeepSpace_Overall_Architecture.png"><img src="figures/conceptual/Figure_01_DeepSpace_Overall_Architecture.png" alt="Figure 1: DeepSpace overall research architecture" width="820"></a>
  <br><sub><b>Figure 1.</b> Overall research architecture: lunar environment, rover platform with visual sensing, localization and uncertainty estimator, planner, risk evaluation, resource accounting, safety validation, execution, and a separate evaluator.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_02_Localization_Information_Separation.png"><img src="figures/conceptual/Figure_02_Localization_Information_Separation.png" alt="Figure 2: Anti-leakage boundary" width="820"></a>
  <br><sub><b>Figure 2.</b> Localization information separation and anti-leakage boundary. True state and realized error are isolated from the planner.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_03_Localization_Uncertainty_Degradation.png"><img src="figures/conceptual/Figure_03_Localization_Uncertainty_Degradation.png" alt="Figure 3: Localization uncertainty degradation dimensions" width="820"></a>
  <br><sub><b>Figure 3.</b> Four independent degradation dimensions of localization uncertainty (magnitude, degradation rate, temporal change rate, persistence duration).</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_04_Baseline_Architecture_Comparison.png"><img src="figures/conceptual/Figure_04_Baseline_Architecture_Comparison.png" alt="Figure 4: Baseline architecture comparison B0 to B3" width="820"></a>
  <br><sub><b>Figure 4.</b> Baseline comparison B0–B3. B2 and B3 share the same planner, utility function and risk evaluation; they differ only in L4 gating.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_05_Scientific_Target_Evaluation.png"><img src="figures/conceptual/Figure_05_Scientific_Target_Evaluation.png" alt="Figure 5: Scientific target evaluation and mission outcomes" width="820"></a>
  <br><sub><b>Figure 5.</b> Scientific target evaluation and mission outcomes. Geographic proximity alone is not scientific completion.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_06_Safety_Utility_Non_Compensation.png"><img src="figures/conceptual/Figure_06_Safety_Utility_Non_Compensation.png" alt="Figure 6: Safety and scientific utility non-compensation principle" width="820"></a>
  <br><sub><b>Figure 6.</b> Non-compensation principle: scientific utility cannot compensate for safety violations. Reference lines are conceptual.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_07_Dual_Resource_Accounting.png"><img src="figures/conceptual/Figure_07_Dual_Resource_Accounting.png" alt="Figure 7: Dual resource accounting architecture" width="820"></a>
  <br><sub><b>Figure 7.</b> Dual resource accounting: separate energy and compute ledgers feeding L4 resource accounting and throttling.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_08_Resource_Aware_Replanning.png"><img src="figures/conceptual/Figure_08_Resource_Aware_Replanning.png" alt="Figure 8: Resource-aware replanning mechanism, B2 versus B3" width="820"></a>
  <br><sub><b>Figure 8.</b> Resource-aware replanning, B2 (no gating) versus B3 (budget-aware gating). Gating thresholds and scheduling equations are marked [TBD].</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_09_Experimental_Scenario_Matrix.png"><img src="figures/conceptual/Figure_09_Experimental_Scenario_Matrix.png" alt="Figure 9: Experimental scenario matrix S0 to S5" width="820"></a>
  <br><sub><b>Figure 9.</b> Experimental scenario matrix S0–S5 (nominal, gradual drift, step spike, miscalibrated, tight budget, severe stress). No parameters assigned.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_10_Paired_Experimental_Design.png"><img src="figures/conceptual/Figure_10_Paired_Experimental_Design.png" alt="Figure 10: Paired experimental comparison design" width="820"></a>
  <br><sub><b>Figure 10.</b> Paired comparison design. The random seed is the primary unit of comparison; repeated time steps within a run are not independent samples.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_11_Statistical_Evaluation_Framework.png"><img src="figures/conceptual/Figure_11_Statistical_Evaluation_Framework.png" alt="Figure 11: Statistical evaluation framework" width="820"></a>
  <br><sub><b>Figure 11.</b> Statistical evaluation framework: seed-level aggregation, paired differences, effect sizes, confidence intervals, paired bootstrap and permutation tests, Holm–Bonferroni correction.</sub>
</p>

<p align="center">
  <a href="figures/conceptual/Figure_12_Hypothesis_Falsification_Framework.png"><img src="figures/conceptual/Figure_12_Hypothesis_Falsification_Framework.png" alt="Figure 12: Hypothesis testing and falsification framework" width="820"></a>
  <br><sub><b>Figure 12.</b> Hypothesis testing and falsification framework (H1: B2 vs B1; H2: B3 vs B2; B3 vs B0 end-to-end). The Minimum Practically Important Effect is fixed before execution and is [TBD].</sub>
</p>

## Current status

**Status snapshot: 2026-12-01**

The project combines two states that should not be conflated:

1. A **geometric experimental record** (K-3.x) of 43 experiment directories.
2. An **integrated navigation and replanning model** that remains in the design and review phase.

| Component | Documented status |
|---|---|
| K-3.x experimental record | 43 experiment directories inventoried |
| v0.3.0 analytical requirements | CLOSED (2026-12-02) |
| v0.4.0 experimental investigation | CLOSED (2026-12-03), 10 experiments, 5 coverage rows COVERED |
| v0.5.0 scientific extraction | CLOSED (2026-12-03), 43 evidence entries, 6 findings |
| Conceptual figures | 12 conceptual figures; no results depicted |
| Reviews A–F | Status kept in each review's own record |
| Protocol v0.1 | Specification template, not adopted |
| Protocol v0.2 | Not yet published |
| Integrated implementation | Not authorized |
| Integrated simulation | Not authorized |
| Final experimental phase | Not yet authorized |

The presence of the K-3.x record does not establish completion of the integrated model, and the absence of integrated-model outputs does not invalidate the K-3.x record.

## Repository structure

```text
DeepSpace/
├── README.md
├── PROJECT_STATUS.md
├── K3_Experimental_Record.md
├── INVENTORY.md
├── CHANGELOG.md
├── AUTHORS.md
├── CITATION.cff
├── LICENSE
├── docs/
│   ├── protocol/        # working protocol v0.1, reviews A–F
│   ├── decisions/       # decision log, methodological notes
│   └── manuscript/      # working manuscript draft
├── design/              # architecture, models, scenarios, ablations
├── figures/
│   └── conceptual/      # Figure_01 … Figure_12 (PNG)
├── experiments/         # Exp_001 … Exp_043 (K-3.x record)
├── simulation/          # reserved; implementation not authorized
├── src/                 # reserved; integrated implementation not authorized
├── configs/ · tests/    # reserved
├── data/ · results/ · analysis/ · outputs/ · logs/
└── archive/             # superseded protocols and designs
```

## Documentation map

| Document | Purpose |
|---|---|
| [`README.md`](README.md) | Project description, scope, development sequence and status. |
| [`PROJECT_STATUS.md`](PROJECT_STATUS.md) | Detailed project-state and authorization record. |
| [`K3_Experimental_Record.md`](K3_Experimental_Record.md) | Inventory and evidence classification of the K-3.x series. |
| [`INVENTORY.md`](INVENTORY.md) | Repository inventory and artifact references. |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history. |
| [`AUTHORS.md`](AUTHORS.md) | Authorship and contribution record. |
| Review A–F records | Review-specific research and methodological documentation. |
| Protocol v0.2 | Intended protocol for the integrated phase (not yet published). |
| [`docs/v0.4.0/`](docs/v0.4.0/) | Experimental investigation record (10 experiments, coverage tracking, closure). |
| [`docs/v0.5.0/`](docs/v0.5.0/) | Scientific extraction record (43 evidence entries, 6 findings, 4 contributions). |
| [`docs/DeepSpace_Research_Roadmap_v1.0.md`](docs/DeepSpace_Research_Roadmap_v1.0.md) | Research trajectory and authorization principle. |

Take the detailed state of any review or artifact from its own record rather than inferring it from this overview.

## Citation

Machine-readable metadata is in [`CITATION.cff`](CITATION.cff).

**APA**

> Baladi, S. (2026). *DeepSpace: A Resource-Aware Framework for Coupled Visual Navigation and Autonomous Replanning in GPS-Denied Environments* (Version 0.5.0). Zenodo. https://doi.org/10.5281/zenodo.24656840

**APA (OSF Preregistration)**

> Baladi, S. (2026, December 2). *DeepSpace v0.2.0: A Resource-Aware Framework for Coupled Visual Navigation and Autonomous Replanning in GPS-Denied Environments*. OSF. https://doi.org/10.17605/OSF.IO/6WAQK

<details>
<summary><b>BibTeX</b></summary>

```bibtex
@software{baladi_deepspace_2026,
  author    = {Baladi, Samir},
  title     = {DeepSpace: A Resource-Aware Framework for Coupled Visual Navigation and Autonomous Replanning in GPS-Denied Environments},
  year      = {2026},
  publisher = {Zenodo},
  version   = {v0.5.0},
  doi       = {10.5281/zenodo.24656840},
  url       = {https://doi.org/10.5281/zenodo.24656840}
}
```

</details>

**Identifiers**

| Resource | Identifier |
|---|---|
| Zenodo | [10.5281/zenodo.24656840](https://doi.org/10.5281/zenodo.24656840) |
| Figshare | [10.6084/m9.figshare.35173654](https://doi.org/10.6084/m9.figshare.35173654) |
| OSF | [10.17605/OSF.IO/6WAQK](https://doi.org/10.17605/OSF.IO/6WAQK) |
| GitHub | [gitdeeper16/DeepSpace](https://github.com/gitdeeper16/DeepSpace) |
| Website (primary) | [gitdeeper16.github.io/DeepSpace](https://gitdeeper16.github.io/DeepSpace/) |
| Website (backup) | [deepspace-v2.netlify.app](https://deepspace-v2.netlify.app/) |
| ORCID (PI) | [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029) |

## Author

**Samir Baladi** — Principal Investigator, Author and Protocol Designer, Ronin Institute / Rite of Renaissance

| | |
|---|---|
| Email | gitdeeper@gmail.com |
| ORCID | [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029) |
| Website | [deepspace-v2.netlify.app](https://deepspace-v2.netlify.app) |
| GitHub | [gitdeeper16/DeepSpace](https://github.com/gitdeeper16/DeepSpace) |

| GitLab | [gitdeeper16/DeepSpace](https://gitlab.com/gitdeeper16/DeepSpace) |
| Gitea | [gitdeeper16/DeepSpace](https://gitea.com/gitdeeper16/DeepSpace) |
| Codeberg | [gitdeeper16/DeepSpace](https://codeberg.org/gitdeeper16/DeepSpace) |
| Bitbucket | [gitdeeper16/DeepSpace](https://bitbucket.org/gitdeeper16/DeepSpace) |


## License

Documentation: **CC BY 4.0**. See [`LICENSE`](LICENSE).

---

<div align="center">

**DeepSpace v0.5.0** — *Resource-aware coupling of visual navigation and autonomous replanning.*

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance

</div>
