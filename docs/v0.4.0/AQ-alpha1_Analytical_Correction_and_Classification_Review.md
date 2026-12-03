# AQ-α.1 — Analytical Correction and Classification Review

**Project:** DeepSpace
**Experiment:** DS-EXP-01
**Document Type:** Analytical Correction — AQ-α Findings
**Version:** 1.0
**Date:** 2026-12-02
**Status:** DRAFT — CORRECTION APPLIED
**References:**
- `DS-EXP-01_Measurement_Adequacy_Analysis.md` v1.0
- `AQ-α` analytical findings (PI-reviewed, corrections required)

**Evidence Rule:** Evidence Presence Is Not Evidence Adequacy

---

## 0. Purpose

This document corrects specific methodological issues identified in AQ-α before its findings are used as a basis for PI decisions.

**What this document does:**
- Corrects the NEES variance derivation in AQ-2.
- Removes the unjustified MER lower-bound claim in AQ-1.
- Reclassifies AQ-4 into two distinct levels.
- Corrects the status of the 10× rule in AQ-5.
- Qualifies the Track B claims in AQ-3 and AQ-6.
- Improves the reference-provenance structure in AQ-7.

**What this document does not do:**
- Does not take any PI decision.
- Does not select any tool, dataset, or algorithm.
- Does not modify Protocol v1.0.
- Does not authorize implementation.
- Does not close AQ-α.

---

## 1. AQ-1 — MER Evidence and δ for Track A

### 1.1 Correction

**Original AQ-α statement (removed):**

> The MER evidence suggests δ is at least an order of magnitude under high slip.

**Corrected statement:**

> MER provides historical evidence of substantial VO advantage under specific high-slip conditions. It does not establish a target effect size or a lower bound for δ in DS-EXP-01.

### 1.2 Reasoning

The MER results describe what happened in a specific rover, under specific terrain, with a specific VO implementation. They do not establish what δ should be in a new simulation experiment with different assumptions.

Three distinct quantities must not be conflated:

| Quantity | Meaning |
|---|---|
| **Observed MER difference** | What MER flight data shows for MER's system |
| **Expected DS-EXP-01 difference** | What a new simulation is expected to produce under its own noise model |
| **Target minimum detectable difference** | The smallest δ that DS-EXP-01 aims to be able to detect |

Only the third is δ as used in AQ-2's sample-size formula. It is a **design choice about experimental sensitivity**, not a historical observation.

### 1.3 Classification

**CONDITIONALLY RESOLVABLE** (unchanged).

**Condition:** δ is a function of conditions and of the VO algorithm. It cannot be derived from MER.

---

## 2. AQ-2 — NEES Variance and Sample Size Derivation

### 2.1 The error in AQ-α

**Original AQ-α derivation (incorrect):**

```

Under H0 (correct calibration), average NEES = 1 with variance ≈ 2×6/N = 12/N (for independent samples).
...
N ≈ (z_{1-α/2} + z_{1-β})² · (12 / δ²)

```

This conflates two distinct quantities:

- **Raw NEES:** NEES_raw = eᵀ Σ⁻¹ e, where e is the 6-DOF error vector and Σ is the 6×6 covariance matrix.
- **Normalized NEES:** NEES_norm = NEES_raw / 6.

For a correctly calibrated 6-DOF covariance:

- E[NEES_raw] = 6
- Var(NEES_raw) = 12

Therefore:

- E[NEES_norm] = 1
- Var(NEES_norm) = 12 / 36 = 1/3

### 2.2 Corrected sample-size formula

If δ denotes the deviation of the **mean normalized NEES** from 1.0, then for N independent samples:

- Var(mean NEES_norm) = (1/3) / N = 1/(3N)

Under a two-sided normal approximation, the required sample size is:

```

N ≈ (z_{1-α/2} + z_{1-β})² / (3 δ²)

```

**This replaces the incorrect `12 / δ²` factor in AQ-α.**

### 2.3 Worked example (illustrative only)

For α = 0.05 (two-sided), β = 0.20 (power 0.80):

- z_{0.975} = 1.96, z_{0.80} = 0.84
- (z_{1-α/2} + z_{1-β})² ≈ (1.96 + 0.84)² ≈ 7.84

Then:

| δ (mean NEES_norm deviation) | N (approx.) |
|---|---|
| 0.5 | ≈ 31 |
| 0.3 | ≈ 87 |
| 0.2 | ≈ 196 |
| 0.1 | ≈ 784 |

