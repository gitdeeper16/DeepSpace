# PI-β — Independent Review of AQ-α and AQ-α.1

**Project:** DeepSpace
**Experiment:** DS-EXP-01
**Document Type:** Independent Analytical Review
**Version:** 1.0
**Date:** 2026-12-02
**Status:** INDEPENDENT REVIEW — COMPLETED
**References:**
- `AQ-α` — Analytical findings (PI-reviewed, corrections required)
- `AQ-alpha1_Analytical_Correction_and_Classification_Review.md` v1.0

**Evidence Rule:** Evidence Presence Is Not Evidence Adequacy

**Mode:** Independent analytical review. No edits to existing documents. No PI decisions. No implementation.

---

## 0. Reference State

```

Documents under review:
AQ-α   — Analytical findings (PI-reviewed, corrections required)
AQ-α.1 — Analytical Correction and Classification Review (DRAFT)

File verified as present:
docs/v0.4.0/AQ-alpha1_Analytical_Correction_and_Classification_Review.md  (17,985 B)

Reference constraints:
Protocol v1.0: UNMODIFIED
Simulation engine: NOT SELECTED
Datasets: NOT SELECTED
VO algorithm: NOT SELECTED
Implementation: NOT AUTHORIZED
PI-1..PI-4: NOT DECIDED
D-1..D-16: BLOCKED

```

---

## 1. AQ-2 — Sample-Size Derivation and Normal Approximation

### 1.1 What AQ-α.1 corrected

**Original (AQ-α):**

```

N ≈ (z_{1-α/2} + z_{1-β})² · (12 / δ²)

```

**Corrected (AQ-α.1):**

```

N ≈ (z_{1-α/2} + z_{1-β})² / (3 δ²)

```

**Stated justification:** If NEES_norm = NEES_raw / 6, then E[NEES_norm] = 1 and Var(NEES_norm) = 12/36 = 1/3. For N independent samples, Var(mean) = 1/(3N).

### 1.2 Verification of the correction

**Check 1 — NEES normalization**

- NEES_raw = eᵀ Σ⁻¹ e, with e ∈ ℝ⁶ and Σ ∈ ℝ⁶ˣ⁶.
- Under H0: NEES_raw ~ χ²₆.
- E[NEES_raw] = 6, Var(NEES_raw) = 2·6 = 12.
- NEES_norm = NEES_raw / 6.
- E[NEES_norm] = 1. ✓
- Var(NEES_norm) = 12/36 = 1/3. ✓

**The normalization is correct.**

**Check 2 — Sample-size derivation**

Under H1, mean NEES_norm = 1 + δ. Test statistic T = √N · (mean − 1) / √(1/3).

- Under H0: T ~ N(0, 1).
- Rejection region: |T| > z_{1-α/2}.
- Power requirement: P(|T| > z_{1-α/2} | mean = 1 + δ) ≥ 1 − β.
- Solving: √N · δ · √3 ≥ z_{1-α/2} + z_{1-β}.
- Therefore: N ≥ (z_{1-α/2} + z_{1-β})² / (3δ²). ✓

**The corrected formula is correct.**

**Check 3 — Worked examples in AQ-α.1 §2.3**

For α = 0.05, β = 0.20: (1.96 + 0.84)² = 7.84.

Corrected formula: N ≈ 7.84 / (3δ²) ≈ 2.613 / δ².

| δ | N (AQ-α.1 claim) | N (recomputed) | Match? |
|---|---|---|---|
| 0.5 | 31 | 2.613 / 0.25 = 10.45 | ❌ **Mismatch** |
| 0.3 | 87 | 2.613 / 0.09 = 29.03 | ❌ **Mismatch** |
| 0.2 | 196 | 2.613 / 0.04 = 65.3 | ❌ **Mismatch** |
| 0.1 | 784 | 2.613 / 0.01 = 261.3 | ❌ **Mismatch** |

**Finding 1.1 — The worked examples in AQ-α.1 §2.3 are wrong by a factor of 3.**

