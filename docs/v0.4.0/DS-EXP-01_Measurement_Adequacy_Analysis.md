# DS-EXP-01 — Measurement Adequacy Analysis

**Project:** DeepSpace
**Experiment:** DS-EXP-01 — Visual Odometry under Wheel-Slip and Localization-Uncertainty Conditions
**Document Type:** Analytical — Measurement Adequacy
**Version:** 1.0 (Draft)
**Date:** 2026-12-02
**Status:** DRAFT — ANALYSIS (Not a closure, not an authorization)
**References:**
- `DS-EXP-01_Protocol_Draft.md` v1.0
- `NASA_MER_Visual_Odometry_Protocol_Extraction.md` v1.1 (SOURCE EXTRACTION — CLOSED)

**Evidence Rule:** Evidence Presence Is Not Evidence Adequacy

---

## 1. Purpose

This document determines whether the measurements proposed in `DS-EXP-01_Protocol_Draft.md` v1.0 are **capable**, in principle, of answering the two questions DS-EXP-01 was created for:

1. **Track A:** Is there a detectably significant difference between wheel-odometry position error and VO position error under controlled slip conditions?
2. **Track B:** Is the declared pose covariance statistically consistent with the empirically observed pose error distribution?

This analysis **does not**:

- Select a simulation engine.
- Select a dataset.
- Select a VO algorithm.
- Fix D-1 through D-16.
- Authorize implementation.
- Modify the protocol.

It determines only **measurement capability**, not experimental execution.

---

## 2. Platform Constraint (C-01)

**Constraint C-01 — No real field robotic platform is available to the project. Scientific validity must not depend on acquiring or owning one.**

This constraint is adopted. It redefines DS-EXP-01 as a simulation-based and recorded-data-based experiment. It does not invalidate the scientific question, nor does it authorize relaxation of measurement rigor. It relocates the source of evidence from physical field trials to three admissible sources.

---

## 3. Four Measurement Levels

DS-EXP-01 evidence is organized into four levels. Each level has a distinct role, distinct claim scope, and distinct limits.

### 3.1 Level 1 — Synthetic Measurement Validation

**Role:** Verify that the measurement tools and statistical analyses behave correctly on data whose ground truth is fully controlled by construction.

**What this level can establish:**
- That position-error computation is correct on data with known error.
- That NEES computation is correct on data with known covariance and known error.
- That the chosen statistical tests behave correctly under known null and alternative hypotheses.
- That the statistical power of a given number of repetitions is as intended.

**What this level cannot establish:**
- That any VO algorithm performs well.
- That covariance calibration transfers to real data.
- That slip-detection logic behaves correctly under realistic dynamics.

**Claim scope:** Instrumentation validity only.

**Ground-truth requirement:** Fully synthetic, defined at construction, no measurement uncertainty.

### 3.2 Level 2 — Recorded Dataset Evaluation

**Role:** Evaluate VO and measurement tools on real, recorded data (imagery, motion, reference measurements, where available).

**What this level can establish:**
- VO behavior on the specific recorded dataset.
- Comparison against reference measurements, where available, with the reference's accuracy documented.
- Failure-mode characterization under the dataset's conditions.

**What this level cannot establish:**
- Generalization beyond the recorded dataset's conditions.
- Behavior under conditions not represented in the dataset.
- Physical validation in the sense of independent, controlled ground truth.

**Claim scope:** Bounded to the recorded dataset and its documented conditions.

**Ground-truth requirement:** Whatever reference the dataset provides, with its accuracy, resolution, and synchronization documented. Reference quality is a known limiting factor at this level.

### 3.3 Level 3 — Controlled Simulation Evaluation

**Role:** Evaluate VO, wheel odometry, slip detection, and covariance calibration under controlled, simulated conditions.

**What this level can establish:**
- Relative behavior of VO and wheel odometry under controlled slip magnitudes.
- Accumulation of wheel-odometry error under simulated dynamics.
- Covariance calibration under simulated noise and error models.
- Failure-mode behavior under simulated feature scarcity, motion limits, and overlap conditions.

**What this level cannot establish:**
- Transfer of findings to physical environments.
- Behavior of phenomena not modeled in the simulation.
- Physical validation of any kind.

**Claim scope:** Bounded to the simulation model and its documented assumptions.

**Ground-truth requirement:** Simulated ground truth — exact within the model, but **not** a physical reference. Must be documented as `simulated ground truth`, never as `physical ground truth`.

### 3.4 Level 4 — Physical Validation

**Status:** OUT OF SCOPE under C-01.

**What this level would establish:**
- Independent physical verification of any finding from Levels 1–3.
- Behavior under real, uncontrolled environmental conditions.

**Why it is out of scope:**
- No real field robotic platform available.
- No independent physical ground-truth instrumentation available.

**Documentation requirement:** Level 4 remains an explicit, documented constraint of DS-EXP-01. It is **not** an open task, **not** a pending item, and **not** a hidden assumption. It is a known limitation of the entire experiment.

---

## 4. Non-Mixing Rules (Mandatory)

These rules are binding on every analysis performed under this document.