**These values are illustrative only and assume independence.** They are not targets. The actual N depends on α, β, δ, and the within-trial correlation structure (see AQ-4).

### 2.4 Additional caveat

The normal approximation above is a **first-order approximation**. It does not replace a power analysis using the actual distribution of the test statistic, especially when:

- The number of samples is small.
- The within-trial correlation is significant.
- A non-parametric test is used.

**The formula is a planning tool, not a substitute for an actual power analysis performed at implementation time.**

### 2.5 Classification

**CORRECTED — CONDITIONALLY RESOLVABLE.**

**Condition:** The formula is now correct for the case of independent samples. Under correlation, N must be inflated by an effective-sample-size factor (see AQ-4).

---

## 3. AQ-3 — α, β, and the Test Framework

### 3.1 The issue

AQ-α stated that α and β are PI decisions. This is correct but incomplete.

**The deeper issue:** "failing to reject H0" does not establish that covariance is calibrated. A non-significant result may reflect:

- Correct calibration, OR
- Insufficient statistical power to detect real miscalibration.

If the goal is to **establish** that calibration is within acceptable bounds, then a null-hypothesis significance test (NHST) framework is insufficient. The appropriate framework is:

- **Equivalence testing:** specify a priori an acceptable calibration band (e.g., NEES ∈ [0.8, 1.2]) and test whether the observed mean falls within it.
- **Acceptance bounds:** specify the maximum tolerable miscalibration, and report whether observed calibration falls within it with a stated confidence level.

### 3.2 Implication

AQ-3 must be re-specified:

- **α and β alone are not sufficient.** The framework itself (NHST vs. equivalence testing vs. acceptance bounds) is a prior decision.
- The framework choice is a **PI decision**, and it constrains what α and β mean.

### 3.3 Classification

**PI DECISION REQUIRED — now with the additional requirement to choose the framework first.**

**What this analysis contributes:**
- NHST alone cannot establish calibration; it can only fail to reject miscalibration.
- Equivalence testing or acceptance bounds are the appropriate frameworks for establishing calibration within a band.
- The framework must be chosen before α and β are set.

---

## 4. AQ-4 — Within-Trial Correlation: Two Levels

### 4.1 The issue

AQ-α presented three approaches (independence, explicit correlation model, conservative over-sampling) as if they were freely interchangeable PI choices.

They are not. There is a **methodological requirement** that is already settled, and a **method of handling** that is not.

### 4.2 Level 1 — Methodological requirement (settled)

**Requirement:** Within-trial dependence between successive NEES values must not be ignored. Treating every pose estimate as an independent observation is not admissible without justification.

**This is analytically settled.** It does not depend on the specific data or simulation.

### 4.3 Level 2 — Method of handling (deferred)

**Candidate methods:**

| Method | Description | When appropriate |
|---|---|---|
| **Estimate correlation from data** | Compute empirical autocorrelation; adjust effective N | When data is available |
| **Trial-level analysis** | Treat each trial as one observation; average within trial first | When within-trial correlation is strong |
| **Effective sample size** | N_eff = N / (1 + 2Σρ_k), computed from empirical or assumed correlation | When correlation structure is stable |
| **Declared correlation model** | AR(1), block-diagonal, etc., with parameters justified | When a model is defensible a priori |

**The choice among these is not a free PI decision.** It depends on:

- The nature of the data (which does not exist yet).
- The simulation dynamics (which are not yet defined).
- Whether a preliminary correlation study is feasible.

**It is premature to select a method before the data exists.** A preliminary correlation study may be required at implementation time.

### 4.4 Classification

**Level 1: ANALYTICALLY SETTLED.**
**Level 2: DEFERRED — requires data or a preliminary study, not a free choice now.**

---

## 5. AQ-5 — Reference Accuracy and the 10× Rule

### 5.1 The issue

AQ-α stated:

> The 10× rule is derivable from basic measurement theory.

This is incorrect. The 10× rule is a **heuristic engineering guideline**, not a derived theorem. It is widely used in practice, but it is not a consequence of measurement theory.

### 5.2 Corrected status

The 10× rule should be stated as:

> The 10× rule is a heuristic engineering guideline widely used in measurement practice. It is not a derived theorem. Its applicability to DS-EXP-01 depends on the specific effect size being measured and the acceptable rate of false conclusions.

### 5.3 Additional distinctions

AQ-α conflated several distinct concepts. They must be separated:

| Concept | Meaning | Role in DS-EXP-01 |
|---|---|---|
| **Accuracy** | How close the reference is to the true value | Must be substantially better than the effect being measured |
| **Precision** | How repeatable the reference is | Determines the noise floor |
| **Resolution** | Smallest change the reference can distinguish | Must be small enough to resolve the effect |
| **Temporal synchronization** | Alignment between reference and estimate timestamps | Must be tight enough that motion between timestamps does not exceed acceptable error |
| **Reference uncertainty** | Uncertainty in the reference itself | Must be propagated into the error computation, not ignored |

### 5.4 Track B-specific requirement

For Track B (NEES), it is not enough to require reference accuracy ≤ σ/10. The **reference uncertainty** must be incorporated into the NEES computation. If the reference has non-negligible uncertainty, the NEES denominator must account for it.

**Ignoring reference uncertainty in NEES computation would bias the test toward declaring miscalibration when the reference itself is uncertain.**

### 5.5 Temporal synchronization must be rate-linked

AQ-α stated a fixed requirement for synchronization. This is also incomplete. The synchronization requirement must be linked to **motion rate and angular rate**, not stated as a fixed time value:

- If the rover moves at speed v, and timestamp misalignment is Δt, then position error introduced by misalignment is approximately v·Δt.
- If angular rate is ω, orientation error is approximately ω·Δt.

The synchronization requirement is therefore:

> Δt must be small enough that v·Δt and ω·Δt are both negligible compared to the effect being measured.

### 5.6 Classification

**CONDITIONALLY RESOLVABLE** — with corrected dependencies:
- Reference requirements are functions of δ (AQ-1, AQ-2) **and** of reference uncertainty propagation.
- Temporal synchronization is a function of motion dynamics, not a fixed time value.
- The 10× rule is heuristic, not derived.

---

## 6. AQ-6 — Noise Model: Scope of Validity

### 6.1 The issue

AQ-α stated:

> Under a wrong noise model, this test is meaningless.

This is too strong. A test of covariance calibration under a documented noise model remains meaningful **within that model**. What it cannot claim is transfer to physical reality.

### 6.2 Corrected statement

> Covariance calibration is evaluated conditionally on the documented simulation noise model and its tested assumptions. The validity of the conclusion extends only as far as the validity of the noise model.

### 6.3 Additional clarification on empirical noise models

AQ-α suggested that "empirical noise from recorded data" is the most defensible option. This is not universally true.

**Empirical noise models are defensible when:**
- The recorded data is representative of the target conditions.
- The recording methodology is documented.
- The dataset's own limitations are known.

**Empirical noise models are not automatically more defensible when:**
- The dataset is limited in coverage.
- The recording conditions differ from the target conditions.
- The dataset is small or biased.

**The choice among noise models is a PI decision, informed by what data becomes available and what the target conditions are.**

### 6.4 Classification

**CONDITIONALLY RESOLVABLE → PI DECISION REQUIRED** — with corrected scope:
- The requirement for a documented noise model is analytically settled.
- The validity of any conclusion is conditional on the model.
- The choice among models is a PI decision, not automatically resolvable by "use empirical data."

---

## 7. AQ-7 — Reference Provenance Structure

### 7.1 The issue

AQ-α proposed a single-tag scheme (`[SIM-GT]`, `[REC-GT]`, `[SYN-GT]`, `[PHY-GT]`). This is too coarse: a tag like `[REC-GT]` does not indicate whether the recorded ground truth was obtained from motion capture, RTK, or another method, nor its accuracy.

### 7.2 Corrected scheme — provenance vs. quality

The provenance and the quality of a reference must be recorded as **separate fields**:

| Field | Purpose |
|---|---|
| **Ground-truth provenance** | Source: simulation / recorded / synthetic / physical |
| **Measurement method** | How the reference was obtained (motion capture, RTK, simulation ground truth, etc.) |
| **Reference accuracy** | Documented accuracy, with stated confidence |
| **Reference uncertainty** | Non-negligible uncertainty in the reference itself |
| **Temporal synchronization** | Alignment quality between reference and estimate timestamps |
| **Applicable limitations** | Conditions under which the reference is not valid |

### 7.3 Rule

No provenance tag is itself a guarantee of quality. A `[REC-GT]` tag is not a claim that the reference is accurate. It is a claim about the source of the reference. Quality must be documented separately.

### 7.4 Classification