The corrected formula gives N ≈ 2.613/δ², but AQ-α.1's numerical examples correspond to N ≈ 7.84/δ². That is the incorrect formula from AQ-α, not the corrected one.

**This is a significant inconsistency.** It does not invalidate the correction itself, but the numerical examples must not be used as planning values.

**Check 4 — Validity of the normal approximation**

The normal approximation is valid when N is large enough that the mean of N χ²₆/6 variables is approximately normal (CLT). For χ²₆, the distribution is right-skewed; normality is approached slowly.

A common rule of thumb: N ≥ 30 for moderate approximation; N ≥ 100 for reliable tail probabilities.

**AQ-α.1 correctly notes this in §2.4.** However, the note is general. It does not state the actual threshold below which the normal approximation should not be used.

**Finding 1.2 — The normal approximation caveat is qualitatively present but quantitatively unspecified.**

### 1.3 Verdict on AQ-2

| Aspect | Verdict |
|---|---|
| Formula correction (12/δ² → 1/(3δ²)) | ✅ Correct |
| Derivation steps | ✅ Correct |
| Worked examples | ❌ **Incorrect** — use the un-corrected formula |
| Normal approximation caveat | ⚠️ Present but not quantified |
| Independence assumption | ✅ Flagged (cross-ref AQ-4) |

**AQ-2 CORRECTION IS SUBSTANTIVELY CORRECT BUT THE WORKED EXAMPLES ARE INCONSISTENT WITH THE CORRECTED FORMULA.**

---

## 2. AQ-3 — Test Framework Adequacy

### 2.1 What AQ-α.1 claims

AQ-α.1 states:

> NHST alone cannot establish calibration; it can only fail to reject miscalibration. Equivalence testing or acceptance bounds are the appropriate frameworks for establishing calibration within a band. The framework must be chosen before α and β are set.

### 2.2 Is this claim correct?

Track B's question is: *"Is the declared pose covariance statistically consistent with the empirically observed pose error distribution?"*

**Interpretation A (null-hypothesis framing):** Test whether observed data is inconsistent with H0 of correct calibration. Appropriate framework: NHST. Failure to reject: cannot conclude calibration. Rejection: evidence against calibration.

**Interpretation B (equivalence framing):** Establish that calibration is within an acceptable band. Appropriate framework: Equivalence testing (TOST) or acceptance bounds. Requires specifying an acceptable band [1 − ε, 1 + ε] a priori.

**AQ-α.1 correctly identifies that these are different questions and that the framework choice is prior to α and β.**

### 2.3 Is the framework choice sufficient?

**Finding 2.1 — The framework choice is necessary but not sufficient.**

Both Track A and Track B have this same structure:
- Track A: *"Is VO better than wheel odometry?"* — a difference test.
- Track B: *"Is covariance calibrated?"* — an equivalence question by nature.

**AQ-α.1 addresses Track B but not Track A.**

**Finding 2.2 — Track A and Track B may require different frameworks, not the same framework applied uniformly.**

- Track A (position error): NHST with a specified effect size δ is appropriate, because the question is *"is there a difference?"*
- Track B (covariance): Equivalence testing with a specified acceptance band is appropriate, because the question is *"is calibration within acceptable bounds?"*

**Implication:** PI-1 (framework decision) is not one decision but two:
- PI-1A: framework for Track A.
- PI-1B: framework for Track B.

### 2.4 Verdict on AQ-3

| Aspect | Verdict |
|---|---|
| Identification that NHST is insufficient for calibration | ✅ Correct |
| Identification that equivalence/acceptance is appropriate for Track B | ✅ Correct |
| Application to Track A | ❌ **Missing** |
| Framework as one decision (PI-1) | ⚠️ **Incomplete** — should be two decisions |

---

## 3. AQ-4 — Correlation Treatment

### 3.1 What AQ-α.1 claims

**Level 1 (settled):** Within-trial dependence cannot be ignored.
**Level 2 (deferred):** The specific method depends on data; choice is deferred.

### 3.2 Is Level 1 correctly settled?