### 4.1 No evidence mixing between levels

- Success at Level 1 does **not** establish any VO performance.
- Success at Level 2 does **not** establish behavior under conditions not in the dataset.
- Success at Level 3 does **not** establish physical validity.
- No finding from any level may be presented as evidence at a higher level.

**Every reported result must carry an explicit level tag.**

### 4.2 Independence of Track A and Track B

- Detectability of position-error differences (Track A) does **not** establish covariance calibration quality (Track B).
- Covariance calibration quality (Track B) does **not** establish position-error detectability (Track A).
- A trial that produces a Track A result and a Track B result produces **two independent results**. They are never combined into a single "success."

**Every reported result must carry an explicit track tag.**

### 4.3 No measurement capability before reference capability

- No claim of detectability is admissible unless the reference against which detection is performed is specified, with its accuracy, resolution, and synchronization.
- No NEES computation is admissible unless the 6-DOF reference (position **and** orientation) is specified. A position-only reference is insufficient for a 6-DOF NEES.
- "We can measure it" is not a claim. "We can measure it against reference R with accuracy A, resolution Δ, and synchronization σ, at level L" is a claim.

**Every capability claim must name its reference.**

---

## 5. Track A — Detectability Analysis (Adequacy Check)

### 5.1 The question

Is the expected difference between wheel-odometry position error and VO position error large enough, relative to expected measurement noise, to be detectable?

### 5.2 Expected effect size (from MER evidence)

From `NASA_MER_Visual_Odometry_Protocol_Extraction.md`:
- Wheel-odometry error exceeded 10% after 1.4 m of driving (ground-based engineering model, 85% slip).
- VO position error remained below 1% of traverse distance in the same test.
- On Opportunity Sol 188–191: 1.6 m odometry underestimation over 19 m actual travel; nearly 5 m difference between final estimated positions.

**Expected effect size:** order of magnitude (~10×) difference between wheel-odometry error and VO error under high slip.

### 5.3 Detectability conditions per level

| Level | Reference | Expected Noise | Detectable? |
|---|---|---|---|
| **L1 — Synthetic** | Exact by construction | Near-zero (numerical) | **Yes**, trivially. Validates that the tool *can* detect a known difference. |
| **L2 — Recorded** | Dataset reference (accuracy TBD per dataset) | Reference measurement noise | **Conditional** — depends on dataset reference quality, to be verified per dataset. |
| **L3 — Simulated** | Simulated ground truth (exact) | Simulated sensor noise only | **Yes**, conditional on simulated noise model being realistic enough to make the test meaningful. |
| **L4 — Physical** | Not available | Not applicable | **Out of scope.** |

### 5.4 Adequacy verdict — Track A

**Detectability is achievable at Levels 1 and 3, and conditionally at Level 2, provided that:**
- A reference is named per level.
- The simulated noise model at Level 3 is documented and justified.
- The recorded dataset at Level 2 provides a documented reference.

**Failure mode to guard against:** declaring Track A "validated" purely from Level 1 (synthetic) results. Level 1 validates the tool, not the experiment's power against real error magnitudes.

---

## 6. Track B — Statistical Power Analysis (Adequacy Check)

### 6.1 The question

Given a specific miscalibration (e.g., average NEES = 1.5 instead of 1.0), how many pose estimates are required to detect it with acceptable statistical power?

### 6.2 Framework

Under H0 (covariance correctly calibrated), average NEES over N independent pose estimates follows a distribution centered at 1 with variance that decreases with N. Under H1 (average NEES = 1 + δ for some δ > 0), the distribution shifts.

**Sample size required** depends on:
- δ (effect size to detect).
- Desired false-positive rate (α).
- Desired statistical power (1 − β).
- Independence assumption between successive NEES values (a nontrivial assumption, because successive pose estimates in a single trial are correlated).

### 6.3 Sample size is not yet fixed

The protocol currently leaves D-9 (repetition minimum) OPEN. This document does not fix it. It states the **condition** under which D-9 can be fixed:

> D-9 can be set scientifically only after δ, α, β, and the independence assumption are each explicitly chosen.

### 6.4 Detectability conditions per level

| Level | NEES computed against | Independence Assumption | Detectable? |
|---|---|---|---|
| **L1 — Synthetic** | Exact known covariance and error | Fully controllable | **Yes.** Validates the power-analysis framework. |
| **L2 — Recorded** | Dataset reference (6-DOF) | Per-trial, but within-trial correlation typically strong | **Conditional.** Power must account for within-trial correlation. |
| **L3 — Simulated** | Simulated ground truth | Controlled but must be documented | **Yes**, conditional on simulated noise realism. |
| **L4 — Physical** | Not available | Not applicable | **Out of scope.** |

### 6.5 6-DOF NEES requirement

**NEES for a 6-DOF pose requires a 6-DOF reference.** Position-only reference is insufficient. This excludes datasets that provide only position ground truth from Track B evaluation. Such datasets may still serve Track A.

**This is a filtering criterion for dataset selection at Level 2.** It does not select a dataset; it states which datasets are admissible.

### 6.6 Adequacy verdict — Track B