**ANALYTICALLY RESOLVABLE (schema) + PI DECISION (vocabulary).**

- The requirement for provenance/quality separation is analytically settled.
- The specific field vocabulary and the rules for documenting quality are PI decisions.

---

## 8. Consolidated Classification After Corrections

| # | Question | Classification (corrected) |
|---|---|---|
| **AQ-1** | Track A δ | CONDITIONALLY RESOLVABLE — not derivable from MER |
| **AQ-2** | Track B δ, sample size | CONDITIONALLY RESOLVABLE — corrected derivation (`1/(3δ²)` not `12/δ²`) |
| **AQ-3** | α, β | PI DECISION REQUIRED — must choose framework first (NHST vs. equivalence testing) |
| **AQ-4** | Correlation | Level 1 ANALYTICALLY SETTLED; Level 2 DEFERRED (method depends on data) |
| **AQ-5** | Reference accuracy | CONDITIONALLY RESOLVABLE — 10× is heuristic, not derived; reference uncertainty must be propagated |
| **AQ-6** | Noise model | CONDITIONALLY RESOLVABLE → PI DECISION — scope of validity conditional on model; empirical data not automatically superior |
| **AQ-7** | Provenance | ANALYTICALLY RESOLVABLE (schema) + PI DECISION (vocabulary) — provenance and quality must be separate fields |

---

## 9. What AQ-α.1 Has Established

### 9.1 Established analytically (after corrections)

1. **δ cannot be derived from MER** — it is a design choice about experimental sensitivity.
2. **The sample-size formula is `N ≈ (z_{1-α/2}+z_{1-β})²/(3δ²)`** for normalized NEES, not the incorrect `12/δ²` formula.
3. **Normal approximation is first-order only** — actual power analysis is required at implementation time.
4. **Independence of within-trial samples cannot be assumed** — requirement is settled, method is deferred.
5. **The 10× rule is heuristic, not derived.**
6. **Reference uncertainty must be propagated into NEES**, not ignored.
7. **Temporal synchronization must be rate-linked**, not a fixed time value.
8. **Covariance calibration is conditional on the noise model** — not meaningless without it, but valid only within it.
9. **Empirical noise models are not automatically superior** — their value depends on data representativeness.
10. **Provenance and quality of ground truth must be recorded separately.**

### 9.2 What remains PI DECISION REQUIRED

1. **Test framework** (NHST vs. equivalence testing vs. acceptance bounds) — must be chosen before α and β (AQ-3).
2. **α and β levels** (AQ-3).
3. **Noise model class** (AQ-6).
4. **Provenance tag vocabulary** (AQ-7).

### 9.3 What remains DEFERRED

1. **Correlation handling method** (AQ-4 Level 2) — requires data or a preliminary study.
2. **Reference accuracy numbers** — require δ values (AQ-1, AQ-2).

### 9.4 What remains EMPIRICALLY BLOCKED

**None.** All remaining items are either analytically settled or require PI decisions; none require data that does not yet exist.

---

## 10. What AQ-α.1 Has Not Done

- ❌ No PI decision taken.
- ❌ No simulation engine selected.
- ❌ No dataset selected.
- ❌ No VO algorithm selected.
- ❌ No α, β, or framework adopted.
- ❌ No noise model chosen.
- ❌ No correlation model chosen.
- ❌ No δ value fixed.
- ❌ No sample size fixed.
- ❌ Protocol v1.0 not modified.
- ❌ No implementation authorized.
- ❌ No closure declared.

---

## 11. Status

```

AQ-α.1 — Analytical Correction and Classification Review
Mode: Analysis and correction only
Date: 2026-12-02

Corrections applied:
AQ-1: MER lower-bound claim removed
AQ-2: NEES variance corrected to 1/(3δ²)
AQ-3: framework requirement added
AQ-4: two-level classification (requirement vs. method)
AQ-5: 10× rule reclassified as heuristic
AQ-6: scope-of-validity qualification added
AQ-7: provenance/quality separation added

AQ-α: ANALYSIS CORRECTED — READY FOR RE-CLASSIFICATION

PI decisions:                  NOT TAKEN
Protocol v1.0:                 UNMODIFIED
Simulation engine:             NOT SELECTED
Datasets:                      NOT SELECTED
VO algorithm:                  NOT SELECTED
Implementation:                NOT AUTHORIZED

```

---

**End of AQ-α.1_Analytical_Correction_and_Classification_Review.md v1.0**