The requirement is analytically defensible. **However**, AQ-α.1 does not distinguish between two distinct kinds of dependence:

**Kind 1 — Serial correlation within a trial:** Consecutive estimates are correlated because they share trajectory context. This is the "AR(1)" concern AQ-α.1 addresses.

**Kind 2 — Nested structure across trials:** If multiple trials share conditions, estimates across trials under the same condition may also be correlated. This is a "clustered data" concern.

**AQ-α.1 addresses only Kind 1.**

**Finding 3.1 — The correlation taxonomy is incomplete. Serial correlation and clustered data are distinct problems with distinct treatments.**

- Serial correlation: AR(1), block-diagonal, effective N.
- Clustered data: hierarchical model, cluster-robust standard errors, or trial-level aggregation.

### 3.3 Is Level 2 correctly deferred?

The claim that the method depends on data and cannot be chosen now is defensible *if* the data structure is unknown. However:

- If the experiment is designed with independent trials (no clustering), the treatment reduces to serial correlation.
- If the experiment is designed with clustered trials, the treatment must handle both.

**The data structure is itself a design decision (not yet taken).**

**Finding 3.2 — The deferral is correct in the sense that method choice is premature, but the deferral hides a prior design decision about trial structure.**

### 3.4 Additional concern — Repetition granularity

AQ-α.1 refers to "trial-level analysis" and "effective sample size" but does not define:
- What a "trial" is.
- What a "repetition" is.
- How trials relate to repetitions.

**Finding 3.3 — The correlation analysis does not define the unit of analysis.**

### 3.5 Verdict on AQ-4

| Aspect | Verdict |
|---|---|
| Level 1 settled requirement | ✅ Correct but incomplete |
| Level 2 deferred method choice | ⚠️ Correct but hides a design decision |
| Correlation taxonomy | ❌ **Incomplete** — only serial correlation addressed, clustering missing |
| Unit of analysis | ❌ **Undefined** |
| Trial-level versus estimate-level | ❌ **Undefined** |

**AQ-4 IS PARTIALLY CORRECTED BUT INCOMPLETE.**

---

## 4. AQ-6 — Scope of Validity

### 4.1 What AQ-α.1 claims

> Covariance calibration is evaluated conditionally on the documented simulation noise model and its tested assumptions. The validity of the conclusion extends only as far as the validity of the noise model.

Additionally:

> Empirical noise models are not automatically more defensible than theoretical ones; their value depends on data representativeness.

### 4.2 Is the scope-of-validity claim correct?

Yes. This is the correct framing:
- **Internal calibration** — the covariance matches the simulation's noise model.
- **External validity** — the covariance would match a physical environment's noise.

Track B under Level 3 can establish internal calibration. It cannot establish external validity without Level 4 (physical validation), which is out of scope under C-01.

**The correction is correct.**

### 4.3 Is the empirical-vs-theoretical noise model claim correct?

Yes. Empirical noise models derived from limited or unrepresentative data can be less defensible than a well-justified theoretical model.

**The correction is correct.**

### 4.4 Is there a new issue?

**Finding 4.1 — The claim that Track B is "evaluated conditionally on the documented noise model" is correct, but it conceals a prior requirement: what does "documented" mean?**

A model is "documented" if:
- Its functional form is stated.
- Its parameters are stated.
- The basis for the parameters is stated (data-driven, theoretical, assumed).
- Its limitations are stated.

**AQ-α.1 does not specify what "documented" requires.**

**Finding 4.2 — The scope of validity is correctly qualified, but the documentation standard for the noise model is not specified.**

### 4.5 Verdict on AQ-6

| Aspect | Verdict |
|---|---|
| Internal vs. external validity distinction | ✅ Correct |
| Conditional framing | ✅ Correct |
| Empirical vs. theoretical noise model | ✅ Correct |
| Documentation standard for noise models | ❌ **Not specified** |

**AQ-6 IS SUBSTANTIVELY CORRECT BUT MISSING A DOCUMENTATION STANDARD.**