**Statistical power is achievable at Levels 1 and 3.** At Level 2, it is **conditional** on the dataset providing a 6-DOF reference and on the within-trial correlation being documented.

**Failure mode to guard against:** declaring covariance calibration "tested" using a dataset with only position ground truth. A 6-DOF NEES cannot be computed from a position-only reference.

---

## 7. Checkability Analysis

### 7.1 The question

Are the acceptance criteria (Track A: position-error threshold; Track B: NEES acceptance band) formulable **before** execution, or will they be chosen after seeing results?

### 7.2 Current status

In `DS-EXP-01_Protocol_Draft.md` v1.0, the following are OPEN:
- D-10 (NEES acceptance band).
- D-11 (Position error acceptance criteria).
- D-16 (Statistical analysis method).

### 7.3 Checkability conditions

Acceptance criteria are **checkable before execution** if and only if:

1. The null hypothesis is stated explicitly (H-A0: no difference; H-B0: covariance calibrated).
2. The alternative is stated explicitly (a specific effect size).
3. The decision rule is stated explicitly (α and β levels, and the test statistic).
4. The sample size is fixed by D-9 before data collection.

If any of these is missing, acceptance criteria are **not** checkable before execution, and post-hoc interpretation risks bias.

### 7.4 Adequacy verdict — Checkability

**Checkability is achievable**, but only after D-9, D-10, D-11, and D-16 are each fixed with documented justification, and after δ, α, β are explicitly chosen. This is a precondition, not a result of this analysis.

---

## 8. Level-Specific Adequacy Summary

| Level | Track A Detectable? | Track B Power Achievable? | Checkability Achievable? | Claim Scope |
|---|---|---|---|---|
| **L1 — Synthetic** | Yes (validates tool) | Yes (validates framework) | Yes | Instrumentation validity only |
| **L2 — Recorded** | Conditional (on dataset reference) | Conditional (on 6-DOF reference) | Yes, conditional | Bounded to dataset |
| **L3 — Simulated** | Yes, conditional on noise realism | Yes, conditional on noise realism | Yes | Bounded to simulation model |
| **L4 — Physical** | Out of scope (C-01) | Out of scope (C-01) | Not applicable | N/A |

---

## 9. Open Questions Raised by This Analysis

The following questions emerge from the adequacy analysis and must be resolved before PI decisions D-1 through D-16:

| # | Question | Blocks |
|---|---|---|
| AQ-1 | What is the target effect size δ for Track A? | D-11 (position error criteria) |
| AQ-2 | What is the target effect size δ for Track B? | D-10 (NEES band) |
| AQ-3 | What are acceptable α and β levels for each track? | D-10, D-11, D-16 |
| AQ-4 | Is within-trial correlation of NEES assumed, and if so, how modeled? | D-9 (repetition minimum) |
| AQ-5 | What are the required reference accuracy, resolution, and synchronization for each level? | Dataset and engine selection |
| AQ-6 | What are the documented noise-model assumptions at Level 3? | Simulation engine selection |
| AQ-7 | How is "simulated ground truth" distinguished from "physical ground truth" in results? | Reporting discipline |

These questions are **not** D-1 to D-16. They are **preconditions** that inform D-1 to D-16.

---

## 10. Recommendations to the Protocol (v1.0)

This analysis recommends the following **non-binding** additions to `DS-EXP-01_Protocol_Draft.md` v1.0 before finalizing:

1. Add an explicit **level tag** requirement to every result record (§13 schema).
2. Add an explicit **track tag** requirement to every result table.
3. Add the **6-DOF reference requirement** for Track B as a hard filter for dataset selection.
4. Add **within-trial correlation** as a documented concern for D-9, D-10, D-16.
5. Add a **simulated ground truth disclaimer** template for Level 3 results.

These are recommendations, not edits. The protocol v1.0 is not modified by this document.

---

## 11. What This Document Does Not Do

- It does not select a simulation engine.
- It does not select a dataset.
- It does not select a VO algorithm.
- It does not fix D-1 through D-16.
- It does not modify the protocol v1.0.
- It does not authorize implementation.
- It does not claim any measurement capability as established.
- It does not claim any Track A or Track B result.

---

## 12. Status

```

DS-EXP-01_Measurement_Adequacy_Analysis.md
Version: 1.0 (Draft)
Status: DRAFT — ANALYSIS
Date: 2026-12-02

Conclusions:
Track A: Detectable at L1 and L3; conditional at L2; out of scope at L4.
Track B: Achievable at L1 and L3; conditional at L2 (needs 6-DOF reference);
out of scope at L4.
Checkability: Achievable, conditional on resolving AQ-1..AQ-7.

Non-Mixing Rules (binding):
§4.1 — No evidence mixing between levels
§4.2 — Track A and Track B are independent
§4.3 — No measurement capability claim without a named reference

Next preconditions before D-1..D-16:
AQ-1..AQ-7 must be resolved.

This document is analysis only.
It does not close DS-EXP-01.
It does not authorize implementation.
It does not modify the protocol.

```

---

**End of DS-EXP-01_Measurement_Adequacy_Analysis.md v1.0**
