# DeepSpace — Research Roadmap v1.0

**Project:** DeepSpace
**Document:** Research Roadmap
**Version:** 1.0
**Date:** 2026-12-02
**Principal Investigator:** Samir Baladi
**Status:** PROPOSED — Pending Principal Investigator Approval

---

## 1. Purpose

This document establishes the proposed research trajectory for the DeepSpace
project, defining the relationship between its successive development versions
and the intended scientific objectives of each phase.

The roadmap separates analytical requirements development, empirical
investigation, and scientific extraction into distinct but connected stages.

Its purpose is to preserve methodological clarity while allowing experimental
evidence to emerge before final scientific conclusions and synthesis are
formulated.

This document is a planning reference. It does not independently authorize the
opening of research axes, implementation activities, experiments, or
publication.

---

## 2. Research Development Trajectory

The proposed development trajectory consists of four principal stages.

| Version | Research Phase | Primary Objective |
|---|---|---|
| v0.2.0 | Initial Framework | Establish the initial DeepSpace framework |
| v0.3.0 | Analytical Requirements | Establish and examine the analytical requirements |
| v0.4.0 | Experimental Investigation and Documentation | Conduct empirical experiments and document their evidence |
| v0.5.0 | Scientific Extraction and Synthesis | Extract, interpret, and synthesize scientific findings |

Each version has a distinct research function. Completion of one phase does not
automatically authorize the next.

---

## 3. v0.2.0 — Initial Framework

**Status:** PUBLISHED

The initial version established the foundational framework of DeepSpace.

It serves as an independent historical and technical reference for subsequent
research development.

The published version remains unchanged.

No modification to v0.2.0 is implied or authorized by this roadmap.

---

## 4. v0.3.0 — Analytical Requirements Development

**Status:** OPEN — DRAFT

The third version establishes the analytical foundation for investigating
visual navigation capabilities.

Its research structure identifies five principal axes:

- A1 — Visual Observation
- A2 — State Estimation
- A3 — Localization
- A4 — Uncertainty
- A5 — Navigation Outputs

### 4.1 Current Recorded State

| Research Axis | Status |
|---|---|
| A1 — Visual Observation | CLOSED — 2026-12-02 |
| A2 — State Estimation | LOCKED |
| A3 — Localization | NOT OPENED |
| A4 — Uncertainty | NOT OPENED |
| A5 — Navigation Outputs | NOT OPENED |

The A1-to-A2 Interface Readiness Assessment is recorded as:

**READY — with PARTIAL (IR-2).**

The current session was closed under decision A2-δ on 2026-12-02.

The closure of A1 and the completion of the interface-readiness assessment do
not authorize A2 or any subsequent research axis.

The v0.3.0 analytical requirements document remains OPEN — DRAFT.

---

## 5. v0.4.0 — Experimental Investigation and Documentation

**Status:** PROPOSED

### 5.1 Primary Objective

The fourth version is intended to move DeepSpace from analytical requirements
development into empirical investigation.

Its central objective is to conduct actual experiments addressing the five
research axes and systematically document the resulting observations,
measurements, evidence, limitations, and failures.

The experimental work and its documentation are concurrent activities.

Documentation is not postponed until the end of the experimental phase.

### 5.2 Experimental Research Axes

**A1 — Visual Observation**

Investigate the actual capacity to obtain, extract, and assess visual
information under experimental conditions.

Examine the relationship between visual observability, information extraction,
and the validity of extracted information.

**A2 — State Estimation**

Investigate the capacity to estimate the relevant system state from available
observations and compare estimated states against independently established
reference information.

**A3 — Localization**

Investigate localization performance, position estimation, positional
deviation, and behavior under changing observational and environmental
conditions.

**A4 — Uncertainty**

Investigate uncertainty estimation and its relationship to actual observed
errors.

Examine whether uncertainty representations adequately reflect the reliability
and limitations of the system's estimates.

**A5 — Navigation Outputs**

Investigate the production and functional suitability of navigation outputs.

Examine how the outputs relate to the preceding research axes and whether they
support the intended navigation functions.

### 5.3 Experimental Documentation

Every experiment should have a corresponding record containing, where
applicable:

- Experiment identifier and research axis.
- Experimental objective and question.
- Environment and experimental configuration.
- Hardware, software, and relevant system versions.
- Input conditions and experimental parameters.
- Reference measurements or ground-truth information, where available.
- Raw observations and collected data.
- Actual outputs and measured results.
- Failures, anomalies, and unexpected behavior.
- Limitations and unresolved questions.
- Reproduction information and associated artifacts.

The documentation must distinguish actual observations from interpretations and
hypotheses.

Missing information must remain explicitly identifiable rather than being
silently omitted or replaced with assumed values.

### 5.4 Exploratory Nature

The experimental investigation may reveal capabilities, limitations,
unexpected behaviors, and relationships that were not fully anticipated during
analytical requirements development.

Such discoveries must be documented without retroactively presenting them as
established requirements or predetermined outcomes.

The experimental phase is not required to produce exclusively positive results.

Negative findings, unsuccessful experiments, and evidence of limitations are
legitimate research outcomes.