---

## 5. Is PI-1..PI-4 the Minimal Complete Set?

### 5.1 AQ-α.1's claim

> The four PI decisions are now the minimum set that must be resolved before D-1..D-16 can proceed.

### 5.2 Review

**PI-1 (framework):** Under review, this splits into PI-1A (Track A framework) and PI-1B (Track B framework). **Not a single decision.**

**PI-2 (α and β):** Correctly a PI decision, but its meaning depends on PI-1A and PI-1B. **Correct but derivative.**

**PI-3 (noise model class):** Correctly a PI decision, but the documentation standard (Finding 4.2) is a precondition. **Correct but needs a documentation requirement attached.**

**PI-4 (provenance vocabulary):** Correctly a PI decision. **Correct.**

### 5.3 Missing preconditions

**Missing 1 — Unit of analysis (Finding 3.3).** Before PI-4 is decided, "what is a trial, what is a repetition, what is an estimate" must be answered.

**Missing 2 — Trial structure (Finding 3.2).** Whether trials are clustered or independent affects the correlation treatment.

**Missing 3 — Noise model documentation standard (Finding 4.2).** A precondition for PI-3 to be meaningful.

**Missing 4 — Normal approximation threshold (Finding 1.2).** Technical parameter that must be specified before AQ-2's formula can be applied.

### 5.4 Verdict on PI-1..PI-4

**PI-1..PI-4 IS NOT THE MINIMAL COMPLETE SET.**

The actual preconditions before D-1..D-16 are:

| # | Precondition | Type | Blocked by |
|---|---|---|---|
| **PC-1** | Unit of analysis definition | Design decision | AQ-4 (Finding 3.3) |
| **PC-2** | Trial structure (clustered or independent) | Design decision | AQ-4 (Finding 3.2) |
| **PC-3** | Noise model documentation standard | Design decision | AQ-6 (Finding 4.2) |
| **PC-4** | Normal approximation validity threshold | Technical parameter | AQ-2 (Finding 1.2) |
| **PI-1A** | Framework for Track A | PI decision | AQ-3 |
| **PI-1B** | Framework for Track B | PI decision | AQ-3 |
| **PI-2** | α and β levels | PI decision | (depends on PI-1A, PI-1B) |
| **PI-3** | Noise model class | PI decision | (depends on PC-3) |
| **PI-4** | Provenance vocabulary | PI decision | AQ-7 |

**Four additional preconditions (PC-1..PC-4) are missing from AQ-α.1's analysis.**

---

## 6. Additional Findings

### 6.1 The worked examples error is significant

Finding 1.1 is not a minor editorial issue. It suggests that AQ-α.1's numerical examples were generated from the original (incorrect) formula and then the text was updated to reflect the corrected formula, but the examples were not regenerated.

**A PI using the AQ-α.1 examples as planning values would size the experiment 3× too large.**

### 6.2 The framework split is a real gap

Finding 2.2 is not cosmetic. Track A and Track B have different question structures. Treating them under one framework would either:
- Apply equivalence testing to Track A (non-standard), or
- Apply NHST to Track B (which AQ-α.1 itself says is insufficient).

**The two tracks require two frameworks.**

### 6.3 The correlation taxonomy is incomplete

Finding 3.1 matters because:
- Serial correlation affects within-trial effective sample size.
- Clustered data affects across-trial effective sample size.

The sample-size formula in AQ-2 (N ≈ 2.613/δ² for independent samples) is a lower bound. If clustered, N must be inflated by a cluster-size factor. If serially correlated, N must be inflated by an effective-N factor.

**The formula gives a floor, not an estimate.**

---

## 7. Status Assessment

### 7.1 What AQ-α.1 got right

- ✅ The NEES normalization and formula correction.
- ✅ The rejection of MER as a source of δ.
- ✅ The rejection of the 10× rule as derived.
- ✅ The conditional framing of Track B.
- ✅ The separation of correlation requirement from method.
- ✅ The provenance/quality separation.

### 7.2 What AQ-α.1 got wrong

- ❌ The worked examples in §2.3 (3× error).
- ❌ PI-1 as a single decision (should be PI-1A + PI-1B).
- ❌ PI-1..PI-4 as the complete precondition set (missing PC-1..PC-4).
- ❌ Correlation taxonomy incomplete (missing clustering).
- ❌ Unit of analysis undefined.
- ❌ Noise model documentation standard unspecified.
- ❌ Normal approximation threshold unspecified.

### 7.3 Classification table (after independent review)

| AQ | AQ-α.1 Classification | Independent Review Verdict |
|---|---|---|
| AQ-1 | CONDITIONALLY RESOLVABLE | ✅ Correct |
| AQ-2 | CONDITIONALLY RESOLVABLE | ⚠️ Formula correct, examples wrong |
| AQ-3 | PI DECISION REQUIRED | ⚠️ Correct but incomplete (framework splits) |
| AQ-4 | Two-level classification | ⚠️ Correct at high level, incomplete taxonomy |
| AQ-5 | CONDITIONALLY RESOLVABLE | ✅ Correct |
| AQ-6 | CONDITIONALLY RESOLVABLE → PI DECISION | ⚠️ Correct but documentation standard missing |
| AQ-7 | Schema RESOLVABLE + vocabulary PI DECISION | ✅ Correct |

---

## 8. Recommendation

**Status: AQ-α.1 IS NOT YET READY FOR PI DECISIONS.**

The corrections in AQ-α.1 are substantively correct in direction, but three issues remain:

1. **The worked examples must be regenerated** from the corrected formula (Finding 1.1).
2. **The framework decision must split** into Track A and Track B (Finding 2.2).
3. **The correlation taxonomy and unit of analysis must be completed** (Findings 3.1, 3.3).

Additionally, four preconditions are missing from the analysis (PC-1..PC-4).

**Recommended next step:** A targeted correction to AQ-α.1 (call it AQ-α.2) addressing:

- §2.3 worked examples.
- §3 framework split into PI-1A and PI-1B.
- §4 correlation taxonomy and unit of analysis.
- §6 documentation standard for noise models.
- §9 precondition list expanded to include PC-1..PC-4.

**This is not a reopening of AQ-α.** It is a targeted correction to AQ-α.1 before PI decisions are taken.

---

## 9. What This Review Has Not Done

- ❌ No documents modified.
- ❌ No PI decisions taken.
- ❌ No simulation engine selected.
- ❌ No dataset selected.
- ❌ No VO algorithm selected.
- ❌ Protocol v1.0 not modified.
- ❌ No implementation authorized.
- ❌ No closure declared.

---

## 10. Status

```

PI-β — Independent Review of AQ-α and AQ-α.1
Mode: Independent analytical review
Date: 2026-12-02

AQ-α:    ANALYTICAL REVIEW — COMPLETED
AQ-α.1:  CORRECTIONS APPLIED — DOCUMENT EXISTS
BUT NOT YET READY FOR PI DECISIONS

Findings:
F-1.1  §2.3 worked examples use the incorrect formula (3× error)
F-1.2  Normal approximation threshold unspecified
F-2.2  Framework splits into PI-1A (Track A) and PI-1B (Track B)
F-3.1  Correlation taxonomy incomplete (serial vs. clustered)
F-3.3  Unit of analysis undefined
F-4.2  Noise model documentation standard unspecified
F-5.4  PI-1..PI-4 is not the minimal complete set (missing PC-1..PC-4)

Recommended next step:
AQ-α.2 — Targeted correction to AQ-α.1

PI-1..PI-4:                     NOT DECIDED
D-1..D-16:                      BLOCKED
Protocol v1.0:                  UNMODIFIED
Simulation engine:              NOT SELECTED
Datasets:                       NOT SELECTED
VO algorithm:                   NOT SELECTED
Implementation:                 NOT AUTHORIZED

```

---

**End of PI-β_Independent_Review_of_AQ-alpha_and_AQ-alpha1.md v1.0**