### 5.5 Experimental Boundaries

The following are not predetermined by this roadmap:

- Simulation engine selection.
- Camera and sensor configuration.
- State-estimation algorithms.
- Localization algorithms.
- Uncertainty-estimation methods.
- Navigation architectures.
- Experimental performance thresholds.

These matters require appropriate research and explicit decisions within the
authorized scope of the experimental phase.

Exploratory findings must not automatically be treated as final scientific
validation.

---

## 6. v0.5.0 — Scientific Extraction and Synthesis

**Status:** PROPOSED

### 6.1 Primary Objective

The fifth version is intended to extract scientific findings from the
experimental evidence documented during v0.4.0.

Its purpose is not simply to summarize experimental activity.

It must examine what the evidence establishes, what it does not establish, and
what scientific conclusions can legitimately be derived from the observed
results.

### 6.2 Scientific Extraction

The extraction phase is expected to address:

**Empirical Findings**

Identify the findings supported by the collected experimental evidence.

**Capability Assessment**

Determine which investigated capabilities were demonstrated, partially
demonstrated, or not demonstrated.

**Failure Analysis**

Examine observed failures, anomalies, and limitations.

**Cross-Axis Relationships**

Analyze relationships and dependencies among Visual Observation, State
Estimation, Localization, Uncertainty, and Navigation Outputs.

**Uncertainty and Evidence Limitations**

Determine the extent to which the available evidence supports the extracted
conclusions.

**Scientific Contributions**

Identify the contributions justified by the experimental results.

**Open Research Questions**

Establish which questions remain unresolved and which require further
investigation.

### 6.3 Evidence-Based Conclusions

Scientific conclusions must remain proportional to the available evidence.

The extraction phase must preserve the distinction between:

- Direct experimental observations.
- Measured results.
- Interpretations.
- Explanatory hypotheses.
- Established findings.
- Unresolved questions.

No capability should be declared validated solely because an experiment was
successfully executed.

The scope and limitations of every conclusion must remain explicit.

---

## 7. Methodological Principles

The following principles govern the proposed research trajectory.

**Principle 1 — Separation of Research Phases**

Analytical requirements, empirical investigation, and scientific extraction are
distinct research activities.

**Principle 2 — Experimentation and Documentation Are Concurrent**

Experimental evidence must be documented as it is generated.

**Principle 3 — Evidence Before Scientific Extraction**

Scientific conclusions must derive from documented experimental evidence rather
than precede it.

**Principle 4 — Failure Is Valid Evidence**

Failed experiments and observed limitations must be preserved and analyzed.

**Principle 5 — No Predetermined Technical Solution**

Technical choices must be justified by research requirements and experimental
evidence.

**Principle 6 — No Automatic Phase Transition**

Completion of a version does not automatically authorize the subsequent
version.

**Principle 7 — Preservation of Research History**

Previous versions, decisions, records, and experimental artifacts must remain
traceable.

**Principle 8 — Conclusions Must Not Exceed Evidence**

The strength and scope of scientific claims must reflect the quality, coverage,
and limitations of the available evidence.

---

## 8. Version Transition Conditions

| Transition | Intended Condition |
|---|---|
| v0.2.0 → v0.3.0 | Initial framework established |
| v0.3.0 → v0.4.0 | Experimental phase explicitly authorized by the Principal Investigator |
| v0.4.0 → v0.5.0 | Experimental records and evidence sufficiently documented for scientific extraction, subject to PI review |
| v0.5.0 → Subsequent Version | Scientific findings reviewed and subsequent research direction explicitly decided |

These conditions describe intended transition criteria. They do not constitute
automatic authorization.

---

## 9. Governance and Authorization

The Principal Investigator retains authority over:

- Opening and closing research phases.
- Authorizing individual research axes.
- Approving experimental scope.
- Approving material changes to research direction.
- Accepting scientific findings.
- Authorizing publication and subsequent versions.

The roadmap itself does not override any previously recorded decision.

In particular:

- A1 remains CLOSED.
- A2 remains LOCKED.
- A3–A5 remain NOT OPENED.
- The v0.3.0 session closure decision A2-δ remains valid.

No experimental activity is authorized merely by creating or approving this
roadmap.

---

## 10. Current Roadmap Status

**Document Status:** PROPOSED — Pending PI Approval

**Current Project Position:**

- v0.2.0 — PUBLISHED.
- v0.3.0 — OPEN — DRAFT.
- v0.4.0 — PROPOSED — Experimental Investigation and Documentation.
- v0.5.0 — PROPOSED — Scientific Extraction and Synthesis.

The roadmap establishes a proposed direction for the next stages of DeepSpace
without changing the current authorization state.

---

## 11. Closing Statement

The proposed development trajectory follows three fundamental research
movements:

**Analytical Requirements → Experimental Investigation and Documentation → Scientific Extraction and Synthesis.**

DeepSpace will first establish what needs to be investigated, then examine
actual system behavior through experiments while preserving the resulting
evidence, and finally derive scientific findings from that evidence.

The purpose of this progression is to ensure that scientific conclusions emerge
from actual investigation rather than from assumptions embedded in the initial
design.

---

**End of Document**
