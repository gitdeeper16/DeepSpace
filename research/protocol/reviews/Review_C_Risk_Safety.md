# Review C — Risk and Safety (`R_safe`)

**Status:** Open — scope defined; boundary questions س١–س٥ to be resolved before C.1–C.9.

> **Current status (post-closure):** Review C is formally CLOSED.
> See FORMAL CLOSURE RECORD at the end of this document.
> The `Status:` line above reflects the state at review opening (v1)
> and is preserved as historical record.

**Scope:** Definition of `R_safe`, its inputs, its relation to `J_sci`, its role in H1 and H2, and the deferred items from Review B (B.3.5, B.6.5).
**Last updated:** 2026-11-30

---

## Status of this document

This document **opens** Review C. It does **not** resolve it.

What this document fixes:
- the scope of Review C,
- its boundary questions (س١–س٥),
- its substantive questions (C.1–C.9),
- the inherited constraints from Review A and Review B,
- the explicit list of what Review C does **not** decide.

What this document does **not** do:
- it does not answer س١–س٥,
- it does not answer C.1–C.9,
- it does not authorize implementation or simulation,
- it does not reopen any decision closed in Review B.

---

## Binding relationship to prior reviews

### Inherited from Review A (not reopened here)

- **A.2 / A.6:** H1 (B2−B1) and H2 (B3−B2) both use `R_safe` as a constraint. This is an **inherited obligation** that `R_safe` exists as a constraint in H1 and H2. It is **not** a decision that the form of the constraint (threshold, function, acceptance/rejection condition) is resolved. That form is resolved in Review C.
- **A.1 constraint 3 / A.7:** operational planning must not access ground-truth state.
- **A.2 / A.3:** `Sigma_hat_loc` and `Sigma_trv` are distinct and must not be merged.

### Inherited from Review B (not reopened here)

- **B.3.1:** `Sigma_loc` is a 3×3 pose covariance.
- **B.3.2:** `Sigma_loc` is a *believed* covariance — not a guarantee of true-error representation.
- **B.3.5:** use of heading uncertainty (`σθθ`) by L3 is **deferred to Review C** (and Review D). Review C is where this deferral is resolved.
- **B.6.1:** `Sigma_trv` is a scalar traversability-uncertainty field.
- **B.6.5:** whether `Sigma_trv` enters path selection is **deferred to Review C**. Review C is where this deferral is resolved.
- **B.6.6 / B.7:** anti-leakage rules are binding on Review C.

### Closure of Review B — what it implies for Review C

Review B is closed at the design level. Review C may **use** the closed Review B decisions as inputs, but may **not** reopen them. If Review C finds that a Review B decision cannot support `R_safe`, that finding is recorded as a **dependency issue**, not as grounds for silently reopening B. Reopening B requires an explicit, separate decision.

---

## Boundary questions (س١–س٥) — to be resolved first

These are **structural** questions. Their function is to fix the logical shape of Review C, not to anticipate its substantive answers. Resolving them does not imply answers to C.1–C.9.

| ID | Question | Structural function |
|---|---|---|
| **س١** | Is `R_safe` a single quantity, or a family of measures? | Fixes the conceptual structure of `R_safe` — **RESOLVED: family of measures** (see below) |
| **س٢** | Is `R_safe` defined at path level, motion level, or both? | Fixes the evaluation scope — **RESOLVED: both levels, explicitly separated** (see below) |
| **س٣** | Is `R_safe` a hard constraint, a soft penalty, or both by context? | Fixes the nature of safety in the decision — **RESOLVED: both, per measure, justified by risk nature** (see below) |
| **س٤** | Is `R_safe` independent of L3 details, or does it depend on planner specifics? | Fixes the architectural dependency boundary — **RESOLVED: independent in definition, dependent in use** (see below) |
| **س٥** | What is the relation between `R_safe` and `J_sci` when they conflict? | Fixes safety priority in conflict — **RESOLVED: safety bounds define the acceptable region; utility optimization is confined within it** (see below) |

### س١ — Resolution

**Status:** Resolved.

**Decision:** `R_safe` is a **family of safety measures**, not a single scalar quantity.

| Element | Decision |
|---|---|
| Structure of `R_safe` | Family of measures |
| Definition of individual measures | Deferred to substantive questions in Review C |
| Aggregation function | Resolved within Review C, in the appropriate methodological location, including C.8 |
| Non-compensation rules | Binding constraint on the design of the aggregation function |
| Transition to س٢ | Not yet occurred |

**Binding constraint on aggregation (non-compensation).** The aggregation function **may not permit a violation of a critical safety condition to be offset by a lower risk on another dimension.** For example, a lower rollover risk must not compensate for exceeding a critical collision limit.

This entails a three-way distinction that must be respected throughout Review C:

| Category | Property |
|---|---|
| **Independent risk measures** | Each risk type retains its own value and identity |
| **Non-compensable safety conditions** | Cannot be overridden by a better aggregate score |
| **Aggregation function** | Summarizes safety state where aggregation is appropriate, without concealing a violation of any critical condition |

**Limits of this resolution.** This resolution does **not** fix:

- the number of measures,
- their final types,
- their equations,
- their thresholds,
- their empirical computation method,
- whether a given measure is a "risk measure" or a "non-compensable safety condition".

Those are decided in C.1–C.9 (and specifically C.7 and C.8 for the risk-type taxonomy and the empirical measurement).

### س٢ — Resolution

**Status:** Resolved.

**Decision:** `R_safe` is defined at **both levels, explicitly separated**:

| Element | Decision |
|---|---|
| Motion level | `R_safe_motion` |
| Path level | `R_safe_path` |
| Structure | Two separate levels; each follows the family-of-measures structure adopted in س١ |
| Relationship between the two levels | Deferred to be resolved within Review C |
| Transition to س٣ | Not yet occurred |

**Constraint on the separation (binding).** The separation between the two levels does **not** imply any of the following:

1. that the levels are fully independent,
2. that either level is derived from the other,
3. that either level constrains the other.

All three relationships remain **open** and are to be resolved within Review C.

**Additional constraint (scope boundary with Review D).** The following are **not** adopted at this stage:

- that energy consumption is part of `R_safe_path`,
- that compute consumption is part of `R_safe_path`.

These are resources with their own separate review (Review D). **Path length** must not be conflated with **safety risk**, and **mission cost** must not be conflated with **safety**.

**What this resolution does not decide:**

- The definition of individual measures.
- The temporal evaluation units.
- The method of aggregating risks along a path.
- The relationship between the two levels.
- The acceptance/rejection conditions.

These remain for C.1–C.9.

### س٣ — Resolution

**Status:** Resolved.

**Decision:** `R_safe` combines **hard constraints** and **soft penalties**. The classification is per measure, based on the **nature of the risk** each measure represents.

| Element | Decision |
|---|---|
| Nature of `R_safe` | Combination of hard constraints and soft penalties |
| Basis of classification | The nature of each measure and the meaning of the risk it represents |
| Hard-measure identification | Within the definition of each measure in Review C |
| Soft-measure identification | Within the definition of each measure in Review C |
| Location of resolution | C.1–C.9, not a later review |
| Transition to س٤ | Not yet occurred |

**Binding constraints:**

1. A soft penalty **may not** convert a violation of a critical safety constraint into an acceptable outcome.
2. The aggregation function **may not** conceal a hard-constraint violation (per س١'s non-compensation constraint).
3. It is **not** assumed that all `R_safe_motion` measures are hard, nor that all `R_safe_path` measures are soft. Classification is **not** determined by level.
4. **No specific measure is fixed at this stage**, nor its threshold, nor its violation conditions.

**Complementarity with س١ (interpretive clarification).** The constraint in س١ and the constraint in س٣ are **complementary, not redundant**:

- **س١** prohibits the aggregation function from **concealing** a critical constraint violation.
- **س٣** prohibits the classification of a soft penalty, or its use, from **making** a critical-condition violation acceptable.

The first governs **aggregation**; the second governs the **relation between risk classification and acceptability**.

**Additional binding constraint on justification.** Classification of a measure as a hard constraint or a soft penalty is **not sufficient on its own**. The classification must be **justified by the nature of the risk**, not by computational convenience or by suitability of results. A measure may not be classified as soft simply because treating it as hard would be inconvenient, nor as hard simply because it is easier to compute.

**What this resolution does not decide:**

- The classification of any individual measure.
- The thresholds or violation conditions of any measure.
- The acceptance/rejection rules.
- The aggregation function.

These remain for C.1–C.9.

### س٤ — Resolution

**Status:** Resolved.

**Decision:** `R_safe` is **independent in definition** and **dependent in use**.

| Element | Decision |
|---|---|
| Independence of `R_safe` | Independent in definition |
| Relation to L3 | Dependent in use |
| Measure types and structure | Defined without assuming L3 details |
| Measure thresholds and violation conditions | Fixed within the safety definition, not from L3 implementation details |
| Aggregation function | Defined within Review C |
| Consumption of `R_safe` in decisions | Depends on L3 interfaces and responsibilities |

**Refinement of the boundary (binding).** There is a difference between **defining** a safety condition and **applying** it:

- A collision-risk threshold can be defined **without** knowledge of the planning algorithm.
- Determining **when** and **how** L3 checks that condition, and **what decision** it takes upon violation, belongs to **use**, not to definition.
- Similarly, specifying that `R_safe_path` measures path risks does **not** mean that L3's use of it in path selection is resolved; that is tied to C.4.

**Binding constraints:**

1. No measure is defined under the assumption that L3 has access to ground truth.
2. The validity of the `R_safe` definition does not depend on any particular planning algorithm.
3. Independence of definition does **not** imply that the measures' use or check timing is independent of L3.
4. This resolution does **not** authorize L3 design or modification.
5. If a dependency emerges that cannot be resolved without L3 details, it is recorded as a **deferred dependency issue**, not silently resolved.

**What this resolution does not decide:**

- The interfaces through which `R_safe` measures are consumed.
- The timing of checks.
- L3's behavior upon violation.
- The role of each measure in path or motion selection.

These remain for C.1–C.9 (and, where applicable, Review D and any dedicated L3 review).

### س٥ — Resolution

**Status:** Resolved.

**Decision:** `R_safe` is a **safety constraint**; scientific optimization occurs **only within the safe region**.

| Element | Decision |
|---|---|
| Core relation | Safety constraints define the acceptable region |
| Outside the safe region | Selection is rejected, regardless of `J_sci` |
| Inside the safe region | `J_sci` is optimized |
| Safety/utility trade-off | Prohibited for hard-constraint violations |
| Soft penalties | May affect selection inside the safe region, but their mode of influence is **not fixed** |
| Safe-region definition | Components and conditions defined across C.1–C.7; C.7 clarifies the definition of safety and risk types within the overall picture |
| Empirical verification of the safe region | C.8 |

**Clarification on safe-region definition (interpretive).** The safe region is **not** created by C.7 alone. Its **components and conditions** are determined across C.1–C.7; C.7 clarifies the definition of safety and risk types within the overall picture, and C.8 fixes the empirical verification procedure.

**Refinement of the soft-penalty clause (binding).** It must **not** be assumed that all soft penalties in `R_safe` are directly subtracted from `J_sci`. The existence of a soft risk measure is **not** equivalent to a decision to incorporate it into the scientific-utility function. The mode of use of each penalty requires explicit definition in Review C. Some measures may serve as **information for evaluating selection** without becoming a direct arithmetic deduction.

**Separation between aggregation and penalty-use (interpretive clarification).** Two distinct operations must not be conflated:

- **Aggregation**: how `R_safe` measures are summarized within `R_safe` itself, without concealing critical violations (governed by س١).
- **Penalty-use**: how a soft risk measure is used when evaluating alternatives scientifically — whether it directly affects `J_sci` or operates differently (governed by س٥'s refinement).

Adopting one does **not** implicitly resolve the other.

**Binding constraints:**

1. A high scientific utility **may not** compensate for a critical safety-condition violation.
2. Hard constraints and soft penalties **may not** be merged into a single weight that permits compensation.
3. It is **not** assumed that every soft penalty is directly deducted from `J_sci`.
4. The scientific-utility review **does not** redefine the safe region; its role is to define utility and optimize it **within the safety conditions**.

**What this resolution does not decide:**

- The measures that define the safe region.
- Their numerical bounds.
- How soft penalties influence selection within the safe region.
- The decision mechanism when multiple acceptable alternatives exist.

These remain for C.1–C.9 (and, where applicable, the scientific-utility review and Review D).

### Ordering decision — C.7 precedes C.1

**Status:** Decided.

**Decision:** The safety definition in **C.7** shall precede the specification of the `R_safe` measure family in **C.1**. No definitive measure list shall be established before the relevant safety concepts and risk categories are defined. Following C.7, C.1 shall derive and classify the required measures according to the nature of the risks they represent.

**Reasoning order (binding).** The intended sequence is:

1. Define the meaning of safety and the risk categories in scope.
2. Identify the safety conditions that may not be violated, and the risks that can be handled as soft penalties.
3. Derive `R_safe_motion` and `R_safe_path` measures from those definitions.
4. Justify each measure's classification by the nature of the risk.
5. Establish inter-measure relations without presupposing independence or dependency.

**Scope constraints (binding):**

- This ordering decision does **not** merge C.1 and C.7; both remain distinct substantive questions.
- This ordering decision does **not** bypass C.1; it defers C.1's measure list until C.7 provides the conceptual basis.
- This ordering decision does **not** authorize C.7 to fix equations, thresholds, or the aggregation function; those remain within their assigned scope (C.1–C.9, including C.8).
- This ordering decision does **not** reopen س١–س٥.

### C.7 — Structural decision on the definition of safety

**Status:** Structural form decided; substantive content (risk list, acceptance conditions, mapping) remains open work within C.7.

**Decision:** Safety is defined through an **explicit set of in-scope risk categories** and **corresponding safety acceptance conditions**, with an **explicit relationship** between them.

| Element | Function |
|---|---|
| **Risk categories** | What safety protects against |
| **Safety acceptance conditions** | Conditions that must hold for an operation or alternative to be classified as acceptable from a safety standpoint |
| **Risk-to-condition mapping** | The explicit justification linking each acceptance condition to the risk(s) it controls |

**Binding constraints on the mapping:**

1. **Every acceptance condition must have an explicit justification** linking it to a specific risk or risks.
2. **Every in-scope risk must have declared treatment** — no in-scope risk may be left without an explicit treatment.
3. The existence of a risk does **not** by itself imply it is a hard constraint; its classification follows the nature of the risk (per س٣).
4. Independence of risk categories is **not** assumed; categories may be interrelated or interacting.
5. **No final risk list is fixed at this stage**, nor final acceptance conditions.
6. **No numerical thresholds, measurement equations, or aggregation mechanism** are fixed at this stage.
7. **No decision on how or when L3 consumes these conditions** is made here.

**Reference formulation (binding):**

> Safety in DeepSpace is defined through an explicit set of in-scope risk categories and corresponding safety acceptance conditions. Each acceptance condition must be traceably justified by the risk or risks it is intended to control. The relationship between risk categories and acceptance conditions must be explicit, while their numerical thresholds, measurement equations, aggregation, and operational use remain subject to their assigned review items.

**Example risk categories (illustrative, not final):** collision, rollover, excessive slope, localization loss, mission-related safety failure.

**What this decision does not fix:**

- The final list of risk categories.
- The final list of safety acceptance conditions.
- The detailed risk-to-condition mapping.
- Thresholds, equations, aggregation.
- Operational use by L3.

These remain open work within C.7 and its assigned downstream items (C.1, C.8, and any dedicated L3 review).

### C.7 — Procedural decision on building the risk-category list

**Status:** Decided.

**Decision:** The risk-category list is built starting from **fundamental risks**, then extended only where the system's scope justifies it.

**Meaning of "fundamental" (binding).** A risk is **fundamental** if it represents a **basic threat to the safe autonomous navigation of a lunar surface rover**, irrespective of which experimental scenario happens to reveal it. "Fundamental" does **not** mean:

- that the risk must appear in all scenarios,
- that the risk must currently be measurable,
- that the risk must already have a defined metric.

**Reasoning order (binding):**

1. Identify a small set of fundamental risks that cannot be overlooked in a lunar surface rover navigation system.
2. Justify each risk's inclusion by its effect on rover safety or its ability to continue moving safely.
3. Later examine whether additional risks merit inclusion.
4. **Do not add a risk merely because an S0–S5 scenario can generate it.**
5. **Do not exclude a risk merely because measuring or modeling it is currently difficult**; record measurement difficulty as a separate matter.

**Scope constraints (binding):**

- No final risk list is fixed by this decision.
- No acceptance conditions or Hard/Soft classification are fixed here.
- No mapping of risks to experimental scenarios is made here.
- No metrics, equations, or thresholds are fixed here.

**Purpose.** Fundamental risks serve as a **conceptual starting point**, while the list remains extensible under declared justifications — not under suitability of experimental results.

### C.7 — Fundamental risk categories: initial list

**Status:** Initial list decided; boundary examination remains open.

**Decision:** Five risk categories are included as the initial set of fundamental risks, with one scope restriction and four deferred candidates.

| Risk category | Decision | Note |
|---|---|---|
| **Collision risk** | Included | Direct threat to rover safety |
| **Rollover risk** | Included | Loss of stability and overturning |
| **Excessive slope risk** | Included | Loss of control on slopes |
| **Localization-loss risk** | Included | Loss of ability to determine position to a degree permitting safe navigation |
| **Mission-related safety failure** | Included **with restriction** | Restricted to cases that actually threaten safety (see below) |

**Restriction on Mission-related safety failure (binding).** This category is broader than the other four and must **not** become a general category absorbing every mission failure. It is restricted to cases such as:

- resource depletion that prevents safe return,
- loss of ability to perform a necessary action to recover the rover or place it in a safe state,
- failure of a vital function leading to an unsafe state.

Non-achievement of a scientific objective, or mission delay, is **not** by itself a safety-related failure.

**Deferred candidates (recorded, not excluded):**

| Candidate | Current status |
|---|---|
| Thermal risk | Deferred for later examination |
| Power-loss risk | Deferred for later examination |
| Communication-loss risk | Deferred for later examination |
| Dust/contamination risk | Deferred for later examination |

**Constraint on deferral.** These are **not** excluded because of measurement or modeling difficulty. Inclusion is deferred until it is determined whether each represents a **direct risk** within the navigation-safety scope, or is a **source or mechanism** leading to one of the five fundamental risks.

**Three-way distinction (binding).** The following three must remain distinct:

| Concept | Example |
|---|---|
| **Risk category** | Collision risk |
| **Risk source or mechanism** | Dust, power loss |
| **Consequence** | Loss of motion, overturning, inability to return safely |

Power loss, for example, may in one context be a standing risk in itself, and in another be a **mechanism** leading to Mission-related safety failure. **This classification is not fixed in advance.**

**Additional binding constraints:**

1. Independence of the five risks is **not** assumed; their causal relations are not fixed here.
2. This list is **not** mapped to S0–S5 scenarios.

**What remains open:**

- The boundary of each of the five risks.
- The overlap between Excessive slope and Rollover.
- The overlap between Localization-loss and the other risks.
- Acceptance conditions.
- Hard/Soft classification.
- Metrics, equations, thresholds.

### C.7 — Boundary examination: Excessive slope ↔ Rollover

**Status:** Resolved.

**Decision:** Excessive slope risk and Rollover risk are **distinct categories**, with a **possible but non-deterministic** causal relation.

| Dimension | Excessive slope risk | Rollover risk |
|---|---|---|
| Core risk | Loss of ability to move safely on a slope | Loss of stability and overturning |
| Likely consequence | Slipping, getting stuck, loss of ability to advance | Rover overturning |
| Influencing factors | Slope angle, traction, motion capability | Tilt angle, rover heading, center of mass, stability |
| Relation | May contribute to rollover | May occur without exceeding the permissible slope limit |

**Nature of the relation (binding):**

- Excessive slope **may** contribute causally to rollover under specific conditions.
- Excessive slope **does not necessarily** cause rollover.
- Rollover **may occur without** an excessive-slope condition, due to rover pose, mass distribution, or stability conditions.
- The two risks **may co-occur**, but each retains its own definition and safety significance.

The relation is **neither equivalence nor a one-way dependence** making one a mere mechanism of the other.

**Reference formulation (binding):**

> Excessive slope risk and rollover risk are distinct safety-risk categories. Excessive slope may contribute causally to rollover under specific conditions, but it does not necessarily cause rollover. Conversely, rollover may occur without an excessive-slope condition. The two risks may therefore co-occur while retaining separate definitions and safety significance.

**Binding constraints:**

1. The two categories are kept separate.
2. Excessive slope is **not** treated as a mere source or mechanism for Rollover.
3. It is **not** assumed that every excessive slope leads to rollover.
4. It is **not** assumed that rollover requires an excessive slope.
5. Acceptance conditions and metrics are **not** merged automatically between the two.
6. Equations, thresholds, and measurement mechanisms are **not** fixed here.

### C.7 — Boundary examination: Localization-loss ↔ other risks

**Status:** Resolved.

**Decision:** Localization-loss is an **independent risk category** and a **potential causal contributor** to the other risks, but it is **not a necessary precondition** for any of them, and its occurrence does **not necessarily** produce them.

### Three distinct dimensions (binding)

1. **Independent risk:** the system may lose the ability to navigate safely due to localization degradation, even without collision or rollover.
2. **Potential causal contributor:** localization degradation may contribute to the emergence of other risks.
3. **Not a necessary condition:** none of the other risks necessarily requires Localization-loss to occur.

### Causal relations (resolved now, revisable in C.8 without silent change to definitions)

| Relation | Decision |
|---|---|
| Localization-loss → Collision | Possible causal contribution, not necessary |
| Localization-loss → Rollover | Possible causal contribution, not necessary |
| Localization-loss → Excessive slope | Possible causal contribution, not necessary |
| Localization-loss → Mission-related safety failure | Possible causal contribution, not necessary |

In all cases: the other risk can occur without Localization-loss, and Localization-loss can occur without producing any of those risks.

### Review B constraint (binding)

The distinction from Review B must be preserved:

| Quantity | Availability |
|---|---|
| `e(t)` — actual localization error | Evaluation only |
| `Sigma_hat_loc(t)` — estimated localization uncertainty | Operational system |

Consequently:

1. The system does **not** use `e(t)` for operational decisions.
2. Elevated `Sigma_hat_loc` does **not** by itself establish that actual Localization-loss has occurred.
3. Low `Sigma_hat_loc` does **not** by itself establish that localization is sound.
4. The definition and testing must allow **Overconfidence** cases to be detected.

### Reference formulation (binding)

> Localization-loss is an independent safety-risk category and a potential causal contributor to collision, rollover, excessive-slope, and mission-related safety failures. It is not a necessary precondition for any of these risks, nor does its occurrence necessarily produce them. Its assessment must preserve the distinction between actual localization error, which is available for evaluation only, and estimated localization uncertainty, which is available to the operational system.

### What remains open

- The precise operational definition of Localization-loss.
- Its associated acceptance conditions.
- How to detect Overconfidence cases.
- Equations and thresholds.
- How the causal relations are empirically verified.

### C.7 — Structural closure

**Status:** Structurally closed. Substantive content (acceptance conditions, thresholds, operational definitions) remains open work for later items.

**Decision:** Boundary examination of the five fundamental risks is complete. The five risks remain distinct with the causal relations recorded in v13–v14. No further pairwise examinations are added at this stage.

**Reason for deferring acceptance conditions (binding clarification).** The deferral of acceptance conditions to a later item is a **methodological ordering**, not a claim that acceptance conditions cannot be defined conceptually before C.1. Acceptance conditions may have their meaning and justification defined at the conceptual level without fixing their measurement. The ordering exists to prevent **fixing conditions that are not measurable or not consistent with the final measures**.

**What C.7 structural closure establishes:**

- A stable classification of risks from which measures can be derived (C.1).
- The five fundamental risks with their boundary resolutions (v12–v14).
- The three-way distinction: risk category / risk source or mechanism / consequence.

**What C.7 structural closure does not establish:**

- That the definition of safety is complete.
- That acceptance conditions are resolved.
- That measures are defined (C.1).
- That thresholds, equations, or aggregation are fixed (C.8).
- That any L3 use is decided.

### C.1 — Binding constraints inherited from C.7

The following constraints are binding on C.1 (derivation of safety measures):

1. **Not one measure per risk (binding).** The derivation of measures must not assume that each risk has exactly one measure. The adopted `R_safe` structure is a **family of measures**. A single risk may require more than one measure, and a single measure may be associated with more than one risk if this is **physically justified**.

2. **Four-way distinction preserved (binding).** C.1 must maintain the distinction between:

| Concept | Example |
|---|---|
| **The risk itself** | Collision risk |
| **The risk source or mechanism** | Dust, power loss |
| **The consequence** | Loss of motion, overturning, inability to return safely |
| **The measure that detects the risk or one of its manifestations** | (to be defined in C.1) |

A measure is not the risk; a risk is not its source; a source is not its consequence. Conflating these in C.1 would produce measures that silently redefine the risks resolved in C.7.

3. **Classification by risk nature (binding, per س٣).** Each measure's classification as hard constraint or soft penalty is justified by the nature of the risk it addresses, not by computational convenience or result-suitability.

4. **No premature thresholds (binding).** C.1 defines measure structures and classifications; thresholds and equations belong to C.8.

5. **No reopening of C.7 risk definitions (binding).** C.1 derives measures **from** the C.7 risk categories. It does not redefine them. If a measure cannot be derived without changing a risk definition, this is recorded as a **deferred dependency issue**, not silently resolved.

### C.1 — Procedural decision on building the measure list

**Status:** Decided.

**Decision:** The `R_safe` family is built according to **three possible patterns**, without presupposing the existence of any of them.

| Pattern | Meaning |
|---|---|
| **Risk-specific measures** | A measure serving a specific risk |
| **Multiple measures per risk** | Several measures serving the same risk, when one measure does not suffice to represent it |
| **Shared measures** | A measure serving more than one risk, **if** a physical relation between what it measures and those risks is established |

**Constraint on shared measures (binding).** Shared measures are **not** presupposed to exist. A shared measure is **not** forced merely because it seems suitable for more than one risk. Sharing is permitted **only when** a clear physical justification exists. Risk-specific measures are preserved where the nature of the risk requires it.

**Classification record (binding).** For each proposed measure, the following must be documented:

| Field | Required |
|---|---|
| Measure identity | Name and meaning |
| Risk association | The risk or risks it serves |
| Safety level | `R_safe_motion` / `R_safe_path` / both |
| Classification | Hard constraint / Soft penalty |
| Physical justification | Why this measure represents an aspect of the risk |
| Relationships | Relation to other measures, if any |

**Binding constraint on classification.** Hard/Soft classification is **not** accepted on the basis of computational ease or result improvement; it follows the nature of the risk, as required by س٣.

**Additional binding constraint.** A measure shared between two risks does **not** imply merging the two risks, nor does it imply that satisfying the acceptance condition for one establishes the other.

**Limits of this decision.** This decision adopts (د) as the **rule for building** the measure list. It does **not** adopt any specific measure, and does **not** fix that "safe distance" or "slope angle" or any other candidate will be in the final list. Those are examples for examination, not decisions. No thresholds, equations, or aggregation in this step.

### C.1 — Candidate screening (preliminary)

**Status:** Preliminary screening only. Not a final adoption of the measure family. Not a Hard/Soft classification.

| # | Candidate | Screening decision | Note |
|---|---|---|---|
| 1 | Safe distance | Additional examination required | Distance alone does not represent collision risk fully; geometric distance, stopping distance, and obstacle-avoidance capability must be distinguished |
| 2 | Slope angle | Preliminary adoption | Suitable for Excessive slope; its use as a Rollover measure is **not** adopted automatically |
| 3 | Stability margin | Preliminary adoption | Independent measure for Rollover; precise physical definition remains to be established |
| 4 | Localization uncertainty | Additional examination required | `Sigma_hat_loc` is an important operational quantity, but does not by itself establish Localization-loss; being a believed covariance is **not** sufficient to classify it as a Soft penalty |
| 5 | Localization error `e(t)` | **Rejected** as an operational measure | Conflicts with the separation adopted in Review B; remains available for evaluation only |
| 6 | Mission resource margin | Preliminary adoption | Serves cases of inability to return safely due to resources; the required resources and their estimation must be defined |
| 7 | Traversability uncertainty | Additional examination required | `Sigma_trv` represents uncertainty in traversability estimation, not a direct risk in itself |

**Three binding clarifications recorded:**

**(1) Safe distance is not equivalent to Collision risk in full.** The distance to an obstacle may be large while rover speed or delayed response makes avoidance impossible. Conversely, the distance may be small without imminent collision if the rover is stopped or moving safely. The geometric distance alone is **not** adopted as the final measure, and whether stopping distance is an independent measure or part of another formulation is **not** decided at this stage.

**(2) Localization uncertainty is not Localization-loss.** `Sigma_hat_loc` is an operational uncertainty estimate; `e(t)` is actual error and does not enter operational decisions; Overconfidence cases are possible (`Sigma_hat_loc` low while actual error is high). Defining Localization-loss as merely exceeding a threshold on `Sigma_hat_loc` is **not** accepted. A **separation between an operational safety measure and a verification mechanism** (whether the system remains capable of safe navigation) is required. This separation is **not** resolved at this stage.

**(3) `Sigma_trv` is not necessarily a Soft penalty.** Being information about terrain-estimation quality does **not** determine classification. The question is whether it is used to measure a safety risk, or to characterize uncertainty in the information on which risk estimation depends. `Sigma_trv` is **not** included in `R_safe` merely because it is available, and is **not** excluded before examining its relation to path risks.

**Status summary:**

| Category | Count | Items |
|---|---|---|
| Preliminary adoption | 3 | Slope angle, Stability margin, Mission resource margin |
| Rejected | 1 | Localization error `e(t)` as operational measure |
| Additional examination | 3 | Safe distance, Localization uncertainty, Traversability uncertainty |

These are **screening decisions**, not final adoption of the measure family or Hard/Soft classification.

### C.1 — Candidate 1 resolved: Collision Avoidance Capability

**Status:** Preliminary adoption of the measure concept; mathematical formulation and acceptance conditions deferred to C.8.

**Terminological decision.** The measure is named **Collision Avoidance Capability**, not "Safe distance". The name reflects that distance alone does not determine collision risk; the measure captures the rover's ability, in its current motion and environmental state, to avoid collision with known obstacles within the evaluation scope.

**Components (four, adopted as examination elements, not as four independent measures):**

| Component | Function |
|---|---|
| Obstacle distance | Geometric available distance |
| Current velocity | Motion state affecting avoidance possibility |
| Stopping distance | Distance required to stop under the motion/braking model |
| Maneuverability | Available capability to change path and avoid the obstacle |

**Binding constraint on component dependence.** These components are **not necessarily physically independent**. Stopping distance is derived from velocity and braking capability; maneuverability depends on motion constraints and environment. The **dependency relations** between components are recorded rather than treating them as four independent measures.

**Aggregation decision (binding).**

- **Compensatory aggregation (e.g., weighted sum) is rejected.** Increased distance must not compensate for inability to stop; maneuverability must not conceal an unavoidable collision path.
- **AND logic in its final form is not fixed now.** It must first be determined whether the four components are independent acceptance conditions or whether some are **derived inputs** to a higher-level condition.

**Four-way distinction (binding, prevents level confusion at C.8):**

| Concept | Examples |
|---|---|
| **Inputs** | Velocity, distance, braking characteristics, maneuver constraints |
| **Derived quantities** | Stopping distance |
| **Safety assessment** | Whether an actual collision-avoidance capability exists |
| **Acceptance conditions** | Fixed later in C.8 |

**Scope constraints (binding):**

- The measure is associated primarily with `R_safe_motion`; its inclusion in `R_safe_path` is **not** adopted automatically and requires path-level examination.
- The following are **not** fixed now: braking/acceleration model; stopping-distance computation; set of feasible maneuvers; handling of unobserved or moving obstacles; thresholds and equations; whether the final measure is a single composite condition or several independent conditions.
- **Hard/Soft classification remains open** until the measure's definition and the nature of the safety condition it represents are complete.

**What this resolution establishes:** the conceptual adoption of Collision Avoidance Capability as a safety measure, with the four components as examination elements and the rejection of compensatory aggregation.

**What it does not establish:** the final mathematical form, the acceptance conditions, the Hard/Soft classification, or path-level inclusion.

### C.1 — Candidate 4 resolved: Localization Reliability Indicators (LRI)

**Status:** Preliminary adoption as a multi-component operational measure; numerical definitions, data sources, normalization, aggregation, and acceptance conditions deferred to C.8.

**Naming decision (binding).** The measure is named **Localization Reliability Indicators (LRI)**, not "Localization-loss Measure". Operational indicators do **not** by themselves establish that localization loss has occurred. LRI describes the available operational evidence about the reliability of the localization process; it does **not** assert the correctness of the actual position.

**Functional combination of (ج) and (د).** LRI is a **multi-component operational measure**, and it is kept **functionally separate** from an **independent verification mechanism** that later tests how well LRI expresses actual Localization-loss risk.

**Components (conceptual adoption):**

| Component | What it describes | Status |
|---|---|---|
| `Sigma_hat_loc` | System's estimated uncertainty | Adopted as component |
| Observation consistency | Consistency of observations with pose estimates | Adopted as concept |
| Observation quality | Quality of available observations | Adopted as concept |
| Matching quality | Quality of matching between observations and reference representation | Adopted as concept, conditional on availability |
| Update continuity | Regularity and continuity of estimator updates | Adopted as concept |

**Constraint on device-independence (binding).** The components are **functional indicators realizable by different means**, not requirements for specific sensors. No assumption is made that every system uses a camera or feature matching.

**Separation that must remain binding:**

| Path | Quantity | Role |
|---|---|---|
| **Operational path** | LRI | Available to the system; characterizes localization state operationally through system interfaces |
| **Verification / evaluation path** | `e(t)` | Used later to test whether operational indicators actually detect localization degradation |

- **No flow from `e(t)` to LRI or to operational decisions.**
- LRI may show an apparently reliable state while later evaluation reveals **Overconfidence**. This case is **not** to be hidden or "corrected" by introducing `e(t)` into the system; it is one of the cases the test **must be able to detect**.

**What is fixed now (conceptual level):**

- LRI as a multi-indicator operational measure.
- The five components conceptually, subject to realizability across different estimator families.
- The separation between operational indicators and independent verification mechanism.
- The prohibition on automatic equivalence between LRI high/low and Localization-loss occurrence/absence.

**What is deferred to C.8:**

- Numerical definition of each indicator.
- Specific data sources for each indicator.
- Normalization and aggregation of indicators.
- Rules for handling absence of a particular indicator.
- Acceptance conditions and thresholds.
- Tests of LRI's ability to detect Overconfidence.

**What remains open:**

- The definition of Localization-loss itself.
- Its acceptance conditions.
- Whether LRI is classified within `R_safe_motion`, `R_safe_path`, or both.
- Hard/Soft classification of LRI.

**Binding constraint.** LRI is **not** equated automatically with Localization-loss: elevated LRI does not prove sound localization, and reduced LRI does not prove localization loss. The five indicators are **not** assumed available in every estimator, nor assumed to carry equal importance.

### C.1 — Candidate 7 resolved: `Sigma_trv` as Uncertainty Modifier

**Status:** Conceptual adoption as a potential modifier of other safety measures; not an independent measure in `R_safe`. Influence mechanism deferred to C.8.

**Decision.** `Sigma_trv` is **not** a physical risk in itself and is **not** included as an independent measure in the `R_safe` family. Its potential function is to affect the **reliability** of measures that depend on terrain information, or the **uncertainty estimate** associated with them.

**Preservation of the Review B separation (binding):**

| Quantity | Meaning |
|---|---|
| `T_hat` | Estimated terrain traversability |
| `Sigma_trv` | Uncertainty in that estimate |
| Physical risk | Slip, rollover, collision |

These remain distinct.

**Illustrative relations (not all adopted):**

- Estimated slope angle may be less reliable when terrain data is uncertain.
- Estimated stability margin may be affected by uncertainty in surface properties.
- Path evaluation may be affected by uncertainty in cell traversability.

These are **relations deserving examination**, not a blanket adoption of relations.

**Influence mechanism — deferred to C.8.** The following conceptual possibilities are distinguished but **none is adopted now:**

| Mechanism | Meaning | Status |
|---|---|---|
| Discounting | Reducing the value of another measure | Not adopted |
| Uncertainty propagation | Transferring uncertainty to the affected measure's estimate | Not adopted |
| Weighting | Using uncertainty as a weight in measure combination | Not adopted |

**Weighting is not adopted now** because it may permit illegitimate compensation between safety conditions, conflicting with the non-compensation constraint of س١. In particular, `Sigma_trv` must **not** make a risky estimate appear safe by a weighting or aggregation operation.

**Binding constraints:**

1. `Sigma_trv` is **not** treated as an independent risk.
2. `Sigma_trv` is **not** included as an independent measure in `R_safe` under this decision.
3. It is **not** assumed that `Sigma_trv` affects all safety measures.
4. Every relation between `Sigma_trv` and another measure must be **physically justified**.
5. No compensatory influence that conceals a critical safety-constraint violation is permitted.
6. `T_GT` remains confined to evaluation and does **not** enter operational modification.
7. Details of the influence mechanism are deferred to C.8.

**Status of C.1 candidates after this decision:**

| Candidate | Status |
|---|---|
| Collision Avoidance Capability | Preliminary conceptual adoption |
| Slope angle | Preliminary adoption for Excessive slope |
| Stability margin | Preliminary adoption for Rollover |
| LRI | Preliminary conceptual adoption |
| `e(t)` | Rejected as operational measure |
| Mission resource margin | Preliminary adoption |
| `Sigma_trv` | Potential modifier; not an independent measure in `R_safe` |

### C.1 — Procedural decision: measure–risk mapping

**Status:** Decided.

**Decision:** The relation examination proceeds by **mapping each measure against the risks it serves** (option ب), with a **binding constraint** that this mapping does **not** substitute for recording direct measure–measure relations when a derivation or physical dependency exists between them.

**Two distinct questions (binding).** The following must not be merged:

| Question | Focus |
|---|---|
| **Risk–Measure Mapping** | Which measure serves which risk? Does it cover the risk's necessary aspects? |
| **Measure–Measure Relationship** | Are measures independent, interrelated, or one derived from another? |

The first is the focus of C.1 now. The second is **recorded when it emerges** from the first, without performing 15 formal pairwise comparisons.

**Adopted examination fields (per measure):**

| Field | Question |
|---|---|
| Primary risk | Which risk does it primarily serve? |
| Secondary risks | Does it serve other risks with physical justification? |
| Coverage | Which aspect of the risk does it measure? |
| Gaps | Which aspects of the risk does it not cover? |
| Relationship | Is there a derivation or dependency relation with another measure? |
| Independence | Does it retain its meaning if the other measure is absent? |

**Binding constraint on overlap.** The existence of two measures serving the same risk does **not** imply they are overlapping or substitutable. For example, `Slope angle` and `Stability margin` may both relate to rollover risk, but this does **not** establish that one substitutes for the other; the examination must determine whether each captures a **physically different aspect**.

**Binding constraint on secondary risks.** A measure is **not** added to a secondary risk merely because of statistical or spatial correlation; a **physical justification** is required.

**Scope.** The examination begins with **Collision Avoidance Capability** and proceeds through the five risks one by one before moving to the next measure.

### C.1 — Measure–risk mapping: Collision Avoidance Capability

**Status:** Mapped (with one scope correction on Excessive slope).

**Distinction applied (binding).** The mapping distinguishes:

- **Collision avoidance** — avoiding collision with an obstacle or body.
- **Hazard avoidance** — choosing a path that avoids a hazard area (e.g., steep slope).

These may overlap in some environments but are **not the same function**. If the rover avoids a steep slope, this does **not** mean Collision Avoidance Capability measured the slope risk; the appropriate measure for that remains `Slope angle`.

**Mapping result:**

| Risk | Decision | Justification |
|---|---|---|
| **Collision** | **Primary** | The risk the measure is designed to evaluate directly |
| **Rollover** | **Secondary, limited** | Only when collision with a specific edge or obstacle is a physically plausible mechanism for rollover |
| **Excessive slope** | **Not included at this stage** | Avoiding a steep slope is a path choice to avoid slope risk, not collision-avoidance capability per se |
| **Localization-loss** | **No relation** | No direct measurement relation or sufficient physical justification |
| **Mission-related safety failure** | **No direct relation** | The indirect relation to mission completion or return should **not** be converted into a measurement relation |

**Relation to Stability margin (recorded, per the procedural decision v21).**

- `Collision Avoidance Capability` serves Rollover by **edge/obstacle collision avoidance**.
- `Stability margin` serves Rollover by **evaluating rover stability** in its motion and environmental state.

**No absolute physical independence is asserted between the two measures.** What is recorded is only the **absence of a known direct derivation relation** in the current definitions. If such a relation emerges, it is recorded as a dependency issue, not silently resolved.

**Note on Excessive slope (open).** The exclusion of Excessive slope from the secondary risks of Collision Avoidance Capability is **not** a resolution of whether a separate **Hazard avoidance** measure is needed. That question remains open and is not answered by the present mapping.

### C.1 — Measure–risk mapping: Slope angle

**Status:** Mapped.

**Mapping result:**

| Risk | Decision | Justification |
|---|---|---|
| **Excessive slope** | **Primary** | Slope angle is a direct physical quantity tied to the risk |
| **Rollover** | **Not included** | The causal relation between slope and rollover does not make the measure a rollover measure |
| **Collision** | **No** | Does not measure collision or avoidance capability |
| **Localization-loss** | **No** | Does not measure localization reliability |
| **Mission-related safety failure** | **No** | No justified direct measurement relation |

**Relation to `Stability margin` (binding clarification).**

- `Slope angle` is a **potential physical input** to computing `Stability margin`.
- It is **not** derived from `Stability margin`.
- It does **not** substitute for it, and does **not** by itself establish stability state.

The relation recorded is a **one-way physical dependency in potential computation**, not a derivation relation between the two measures.

**Relation to `T_hat` (binding clarification).**

- `Slope angle` may be **estimated from terrain data** or **extracted from its geometric representation**.
- `T_hat` represents **estimated terrain traversability**.
- The two may rely on a **shared data source**, but this does **not** make slope angle derived from `T_hat`. The distinction between **shared data source** and **mathematical relation between the quantities** must be preserved.

**Recorded gaps (not resolved here).**

- **Slip** is influenced by friction and surface properties, not by slope alone.
- **Getting stuck** is influenced by rover geometry and its ability to adapt to terrain.

No new measure is added now; neither of these is assumed to necessarily become an independent measure.

**Result.** `Slope angle` is adopted as a **primary measure for Excessive slope only**, with its potential physical relation to `Stability margin` recorded without merging or substitution.

### C.1 — Measure–risk mapping: Stability margin

**Status:** Mapped, with a binding refinement of the measure's definition.

**Mapping result:**

| Risk | Decision |
|---|---|
| **Rollover** | **Primary** |
| **Excessive slope** | **Not included** |
| **Collision** | **No** |
| **Localization-loss** | **No** |
| **Mission-related safety failure** | **No direct relation** |

**Refinement of the measure definition (binding).** The current definition — "the difference between current tilt angle and critical overturning angle" — is treated as a **preliminary conceptual definition**, **not** a general definition of stability margin. If treated as a general definition, it would be an over-simplification.

`Stability margin` should represent the rover's **physical stability margin** relative to the threshold of loss of stability or overturning, accounting for the relevant factors, including:

- rover pose and heading,
- center of mass and mass distribution,
- geometry of support points and contact,
- terrain surface properties and contact conditions.

**Slope angle is a potential input**, not a complete definition of the stability margin.

**Recorded relations:**

- `Slope angle` is a measure for **Excessive slope**.
- `Stability margin` is a measure for **Rollover**.
- `Slope angle` is a **potential physical input** to computing `Stability margin`.
- The **critical overturning angle is not assumed fixed or independent** of rover state and terrain conditions.
- No calculation equation or specific mechanical model is fixed now; this is deferred to the quantitative-definition stage.

**Relation to other measures (recorded, per v21 procedural decision):**

- With `Slope angle`: **potential one-way physical dependency**.
- With `Collision Avoidance Capability`: **both serve a different aspect of Rollover**; no known derivation relation, no substitution.

**Status of the definition.** The current Stability margin definition is retained as a **preliminary conceptual definition**, not a final equation.

### C.1 — Measure–risk mapping: LRI

**Status:** Mapped.

**Mapping result:**

| Risk | Decision |
|---|---|
| **Localization-loss** | **Primary** (serves its evaluation through operational indicators — see clarification) |
| **Collision** | **Not included** |
| **Rollover** | **Not included** |
| **Excessive slope** | **Not included** |
| **Mission-related safety failure** | **Not included** |

**General principle (binding).** The mapping preserves the distinction between three levels:

| Level | Meaning |
|---|---|
| **Risk causation** | Localization-loss may contribute to Collision, Rollover, or others |
| **Risk measurement** | LRI measures the operational evidence about localization reliability |
| **Risk evaluation** | Evaluation determines later whether localization degradation actually led to another risk |

**Indirect causal contribution is not a measurement relation.** Including LRI among the measures of Collision merely because Localization-loss may cause Collision would conflate **measuring the contributing factor** with **measuring the risk itself**.

**Clarification on LRI's role (binding).** The statement "LRI is a primary measure for Localization-loss" is **not** a claim that LRI reliably detects Localization-loss. The precise formulation is:

- LRI **serves the evaluation** of Localization-loss through the available operational indicators.
- Its **coverage is partial** by its nature.
- It does **not** establish actual position correctness.
- It does **not** prevent the possibility of **Overconfidence**.
- It does **not** become a measure of other risks merely because a causal relation exists between Localization-loss and those risks.

**Additional constraint (recorded).** Reduced indicator reliability may be a **warning signal** calling for more conservative evaluation, but it does **not** by itself establish the existence of Collision risk or Rollover risk. How such signals are consumed in safety decisions remains for later stages and is **not** resolved within the C.1 mapping.

**What this mapping does not resolve:**

- The operational definition of Localization-loss.
- Its acceptance conditions.
- The Hard/Soft classification of LRI.

### C.1 — Measure–risk mapping: Mission resource margin

**Status:** Mapped, with a binding refinement of the measure's definition.

**Mapping result:**

| Risk | Decision |
|---|---|
| **Mission-related safety failure** | **Primary** |
| **Collision** | **Not included** |
| **Rollover** | **Not included** |
| **Excessive slope** | **Not included** |
| **Localization-loss** | **Not included** |

**Justification.** The measure serves the evaluation of the system's ability to retain sufficient resources to avoid a state in which safe return or rover recovery becomes impossible. It does **not** directly measure the other physical risks.

**Refinement of the measure definition (binding).** The current formulation — "the difference between available resources and the resources required for safe return" — is treated as a **preliminary conceptual formulation**, not a complete general definition.

**Nature of the measure.** It is **operational**, not a direct physical measure like slope angle or stability margin. This does **not** diminish its legitimacy within `R_safe`.

**Three-way distinction (binding):**

| Concept | Meaning |
|---|---|
| **Resource availability** | Actually available resources |
| **Resource requirement** | Estimated resources required for a given action or for safe return |
| **Mission resource margin** | The relation between available and required, under mission conditions |

A single aggregate margin is **not** assumed to represent all resources without losing important information.

**Resources in scope — deferred to C.8, with binding constraint.** The operational definition of Mission-related safety failure remains a **binding reference**. No assumption is made that energy, time, communication, and thermal are all components of the measure:

| Resource | Status |
|---|---|
| **Energy** | **Direct candidate** |
| **Time** | Enters **only if** its depletion threatens safe return or a necessary recovery function |
| **Communication** | **Not automatically included**; loss must be shown to actually threaten safety within the system scope |
| **Thermal** | **Not automatically included**; must be tied to threatening a vital function or the ability to reach a safe state |

This prevents expanding the measure to include every operational resource merely because it is a resource.

**Relations to other measures (recorded):**

| Measure | Relation |
|---|---|
| `LRI` | Possible **contextual** relation (if localization degradation requires additional resource consumption), but **not a measurement relation** |
| `Collision Avoidance Capability` | Collision-avoidance decisions may affect resource consumption, but this is a **decision–resource interaction**, not a derivation between the measures |
| Other measures | No currently justified direct measurement relation |

**What remains open:**

- The operational definition of Localization-loss / Mission-related safety failure details.
- The full resource list (C.8).
- The quantitative formulation.
- Hard/Soft classification of Mission resource margin.

### C.1 — Structural closure

**Status:** Structurally closed. Operational definitions, quantitative formulations, thresholds, aggregation, and Hard/Soft classification remain open for C.8 and later items.

**Risk–Measure Mapping — final table:**

| Measure | Primary risk | Secondary risk | No relation |
|---|---|---|---|
| Collision Avoidance Capability | Collision | Rollover (limited) | Excessive slope, Localization-loss, Mission-related |
| Slope angle | Excessive slope | — | Rollover, Collision, Localization-loss, Mission-related |
| Stability margin | Rollover | — | Excessive slope, Collision, Localization-loss, Mission-related |
| LRI | Localization-loss | — | Collision, Rollover, Excessive slope, Mission-related |
| Mission resource margin | Mission-related safety failure | — | Collision, Rollover, Excessive slope, Localization-loss |

`Sigma_trv` remains outside this table as a **potential modifier**, not a measure.

**Coverage status (binding terminology).** The coverage established here is **Preliminary Measure Coverage**. It means:

- **Each risk has a measure serving its evaluation.**
- It does **not** mean that the measure captures all of the risk's dimensions.
- It does **not** mean that the measure establishes the satisfaction of safety conditions.

The following partial-coverage cases are explicitly recorded:

- **LRI** coverage is **partial** by its nature — it serves Localization-loss evaluation through operational indicators, does not establish actual position correctness, and does not prevent Overconfidence.
- **Mission resource margin** requires a **more precise quantitative definition**.
- **Collision Avoidance Capability** does **not** cover all rollover mechanisms; its relation to Rollover is **limited**.

**Binding constraint on inter-measure relations.** No formal examination of all six or fifteen measure pairs is required. Direct relations that have already emerged are preserved. Any additional relation emerging during C.8 is examined with a **specific physical justification**, not treated as automatic grounds for reopening C.1.

**What remains open after structural closure:**

- Operational and quantitative definitions of the measures.
- Hard/Soft classification of each measure.
- Equations and thresholds.
- Aggregation and non-compensation mechanisms.
- How `Sigma_trv` enters as a modifier.
- Verification of coverage sufficiency upon transition to quantitative evaluation.

**What this closure does not authorize.** Structural closure of C.1 is **not** an authorization for implementation or simulation.

### C.8 — Scope and internal ordering

**Status:** Opened. Scope fixed; internal ordering fixed; substantive resolution pending.

**Scope decision.** C.8 encompasses:

| Area | What it addresses |
|---|---|
| 1. Operational definitions | The operational definition of each measure |
| 2. Quantitative formulations | Equations, quantities, inputs |
| 3. Acceptance conditions | Safety acceptance conditions per risk |
| 4. Thresholds | Thresholds and their justification |
| 5. Hard/Soft classification | Measure classification and violation conditions |
| 6. Aggregation | Measure combination with prevention of illegitimate compensation |
| 7. `Sigma_trv` modifier | How terrain-uncertainty influence operates, while preserving hard safety conditions |

**Outside C.8.** **C.9 — Anti-leakage and validation boundaries** remains responsible for:

- separating operational and evaluation data paths,
- preventing ground-truth leakage,
- verifying data-path integrity.

**Binding constraint on layering.** Gathering operational definitions, acceptance conditions, and aggregation within a single item does **not** authorize adopting them in one pass. Each layer must remain **independently examinable and approvable**.

**Binding internal ordering.** No equation is derived before its measure's operational definition is fixed. The proposed sequence is:

1. Operational definition.
2. Required inputs and their provenance.
3. Quantitative formulation.
4. Acceptance conditions and thresholds.
5. Hard/Soft classification.
6. Aggregation and non-compensation.
7. Consistency and validation requirements.

No assumption is made that all measures will require the same form or the same level of mathematical complexity.

**Working protocol.** C.8 proceeds **one question at a time**, starting with: *which measure is defined operationally first?*

### C.8 — First measure: Slope angle

**Status:** Measure selected; scope fixed; operational-definition question opened.

**Decision on the first measure:**

| Item | Decision |
|---|---|
| First measure in C.8 | Slope angle |
| Associated risk | Excessive slope only |
| Initial scope | Per-cell |
| Per-segment | Deferred, no derivation assumed |
| Equations and thresholds | Not adopted yet |

**Constraint on the per-cell scope (binding).** The per-cell choice does **not** imply that slope angle is a constant or unique value per cell independent of the terrain representation. The operational definition must later specify:

- how the angle is estimated from the cell's surface data,
- what the angle represents spatially.

**Open operational-definition question.** The next question, before any equation, is:

> Is `Slope angle` defined as the **local terrain surface angle relative to the horizontal reference plane**, or as the **terrain surface angle relative to the rover's axis and direction of motion**?

The first is the working preference, because it describes a property of the terrain itself and does not make the slope value change merely because the rover's heading changes.

### C.8 — Slope angle: operational-definition decision

**Status:** Conceptual definition decided.

**Decision:** `Slope angle` is defined as the **absolute terrain** angle — a local geometric property of the terrain surface relative to the **horizontal reference plane**. It is **not** defined relative to the rover's axis or direction of motion.

| Item | Decision |
|---|---|
| `Slope angle` definition | Absolute terrain angle |
| Reference | Horizontal plane |
| Independent rover-relative angle measure | Not adopted at this stage |
| Rover pose consideration | Within `Stability margin` |
| Spatial estimation method | Open |
| Equations and thresholds | Open |

**Three-way distinction (binding).** The following must remain separate so that `Slope angle` is not loaded with more than it measures:

| Concept | Meaning |
|---|---|
| **`Slope angle`** | Local geometric property of the terrain surface relative to the horizontal reference plane |
| **Rover-relative orientation** | The relation of the rover's pose and heading to the terrain surface |
| **`Stability margin`** | Evaluates the rover's physical stability margin, accounting for its pose, geometry, center of mass, and contact conditions |

Rover heading does **not** change the value of `Slope angle`. It may change the **implications** of dealing with the slope; those implications belong to stability or motion-risk evaluation, **not** to the definition of the slope measure itself.

**Binding constraint on the deferral.** Not adopting an independent rover-relative angle measure does **not** mean rover heading is unimportant for rover risk evaluation. It means only that heading is **not part of the definition of `Slope angle`**.

### C.8 — Slope angle: spatial meaning decided

**Status:** Spatial meaning decided; data-source question opened.

**Decision:** `Slope angle` is defined as the slope of a **fitted plane** over the cell's data.

| Item | Decision |
|---|---|
| Spatial meaning of `Slope angle` | Slope of a fitted plane over the cell's data |
| Representation unit | Per-cell |
| Non-flat cell handling | Quantitative treatment deferred to the equation stage |
| Single value vs distribution | Not yet decided |
| Loss of local detail | Recorded representational constraint |

**Binding constraint on the fitted plane (must not be overinterpreted).** Adopting the fitted plane **does not** establish that the cell's surface is actually flat. If a cell contains multiple orientations or slope gradients, the fitted-plane representation may **conceal a locally critical slope**. Therefore:

- The resulting `Slope angle` represents an **engineering estimate** of the cell.
- It does **not** guarantee description of all local surface properties.
- The averaged representation must **not** be allowed to conceal a critical local condition **without an appropriate handling mechanism**.

### C.8 — Slope angle: data source and compatibility principle

**Status:** Data-source openness decided; compatibility principle fixed; detailed compatibility conditions deferred to the equation stage.

**Decision:**

| Item | Decision |
|---|---|
| Geometric data source | Open |
| Elevation samples | Accepted, not the sole source |
| Mesh / Heightmap / Point Cloud | Accepted subject to the compatibility condition |
| Compatibility principle | Fixed now |
| Detailed compatibility conditions | Deferred to the equation stage |

**Compatibility principle (binding):**

> Any terrain representation used to estimate `Slope angle` must produce an estimate of the terrain surface's inclination relative to the horizontal reference plane, within explicitly declared accuracy and resolution limits.

**Two binding constraints:**

1. **Representation compatibility.** Different data structures must not change the physical meaning of the estimated quantity.

2. **Resolution limitation.** Spatial accuracy limits must be **explicitly declared**; low-resolution representations may fail to detect a locally critical slope.

**Binding clarification on scope of the compatibility principle.** Compatibility with the physical definition does **not** by itself establish the **sufficiency of the representation for safety evaluation**. The possibility of concealing critical local detail remains linked to the **fitted-plane constraint** recorded in v31.

**What is not yet adopted:**

- Specific data sources.
- An estimation algorithm.
- Numerical accuracy/resolution bounds.
- An equation.

### C.8 — Slope angle: signed vs unsigned decided

**Status:** Unsigned representation decided; direction information preserved as a separate terrain datum.

**Decision:**

| Item | Decision |
|---|---|
| `Slope angle` representation | Unsigned |
| Meaning | Magnitude of the terrain surface inclination |
| Conceptual domain | \([0,\ \pi/2]\) |
| Ascending/descending sign | Not part of the measure |
| Ascending/descending distinction | Not needed inside `Slope angle` at this stage |

**Two-way distinction (binding).**

| Concept | Meaning |
|---|---|
| **Slope magnitude** | Magnitude of terrain surface inclination — what this measure captures |
| **Slope direction** | Direction of inclination — an independent geometric datum that may be preserved in the terrain representation if other measures need it |

**Binding constraint on interpretation.** Adopting Unsigned does **not** mean the slope direction is unimportant in safety evaluation. It means only that direction is **not part of `Slope angle`**. The following are explicitly **not** adopted by this decision:

- a second directional measure,
- a requirement to store slope direction as a new mandatory datum.

Direction remains available within the terrain data, without being conflated with `Slope angle`. The need for directional data remains **open for the measures that justify its use**.

### C.8 — Slope angle: single value vs distribution (deferred)

**Status:** Mathematical form deferred to the equation stage; binding preservation constraint fixed.

**Decision:**

| Item | Decision |
|---|---|
| Single value vs distribution | Deferred to the equation stage |
| Choice of mathematical form | Open |
| Critical-detail concealment constraint | Binding |
| Mechanism for detecting locally critical conditions | Must be specified if a single value is chosen |
| Adoption of min, max, or a specific distribution | Not decided |

**Critical-local-condition preservation constraint (binding):**

> Any quantitative formulation of per-cell `Slope angle` must not allow the fitted-plane representation or an aggregation operation to conceal a locally critical slope condition. If a single representative value is used, the formulation must include an explicit mechanism for detecting or preserving safety-relevant local extremes. Alternatively, a distributional or other representation may be adopted if it satisfies the same constraint.

**Binding methodological clarification.** This decision does **not** mean every cell must use a distribution, nor that the maximum value must always be used. What is required is that the chosen representation demonstrate it does **not** conceal a safety-relevant local condition.

### C.8 — Slope angle: operational-definition closure

**Status:** Operationally closed. Quantitative formulation, equations, thresholds, and classification remain open.

**Decision:** `Slope angle` is closed at the **operational-definition level**. The examination proceeds to the operational definitions of the other measures before returning to the quantitative formulation stage.

**Reasoning (binding).** The measures depend on one another. Completing the operational definitions first allows the mutual-use requirements to be fixed before the quantitative forms, reducing the risk of redesigning a measure after discovering another measure's needs.

**What is closed:**

- `Slope angle` at the operational-definition level.

**What remains open:**

| Item | Status |
|---|---|
| Quantitative representation and equations | Open |
| Mechanism for detecting locally critical conditions | **Binding constraint at the equation stage** |
| Thresholds | Open |
| Acceptance conditions | Open |
| Hard/Soft classification | Open |

**What this closure does not authorize:** operational closure of `Slope angle` is **not** an experimental adoption of the measure and **not** an implementation authorization.

### C.8 — Stability margin: operational principle adopted

**Status:** Primary quantity and operational principle adopted; mechanical model and details deferred to the equation stage.

**Decision:** `Stability margin` is defined as a **torque margin** — the physical margin between the rover's restoring moment and the overturning moment — evaluated with respect to the **applicable tipping boundary**, not around a single fixed axis.

**Operational principle (binding):**

> Stability margin represents the physical margin between the rover's restoring moment and the overturning moment, evaluated with respect to the applicable tipping boundary and under the rover's current pose, mass distribution, center of gravity, support geometry, and terrain-contact conditions.

**Adopted now:**

| Element | Decision |
|---|---|
| Primary quantity | Torque margin |
| Restoring moment | Part of the evaluation |
| Overturning moment | Part of the evaluation |
| Rover pose and heading | Influencing factors |
| Center of mass and mass distribution | Influencing factors |
| Support-point geometry | Influencing factor |
| Contact and surface conditions | Influencing factors |
| Tipping axis / boundary | **State-dependent, not assumed fixed** |

**Binding constraint on the tipping axis.** Stability is **not** defined as a comparison between two moments around a **single fixed overturning axis**. The applicable tipping axis depends on the support-point geometry and contact state, and may change with rover pose and terrain.

**Deferred to the equation stage:**

- Specification of possible tipping axes or boundaries.
- Method for computing restoring and overturning moments.
- Handling of multiple or varying support points.
- Numerical representation, sign, and units.
- Acceptance conditions and thresholds.
- Hard/Soft classification.

**Binding methodological clarification on the angular margin.** The angular margin (difference between current tilt angle and critical overturning angle) is **not rejected outright**. It may be a **valid approximation** within a specific model and conditions, but it is **not** the general basic definition of the measure.

### C.8 — Stability margin: signed representation decided

**Status:** Signed representation decided; mathematical sign convention and multi-boundary handling deferred to the equation stage.

**Decision:**

| Item | Decision |
|---|---|
| Stability margin representation | Signed |
| Positive margin | Indicates the stable side of the tipping boundary |
| Negative margin | Indicates exceeding the stability boundary |
| Zero margin | Boundary state at the tipping limit |
| Precise sign convention | Fixed in the equations |
| Separate stability indicator | **Not required** at this stage |

**Reasoning (binding).** The sign is part of the margin's meaning, not merely a display convention. Absolute value could hide the difference between **having a restoring margin** and **exceeding the stability limit**.

**Two binding constraints:**

1. **Interpretation of the negative sign.** A negative value does **not** establish that an actual overturn has occurred. It means the **computed margin** has exceeded the stability boundary under the adopted model. Whether an overturn actually occurs is a **separate empirical evaluation matter**.

2. **Consistency under multiple boundaries.** The equations must later preserve sign consistency when multiple tipping axes or boundaries are possible; **aggregating margins must not conceal a critical exceedance at any one of them**.

**Remaining open:** mathematical sign definition; handling of multiple tipping boundaries.

### C.8 — Stability margin: operational-definition closure

**Status:** Operationally closed. Quantitative formulation, sign convention, multi-boundary handling, thresholds, and classification remain open.

**Decision:** `Stability margin` is closed at the **operational-definition level**. The examination proceeds to `Collision Avoidance Capability`.

**What is closed:**

| Item | Status |
|---|---|
| `Stability margin` at the operational-definition level | Closed |
| `Torque margin` as the primary quantity | Adopted |
| `Signed` representation | Adopted |
| Tipping axis state-dependent (not fixed) | Adopted |
| Negative sign = computed-boundary exceedance, not proof of actual overturn | Adopted |

**What remains open:**

- Equations.
- Mathematical sign convention.
- Multi-boundary handling.
- Numerical representation.
- Thresholds.
- Acceptance conditions.
- Hard/Soft classification.

**What this closure does not authorize:** operational closure of `Stability margin` is **not** an experimental adoption of the measure and **not** an implementation authorization.

**Distinction preserved for the next measure.** `Collision Avoidance Capability` has **Collision** as its primary risk and **Rollover** as a **secondary, limited** risk. That relation is preserved as recorded in the C.1 mapping (v22).

### C.9 — Collision Avoidance Capability: operational principle adopted (Avoidance margin)

**Status:** Operational principle adopted. Quantitative dimensions, inter-dimension relations, predictive horizon, and acceptance conditions remain open.

**Decision:** `Collision Avoidance Capability` is defined operationally as an **Avoidance margin**, not as a current capability, a probability of success, or a hybrid. A **general principle** is fixed now; dimensional specification is deferred to the equations stage.

**Adopted operational principle (binding):**

> Collision Avoidance Capability represents the rover's **available margin** for avoiding collision with **known obstacles**, considering (i) available spatial clearance, (ii) time available before a potential collision, and (iii) the rover's maneuvering capability under current motion and environmental constraints.

**What is fixed now:**

| Item | Decision |
|---|---|
| Nature of the measure | Avoidance margin |
| Evaluation object | Avoidance capability against a potential collision |
| Obstacles | Known obstacles within the assessment scope |
| Available distance | Primary dimension |
| Available time | Primary dimension |
| Maneuvering capability | Primary dimension |
| Quantitative dimensions and their relations | **Deferred to the equations** |

**Two binding constraints:**

1. **No guarantee from instantaneous assessment alone.** The measure must reflect the **possibility of avoidance against a developing motion toward a potential collision**, not merely the current distance to an obstacle.

2. **Limits of knowledge.** `Known obstacles` must **not** be interpreted as all obstacles actually present. Operational assessment relies on obstacles **known to the system**; undetected obstacles remain within the **coverage limits** that the experimental evaluation must address.

**Rejected formulation (binding):** the margin is **not** to be defined as a general arithmetic difference between available and required resources. Distance, time, and maneuvering capability are physically distinct quantities and **cannot be subtracted or aggregated directly** without a declared transformation or model.

**What is not decided now:**

- Whether the predictive horizon is fixed or variable.
- How stopping distance is computed.
- How maneuvering capability is measured.
- Whether a probabilistic model is used.
- How the three dimensions interact **without compensatory aggregation**.
- Acceptance conditions and Hard/Soft classification.

### C.9 — Collision Avoidance Capability: operational-definition closure

**Status:** Operationally closed. Quantitative interaction, predictive horizon, stopping-distance computation, maneuvering measurement, acceptance conditions, and Hard/Soft remain open.

**Decision:** `Collision Avoidance Capability` is closed at the **operational-definition level**. The examination proceeds to `LRI` (Localization Reliability Indicator).

**What is closed:**

| Item | Status |
|---|---|
| `Collision Avoidance Capability` at the operational-definition level | Closed |
| `Avoidance margin` as the operational principle | Adopted |
| Three primary dimensions (distance, time, maneuvering) | Adopted |
| Rejection of direct arithmetic difference between available and required resources | Adopted |

**Two boundary constraints fixed at closure:**

1. **No merging with `Stability margin`.** When a potential collision could lead to a rollover, **each measure retains its own function**: `Collision Avoidance Capability` assesses **collision risk**; `Stability margin` assesses **rollover risk**. The quantitative relation between them is **deferred to the equations and evaluation stage**.

2. **No fixed scope for `known obstacles` now.** No fixed spatial or temporal scope is defined at this stage. The scope of obstacles included is **set per experimental setup**, with **detection and coverage limits documented**. **Absence of a known obstacle must not be interpreted as evidence that the environment is obstacle-free.**

**What remains open:**

- Quantitative interaction between the three dimensions.
- Predictive horizon.
- Stopping-distance computation.
- Maneuvering-capability measurement.
- Probabilistic model (yes/no).
- Acceptance conditions.
- Hard/Soft classification.

**What this closure does not authorize:** operational closure of `Collision Avoidance Capability` is **not** an experimental adoption of the measure and **not** an implementation authorization.

**Next measure.** `LRI` (Localization Reliability Indicator). Preserved constraint: the indicator measures **operational evidence about localization reliability**; it does **not** establish the actual correctness of the position and does **not** rule out overconfidence.

### C.10 — LRI: operational principle adopted (hybrid multi-evidence indicator)

**Status:** Operational principle adopted. Types of evidence, measurement per evidence, dependency structure, aggregation logic, representation, and acceptance conditions remain open.

**Decision:** `LRI` (Localization Reliability Indicator) is defined operationally as a **hybrid, multi-evidence indicator**, not as internal consistency alone, not as map/landmark agreement alone, not as signal quality alone, and not as a merged multi-source indicator. A **general principle** is fixed now; the detailed evidence set is deferred to the equations stage.

**Adopted operational principle (binding):**

> LRI is a **hybrid, multi-evidence indicator** that characterizes the **operational reliability of the rover's localization process** using multiple forms of operational evidence, **without assuming a compensatory aggregation model or a probabilistic interpretation**.

**What is fixed now:**

| Item | Decision |
|---|---|
| Nature of LRI | Hybrid multi-evidence indicator |
| Measurement object | Operational reliability of the localization process |
| Evidence | Multiple; to be specified later |
| Compensatory aggregation | **Not adopted** |
| Probabilistic model | **Not assumed** |
| Relation to `Sigma_hat_loc` | Distinct measures; neither substitutes for the other |
| Establishing actual position correctness | **Outside LRI's capability** |

**Three binding constraints:**

1. **Internal consistency ≠ correctness.** Consistency between system components does **not** establish that the estimated position is correct.

2. **Evidence independence must not be assumed.** The **source and dependencies of each evidence item must be documented**; multiple indicators do **not** establish their independence. Multiple evidence items may originate from a **single source**.

3. **No compensatory masking.** The strength of one evidence item **must not hide a critical weakness** in another merely through aggregation.

**Review B constraint (still in force):** LRI **cannot** establish actual localization correctness and **must not** use `e(t)` or `s_GT(t)` in its operational computation. A **low** LRI does **not** by itself establish that a specific error has occurred; a **high** LRI does **not** rule out **overconfidence**.

**What remains open:**

- Types of operational evidence required.
- How each evidence item is measured.
- Mutual dependencies between evidence items.
- Aggregation or judgment logic.
- Numerical or qualitative representation.
- Acceptance conditions and Hard/Soft classification.

### C.10 — LRI: operational-definition closure

**Status:** Operationally closed. Evidence types, measurement per evidence, dependency structure, aggregation/judgment logic, representation, quantitative relation to `Sigma_hat_loc`, and acceptance conditions remain open.

**Decision:** `LRI` is closed at the **operational-definition level**. The examination proceeds to `Mission resource margin`.

**What is closed:**

| Item | Status |
|---|---|
| `LRI` at the operational-definition level | Closed |
| Hybrid multi-evidence nature | Adopted |
| Three binding constraints (internal consistency ≠ correctness; evidence independence not assumed; no compensatory masking) | Adopted |
| Review B constraint (no `e(t)`/`s_GT(t)`; no proof of correctness; no exclusion of overconfidence) | In force |

**Boundary fixed at closure — relation to `Sigma_hat_loc`:**

| Item | Status |
|---|---|
| `Sigma_hat_loc` | The **uncertainty estimated by the localization system** |
| `LRI` | **Operational evidence about the reliability of the localization process** |
| Joint use in a later assessment | **Permitted** |
| Priority or merging rule between them | **None adopted at this stage** |
| Conflict between them (e.g., high LRI with excessively low estimated uncertainty) | **Must not be hidden or resolved automatically in favor of either** |

**What remains open:**

- Types of evidence and their measurement.
- Dependencies among evidence items.
- Judgment and aggregation logic.
- Numerical or qualitative representation.
- Quantitative relation to `Sigma_hat_loc`.
- Acceptance conditions and Hard/Soft classification.

**What this closure does not authorize:** operational closure of `LRI` is **not** an experimental adoption of the measure and **not** an implementation authorization.

**Next measure.** `Mission resource margin` — the last of the five operational definitions before the comprehensive review.

### C.11 — Mission resource margin: operational principle adopted (non-compensatory multi-dimensional)

**Status:** Operational principle adopted. Resource set, per-resource limits, requirement estimation, inter-resource relations, acceptance conditions, and Hard/Soft remain open.

**Decision:** `Mission resource margin` is defined operationally as a **non-compensatory, multi-dimensional measure**, not as a single aggregated scalar, not as a flat vector of equal-weight resources, and not as a set of automatically-independent acceptance conditions. A **general principle** is fixed now; the detailed resource set is deferred to the quantitative stage.

**Adopted operational principle (binding):**

> Mission resource margin is a **non-compensatory, multi-dimensional measure** characterizing the **relationship between the resources available to the mission and the resources required** to complete the mission or preserve the rover's ability to **return safely or enter a safe state** under the declared mission conditions.

**Three elements that must remain distinct:**

| Element | Meaning |
|---|---|
| Resource availability | Resources actually available |
| Resource requirement | Resources estimated as needed for a given action, mission completion, or safe return |
| Mission resource margin | The relation between available and required, under mission conditions |

**Binding constraints:**

1. **No cross-resource compensation.** A surplus in one resource (e.g., energy) **must not** compensate for a critical deficit in another.

2. **Not all resources are assumed to enter the measure.** Inclusion is **not** automatic.

3. **Resources are not assumed equal in weight or importance.**

4. **Resource consumption ≠ hazard.** A resource deficit becomes a **safety matter** only when it **threatens safe return, rover recovery, or reaching a safe state**.

5. **No reduction of distinct resources to a single number** if that would **hide a critical deficit**.

**Scope rule (binding):** the measure is **restricted to resources whose deficit can directly affect mission completion or safe return / safe-state capability**. Supporting operational resources (computation, communications, thermal) are **included only when their deficit becomes relevant to that capability** — **not categorically**. The rule of inclusion is functional, not categorical; the concrete resource set remains to be specified in the equations.

**What remains open:**

- Which resources actually enter the measure.
- Per-resource limits.
- Requirement-estimation method.
- Inter-resource relations.
- Acceptance conditions.
- Hard/Soft classification.

### C.11 — Mission resource margin: operational-definition closure

**Status:** Operationally closed. Resource set, per-resource limits, requirement estimation, inter-resource relations, acceptance conditions, Hard/Soft, and the quantitative relation to `R_mission`/`R_safe_path` remain open.

**Decision:** `Mission resource margin` is closed at the **operational-definition level**. The examination proceeds to the **comprehensive review** of the five operational definitions.

**What is closed:**

| Item | Status |
|---|---|
| `Mission resource margin` at the operational-definition level | Closed |
| Non-compensatory multi-dimensional nature | Adopted |
| Three distinct elements (availability / requirement / margin) | Adopted |
| Five binding constraints | Adopted |
| Functional (not categorical) scope rule | Adopted |

**Boundary fixed at closure — relation to `R_mission` and `R_safe_path`:**

| Item | Status |
|---|---|
| `R_mission` | `Mission resource margin` enters the assessment of the mission's ability to **continue and complete** within available resources |
| `R_safe_path` | Enters when the resources needed for **safe return or reaching a safe state** are part of the assessment |
| Measure = either level | **No** — the measure is **not** identical to either level |
| Unified aggregation equation across the two levels | **None** adopted at this stage |
| Mission success in resource terms must not hide a deficit in safe-return resources | **Binding** |

The measure may serve **both levels according to the function being assessed**, without assuming a **quantitative relation or priority** between them before the next stage.

**What remains open:**

- Actual resource set.
- Per-resource limits.
- Requirement estimation.
- Inter-resource relations.
- Acceptance conditions.
- Hard/Soft classification.
- Quantitative formulation and detailed relation to `R_mission`/`R_safe_path`.

**What this closure does not authorize:** operational closure of `Mission resource margin` is **not** an experimental adoption of the measure and **not** an implementation authorization.

**Next step.** Comprehensive review of the five operational definitions, framed as a **structural and boundary consistency review** — **not** a reopening of the closed operational definitions.

### C.12 — Comprehensive review of the five operational definitions: structural and boundary consistency

**Status:** Structural and boundary consistency review closed. Experimental sufficiency **not** established. No reopening of the closed operational definitions required at this stage.

**Scope of the review (binding):** a **structural and boundary consistency review** — not a reopening of the closed operational definitions, and **not** an experimental sufficiency review.

**Results by axis:**

| Axis | Result |
|---|---|
| Risk coverage | ✅ No gaps **at the risk-map / primary-measure level** |
| Inter-measure overlap | ✅ No unintended overlap — every overlap has an explicit fixed boundary |
| Measurement-rule consistency | ✅ Consistent across the five measures |
| Claim-limit clarity | ✅ Clear and consistent |

**Methodological reservation (binding).** The phrase "no gaps in risk coverage" means **completeness of coverage at the level of the risk map and primary measures** — it does **not** mean completeness of risk **measurement**, nor does it establish **experimental sufficiency** of the measures. This reservation is binding, in particular because:

- `LRI` provides **partial** coverage of localization reliability and **does not establish position correctness**.
- `Collision Avoidance Capability` is **bounded by known obstacles within the assessment scope**.
- `Stability margin` **does not establish** that an overturn has or has not occurred.
- `Slope angle` **alone is insufficient** to establish terrain safety.
- `Mission resource margin` has **not yet specified** its actual resources or their limits.

**Decision recorded:**

| Item | Status |
|---|---|
| Risk coverage structurally | Closed |
| Measure consistency and claim-limits | Closed |
| Experimental sufficiency of measures | **Not established** |
| Reopening operational definitions | **Not required at this stage** |
| Transition to C.8 | **Adopted** |
| Implementation and simulation | **Not authorized** |

**C.8 work order (adopted, seven stages):**

1. Operational definition — **closed for the five measures**.
2. Required inputs and provenance.
3. Quantitative formulation.
4. Acceptance conditions and thresholds.
5. Hard/Soft classification.
6. Aggregation and non-compensation.
7. Consistency and validation requirements.

**Ordering constraint (binding):** the examination does **not** proceed directly to the equations before **inputs and their provenance are settled** — an equation is not evaluable without specifying what it receives and from where.

### C.8 — Stage 2: Required inputs and provenance — methodological decision

**Status:** Method adopted. Input table is preliminary (candidate inputs, not final adoption).

**Decision (method):** build a **unified preliminary input table** for the five measures first, then examine each measure individually. The preliminary list is **candidate inputs**, **not** final specifications.

**Methodological steps adopted:**

1. Prepare a unified preliminary table of **candidate inputs** for the five measures.
2. Record the **source** of each candidate input, **without assuming** any particular source dependency.
3. Identify which measures **may** use the same input.
4. Examine each measure individually to settle its inputs and their sources.
5. **Update** the unified table after each examination, preserving the distinction between a **shared input** and **how it is used in each measure**.

**Binding constraint — shared input ≠ shared meaning.** Two measures sharing an input does **not** imply they share its **meaning, computation, or data path**. Example: `Slope angle` and `Stability margin` may use the same terrain data, but the first measures surface inclination while the second requires **torque evaluation against tipping limits**. A shared data source is **not** evidence that the derived inputs are identical.

**Binding constraint — provenance field for GT separation.** The table must include a field distinguishing:

| Class | Meaning |
|---|---|
| **Operational input** | Input available to the system |
| **Estimated input** | Estimated value |
| **Ground-truth / reference input** | Reference value **for evaluation only** |

This preserves the **ground-truth non-leakage constraints** adopted in Review B.

### C.8 — Stage 2: Preliminary input table — structural and provenance audit

**Status:** Preliminary table audited. No input adopted finally. The audit is **structural and provenance-based**, **not** a final adoption of the list.

**Purpose:** audit the structure of the preliminary input table and its provenance fields **before** the per-measure examination. The audit corrects classification and relations; it does **not** add new inputs.

**Four corrections adopted (binding):**

1. **Raw input vs. derived estimate — explicit separation.** The table must not conflate an **input class** with **how it is derived**:

   | Element | Correct status |
   |---|---|
   | Terrain data | **Operational input** |
   | `Slope angle` | **Derived estimated value** from terrain data — not a raw input |
   | Rover pose | May be an **estimated state**, not necessarily a direct IMU measurement |
   | Contact geometry | **Derived** from pose and terrain estimates — not an independent input |
   | Stopping distance, maneuvering capability | **Derived outputs of a model** — not necessarily primary measurements |

2. **`Sigma_hat_loc` inside `LRI` — not yet adopted as evidence.** The v42 decision defines them as **distinct measures** and permits **joint use in a later assessment**, but does **not** adopt `Sigma_hat_loc` as **evidence within LRI**. It is recorded as **potential related input — not yet adopted as LRI evidence**.

3. **Mission requirements vs. resources — explicit separation.** `Mission requirements` is **not** an available or consumed resource; it is a **source for requirement estimation**. The safe-return path and the energy/time required for it are distinct elements:

   | Element | Nature |
   |---|---|
   | Safe-return path | **Planning output** |
   | Requirement | **Resource estimate derived** from path and conditions |
   | Available | **Actual or estimated state** of the resource |

   These must appear **separately** in the table.

4. **Ground truth / reference — explicit separate layer.** The absence of GT from the operational input list is correct. The provenance column must state that **reference data exist for evaluation only, outside operational computation paths**, including:

   - `s_GT(t)` and `e(t)`.
   - `T_GT(i,j)`.
   - Any independent reference used to verify actual collision, overturn, or failure.

   These are **not** added as operational inputs; they are recorded in a **separate evaluation layer**.

**Audit decision recorded:**

| Issue | Treatment |
|---|---|
| Raw input vs. derived value | Explicit separation |
| Operational vs. Estimated | Recorded independently of source type |
| `Sigma_hat_loc` within `LRI` | **Not adopted as evidence yet** |
| Mission requirements vs. resources | Requirements separated from available and derived |
| Ground truth | Separate evaluation layer |
| Shared inputs | Per-measure usage documented |

**No new inputs are added at this stage.** Priority is correcting classification and relations in the existing list.

**Next.** Begin the per-measure examination with `Slope angle`, settling its inputs and sources **without reopening its operational definition**.

### C.8 — Stage 2: `Slope angle` — inputs and provenance settled

**Status:** Inputs and provenance for `Slope angle` settled. No reopening of the closed operational definition. `Directional slope` **not** added to the measure at this stage.

**Binding correction (methodological):** the closed operational definition of `Slope angle` is the **absolute inclination of the terrain surface relative to the horizontal reference plane** — **not** the inclination relative to the rover body or to the direction of motion. Introducing rover pose or motion direction into its definition would **reopen the closed definition** and is **rejected methodologically**.

**Three distinctions fixed:**

| Quantity | Meaning | Status |
|---|---|---|
| Absolute terrain slope | Terrain inclination relative to the horizontal reference | **The adopted `Slope angle`** |
| Directional slope | The slope component in a specified direction on the surface | **Potential derived quantity — not adopted** |
| Rover-relative inclination | Terrain inclination relative to the rover frame | **Not `Slope angle`** |

**Directional slope** may be useful for motion-risk assessment, but it **must not replace `Slope angle` or alter its closed definition**.

**Settled inputs and provenance for `Slope angle`:**

| Item | Decision |
|---|---|
| Primary input | Terrain data (#1) |
| Derived value | `Slope angle` |
| Geometric reference | Horizontal reference plane, per the C.8 definition |
| Rover pose (#2) | **Not a necessary input** for computing `Slope angle` |
| Rover velocity (#3) | **Not an input** for computing `Slope angle` |
| Motion direction | **Not required** for the basic value |
| `Directional slope` | Potential separate quantity — **not added** to the measure now |
| Relation to `Stability margin` | Both may share terrain data, but each has a **different derivation and use** |

**Provenance (binding):** terrain data may come from **sensor measurements**, a **prior terrain map**, or a **combination of both**. **No specific sensor (camera, LiDAR) or map is adopted now**, and **no numerical accuracy or resolution is fixed**. **Source accuracy and coverage limits must be recorded when the experimental setup is defined.**

**Not opened by this decision:** directional slope, motion-risk assessment inputs, stability-margin input derivation. These are deferred to their respective examinations.

### C.8 — Stage 2: `Stability margin` — candidate core inputs identified (not adopted)

**Status:** Candidate core input set identified for `Stability margin`. Not a final adoption. No torque equation fixed. `Velocity` (#3) and `contact conditions` (#6) left **open** pending physical-necessity examination.

**Relation to `Slope angle` — explicit sharing of terrain data (#1), without assuming that all of #1–#6 are final inputs:**

| Element | `Slope angle` | `Stability margin` |
|---|---|---|
| Terrain data (#1) | Derivation of surface slope relative to horizontal | Determination of surface geometry and support conditions needed for torque evaluation |
| Rover pose (#2) | Not a necessary input | **Candidate** for determining current pose relative to tipping limits |
| Rover velocity (#3) | Not an input | **Candidate** for evaluating dynamic effects — **open** |
| Mass distribution / CoG (#4) | Not used | **Core element** in physical torque evaluation |
| Support geometry (#5) | Not used | Determines support points and possible tipping limits |
| Contact conditions (#6) | Not used | May affect validity of the stability model — **open** |

**Binding methodological point — `#1` is an intermediate input in `Stability margin`, not a direct torque input.** In `Slope angle`, #1 yields a geometric slope. In `Stability margin`, #1 is used to determine **surface geometry and support conditions** — i.e., it is an **intermediate input from which #5 (support geometry) is derived**, not a direct input into the torque computation itself. This distinction is recorded so that #1 is **not** later misread as entering the torque equation directly.

**Candidate core input set for `Stability margin` (identified, not adopted):**

| Input | Status |
|---|---|
| Terrain data (#1) — as intermediate input leading to #5 | Candidate core |
| Estimated rover pose (#2) | Candidate core |
| Mass distribution / CoG (#4) | Candidate core |
| Support geometry (#5) | Candidate core |

**Left open pending physical-necessity examination:**

| Input | Status |
|---|---|
| Rover velocity (#3) | Open — depends on whether the quantitative formulation accounts for dynamic effects or is limited to a quasi-static evaluation |
| Contact conditions (#6) | Open — physical necessity not yet settled |

**What this does not establish:** the candidate core set is **not** a final adoption; the torque equation is **not** fixed; the role of #3 and #6 is **not** decided.

**Physical relation still to be settled (later stage):** the relation among restoring torque, tipping torque, support-point geometry, mass distribution / CoG, and terrain contact state — per the adopted `Torque margin` definition relative to the tipping limits appropriate to the current state.

### C.8 — Stage 2: `Stability margin` — provisional stage closure (conditional)

**Status:** Stage 2 closed **provisionally and conditionally** for `Stability margin` — **not** a final closure of its inputs. `Velocity` (#3) and `contact conditions` (#6) recorded as **Open by Design** and carried forward as **Stage-3 obligations**.

**Why this provisional closure is valid (binding):**

- Stage 2 determines **candidate inputs, their sources, and derivation relations**; it does **not** require settling every candidate input before the quantitative model is known.
- The necessity of **velocity (#3)** depends on the choice between a **quasi-static formulation** and a formulation that includes **dynamic effects**.
- The necessity of **contact conditions (#6)** depends on the **physical model assumptions** — how friction and contact are represented, and the **validity limits** of the stability model.
- Both are recorded **explicitly as open issues** — **not** as omitted or forgotten inputs.

**Settled input status:**

| Element | Status |
|---|---|
| Terrain data (#1) | Candidate core — **intermediate input**, does **not** enter the torque computation directly |
| Estimated rover pose (#2) | Candidate core |
| Mass distribution / CoG (#4) | Candidate core |
| Support geometry (#5) | Candidate core — derived |
| Velocity (#3) | **Open by Design** — settled in Stage 3 |
| Contact conditions (#6) | **Open by Design** — settled in Stage 3 |

**Conditional-closure constraint (binding):**

1. Closing Stage 2 does **not** mean the candidate core set is **finally adopted**.
2. Closing Stage 2 does **not** mean #3 and #6 are **unnecessary**.
3. Stage 3 **must return to them explicitly** and must **document the decision to include or exclude each**, together with the **physical justification**.
4. If the quantitative formulation reveals that **another input is necessary**, the label "core" on the current set **does not prevent its addition**, provided the **reason for the addition is documented**.

**Nature of this closure:** **provisional and conditional**, not final for `Stability margin` inputs.

**Next.** Proceed to `Collision Avoidance Capability` inputs, carrying #3 and #6 forward as **Stage-3 obligations**.

### C.8 — Stage 2: `Collision Avoidance Capability` — provisional stage closure (conditional)

**Status:** Stage 2 closed **provisionally and conditionally** for `Collision Avoidance Capability` — **not** a final adoption of its inputs. `Sigma_hat_loc` (#8) and `predictive horizon` (#16) recorded as **Open by Design** and carried forward as **Stage-3 obligations**.

**Candidate core input set (identified, not finally adopted):**

| Element | Classification | Role |
|---|---|---|
| Rover position (#7) | Candidate core | Determines spatial relation between rover and obstacles |
| Known obstacles (#13) | Candidate core | Determines the bodies against which avoidance is assessed |
| Stopping distance (#14) | Candidate core — derived | Estimates the distance required to halt motion |
| Maneuvering capability (#15) | Candidate core — derived | Determines whether an avoidance maneuver is feasible within motion and environmental constraints |

**Left open (Open by Design):**

| Element | Status |
|---|---|
| `Sigma_hat_loc` (#8) | **Open by Design** — how position uncertainty enters avoidance-margin assessment is settled in Stage 3 |
| Predictive horizon (#16) | **Open by Design** — temporal scope of assessment settled in Stage 3 |

**Reservation on #14 (binding):** `Stopping distance` is **not** to be read as an input independent of motion conditions. It is a **derived value** depending on velocity, deceleration, and **motion-response assumptions**. Stage 3 **must record the sources of these assumptions and their validity limits**. The presence of velocity here does **not** automatically settle its status in `Stability margin`; the necessity of an input is settled **per measure** according to that measure's physical model.

**Two additional binding constraints:**

1. **#8 is not excluded.** Deferring it does **not** mean position uncertainty is irrelevant to avoidance. It must **not** be assumed that `Sigma_hat_loc` alone is sufficient to represent uncertainty in the **spatial relation with the obstacle**.

2. **#13 means obstacles known to the system within the declared coverage scope**, and does **not** establish that the space is free of undetected obstacles (consistent with v40).

**Conditional-closure constraints (binding):**

1. Closing Stage 2 does **not** mean the candidate core set is **finally adopted**.
2. Closing Stage 2 does **not** mean #8 and #16 are **unnecessary**.
3. Stage 3 **must return to them explicitly** and must **document the decision to include or exclude each**, with justification.
4. If the quantitative formulation reveals that **another input is necessary**, the label "core" on the current set **does not prevent its addition**, provided the **reason is documented**.

**Nature of this closure:** **provisional and conditional**, not final for `Collision Avoidance Capability` inputs. The avoidance equation is **not** fixed.

**Distinction preserved (v40):** no merging with `Stability margin`; each measure retains its own function.

**Next.** Proceed to `LRI` inputs, carrying #8 and #16 forward as **Stage-3 obligations**.

### C.8 — Stage 2: `LRI` — inputs and provisional stage closure (conditional)

**Status:** Stage 2 closed **provisionally and conditionally** for `LRI` — **not** a final adoption of its evidence types. Evidence measurement, sources, and dependencies deferred to Stage 3.

**Sub-question settled — `#7` is not a direct input to `LRI`.** `LRI` does **not** measure position itself; it assesses the **reliability of the position-estimation process** through operational evidence. Entering the position value as evidence of its own reliability would **conflate the output of the estimation process with the evidence that permits assessing the reliability of that process**.

**Input classification (adopted):**

| Element | Classification | Interpretation |
|---|---|---|
| Rover position (#7) | **Not a direct input** | An estimation output, not evidence of its reliability |
| Internal consistency (#9) | Candidate core | Potential operational evidence |
| Map/landmark agreement (#10) | Candidate core | Potential operational evidence |
| Signal/observation quality (#11) | Candidate core | Potential operational evidence |
| Temporal estimation stability (#12) | Candidate core | Potential operational evidence |
| `Sigma_hat_loc` (#8) | **Outside the candidate set** | Not adopted as evidence within `LRI` per prior decisions |

**Three binding constraints preserved:**

1. **Adopting #9–#12 does not mean adopting four independent sources.** Several evidence items may arise from the **same source**; **the source and dependencies of each evidence item must be documented**.

2. **No compensatory aggregation.** Identifying the evidence items does **not** grant permission to aggregate them in a way that lets the strength of one evidence item **hide a critical weakness in another**.

3. **No evaluation-data leakage.** `e(t)` and `s_GT(t)` **must not** be used in `LRI`'s operational computation; they remain in the **evaluation layer** per Review B.

**Status of #8 (preserved, not expanded):** `Sigma_hat_loc` remains **Potential related input — not adopted as LRI evidence**. It is **not** converted at this stage into a new open obligation, preserving the prior decision **without expanding the review's scope**.

**Conditional-closure constraints (binding):**

1. Closing Stage 2 does **not** mean #9–#12 are **finally adopted** as evidence types.
2. Closing Stage 2 does **not** mean the evidence set is **complete**.
3. Stage 3 **must return explicitly** to: (a) the **measurement** of each evidence item; (b) the **source** of each evidence item; (c) the **dependencies** among evidence items; (d) the **judgment/aggregation logic** — and must document each with justification.
4. If the quantitative formulation reveals that **another evidence type is necessary**, the "candidate core" label **does not prevent its addition**, provided the **reason is documented**.

**Nature of this closure:** **provisional and conditional**, not final for `LRI` inputs. The judgment logic is **not** fixed.

**Next.** Proceed to `Mission resource margin` inputs — the last measure in Stage 2.

### C.8 — Stage 2: `Mission resource margin` — inputs and provisional stage closure (conditional)

**Status:** Stage 2 closed **provisionally and conditionally** for `Mission resource margin` — **not** a final adoption of its resources. `Thermal` (#19), `communications` (#20), `computation/memory` (#21) recorded as **Open by Design**. Stage 2 is **complete for all five measures**.

**Sub-question settled — time is not a stock resource.** `Energy` is a **stock resource** measurable as available inventory; `time` is **not a material stock**. They must **not** be placed under one concept without distinction.

**Candidate core input set (adopted, not finally):**

| Element | Classification | Role |
|---|---|---|
| Energy (#17) | Candidate core | Available resource from which mission and return consumption can be estimated |
| Time (#18) | Candidate core — **independent temporal dimension** | Determines available time window and time needed for mission completion or return |
| Mission requirements (#22) | Candidate core | **Source for requirement estimation — not a resource** |
| Safe-return path (#23) | Candidate core — **planning output (P)** | Determines the return path from which requirements are derived |
| Return requirement (#24) | Candidate core — **estimate (R)** | Estimated resources needed for return |
| Resource available for return (#25) | Candidate core — **O/E** | Available resource state at return assessment |

**Open by Design:**

| Element | Condition for inclusion (Stage 3) |
|---|---|
| Thermal (#19) | Included if insufficient thermal capability threatens a vital function or the safe state |
| Communications (#20) | Included if loss of communication threatens the ability to return or reach a safe state |
| Computation / memory (#21) | Included if their deficit disables a function necessary for safety |

**Time classification (binding) — three distinct concepts:**

| Concept | Meaning |
|---|---|
| **Available time** | The time window available under declared mission conditions and time constraints |
| **Required time** | The estimated time to complete the mission or execute safe return |
| **Time margin** | The relation (difference, per a later quantitative formulation) between the available window and the required time |

This does **not** mean time is treated as an energy stock or that it has a **shared aggregation unit** with energy. A further distinction is required: **remaining clock time** vs. **time actually available to the mission** — the first may be large while mission conditions or constraints impose a **shorter window**.

**Non-compensation constraint (binding):** an energy surplus **must not** compensate for a time deficit, nor the reverse. Distinct resources **must not** be reduced to a single number that hides a **critical deficit** in any one of them.

**Conditional-closure constraints (binding):**

1. Closing Stage 2 does **not** mean the candidate core set is **finally adopted**.
2. Closing Stage 2 does **not** mean #19–#21 are **unnecessary**; their inclusion is governed by the **functional scope rule** (v43) — **not categorically**.
3. Stage 3 **must return explicitly** to: (a) actual resource set; (b) per-resource limits; (c) requirement estimation; (d) inter-resource relations; (e) the inclusion/exclusion decision for #19–#21 with justification; (f) the quantitative relation to `R_mission`/`R_safe_path` — and must document each.
4. If the quantitative formulation reveals that **another resource is necessary**, the "candidate core" label **does not prevent its addition**, provided the **reason is documented**.

**Nature of this closure:** **provisional and conditional**, not final for `Mission resource margin` inputs.

**Stage 2 status — complete for all five measures:**

| Measure | Stage-2 status |
|---|---|
| `Slope angle` | Closed (settled) |
| `Stability margin` | Closed provisionally and conditionally |
| `Collision Avoidance Capability` | Closed provisionally and conditionally |
| `LRI` | Closed provisionally and conditionally |
| `Mission resource margin` | Closed provisionally and conditionally |

**Next.** Stage 3 (Quantitative formulation), carrying forward all **Open-by-Design** obligations and all **conditional-closure** constraints.

### C.8 — Stage 3: Quantitative formulation — general principles

**Status:** General principles of quantitative formulation adopted. Per-measure formulation follows. No unified mathematical framework is imposed across the five measures.

**Methodological correction (binding):** a dynamic or quasi-static model choice is **not** a single decision for all five measures. `Slope angle` is a geometric quantity, `Stability margin` is a mechanical evaluation, and `LRI` is an operational-evidence evaluation. Imposing one model type on them would create a **formal uniformity with no scientific necessity**.

**Three principles adopted (binding):**

1. **Definitional independence does not mean physical independence.** Rover pose may affect more than one measure, and terrain conditions may affect several assessments. But **sharing an input or a causal relation does not permit merging measures into one**.

2. **No unified mathematical form is imposed.** One measure may be numerical, another multi-dimensional, a third evidence-based. The **mathematical form must follow the operational meaning of the measure, not the reverse**.

3. **`Open by Design` is not an open-ended deferral.** Every deferred item carries a **specific question**, a **defined settlement stage**, and a **condition that prevents it from being bypassed without a documented decision**.

**What can be fixed now vs. what is deferred (per measure):**

| Item | Fixed now | Deferred |
|---|---|---|
| Model type | Formulation chosen according to each measure's physical or operational nature | Dynamic / quasi-static for `Stability margin` |
| Representation level | No unified representation imposed | Numerical / qualitative / hybrid per measure |
| Predictive horizon | No unified horizon assumed | `Collision Avoidance Capability` horizon |
| Inter-measure relation | Measures are **definitionally independent**, with **declared interactions permitted** | Nature of interactions and their representation |
| `Open by Design` | Each open item carries a return obligation and justification | Inclusion/exclusion decisions per measure |
| Relation to ground truth | Evaluation only, per Review B | Verification and evaluation tooling details |

**Adopted work order (binding):**

1. Fix the general principles of quantitative formulation.
2. Formulate `Slope angle`.
3. Formulate `Stability margin`, settling #3 and #6.
4. Formulate `Collision Avoidance Capability`, settling #8, #16, #14.
5. Formulate `LRI`, settling #9–#12.
6. Formulate `Mission resource margin`, settling #19–#21, resources, and limits.
7. Consistency check across measures **without merging them**.

**First decision — per-measure formulation independence:** each measure has its **own quantitative formulation**, and the choice of model type, representation level, and time horizon is made **at the level of that measure**, **not** by imposing a unified mathematical framework on the five measures. This decision fixes the limits of the general framework **before** entering any equation.

### C.8 — Stage 3: Decision 1 — per-measure formulation independence (adopted, with declared-sharing clause)

**Status:** Adopted. Each measure has its **own independent quantitative formulation**; model type, representation level, and time horizon are chosen **according to its operational nature**. A measure may **share** a model or mathematical component with another measure **only** under the four conditions below. **No unified framework is imposed**, and **no categorical prohibition of sharing** is imposed either — sharing is **declared and justified, never assumed**.

**Adopted rule (binding):**

> Each measure has its independent quantitative formulation, and model type, representation level, and time horizon are chosen according to its operational nature. Two or more measures **may** share a specific model or mathematical component, **provided** the sharing is **declared**, **scientifically justified**, and **scoped**, while preserving the **independence of each measure's definition, function, and outputs**.

**Four conditions for sharing (binding):**

1. **Scientific justification** — similarity in the nature of the problem or a mathematical necessity, **not** merely that the measures share inputs.
2. **Defined scope** — sharing is in a **sub-model, a computation mechanism, or a mathematical representation**; sharing of the **entire framework is not assumed**.
3. **Output independence** — sharing does **not** permit merging measures or treating one as a substitute for another.
4. **Reviewability** — the reason for sharing, its scope, and its effects are **documented before** it is adopted in the formulation.

**Worked example (binding illustration):** `Slope angle` and `Stability margin` sharing terrain data (#1) does **not** justify sharing a single computational model — the first derives **surface slope**, the second evaluates **torque margin**. Any mathematical sharing between them requires an **independent justification**.

**Status of Decision 1:** **Closed.** Next: `Slope angle` formulation.

### C.8 — Stage 3: `Slope angle` — Question A settled (representation level)

**Status:** Settled. Representation level for `Slope angle` is **numerical + spatial distribution + critical local condition**. **No temporal dimension** is added at this stage.

**Methodological correction (binding):** the spatial distribution is **not** tied exclusively to the rover's actual footprint. Tying the measure's definition to rover size or wheel geometry **before those are settled** would make the definition **dependent on an undecided parameter**. The footprint may serve as **one experimental evaluation scope later**, but is **not a definitional condition**.

**Adopted representation (binding) — three components:**

| Component | Meaning |
|---|---|
| **Numerical** | A local slope value, or a value representative of a **declared evaluation patch** |
| **Spatial distribution** | The slope distribution **within the declared evaluation patch** |
| **Critical local condition** | Retention of **critical-slope regions** — they must **not** be hidden by an averaged patch value |

**Rejected at this stage:** adding a **temporal dimension**. Not because it is invalid, but because it would introduce a **dependence on a motion model not yet settled**, violating per-measure formulation independence (Decision 1).

**Consequence (binding):** an averaged slope value **alone is not a sufficient output** of `Slope angle`; the critical local condition must be reported alongside it.

**Next:** Question B (measurement reference).

### C.8 — Stage 3: `Slope angle` — Question B settled (measurement reference)

**Status:** Settled. Measurement reference is **point-local gravity vector**; display/aggregation reference is **patch-level reference**. The two are **distinguished** and neither substitutes for the other.

**Methodological correction (binding):** the measurement reference and the display/aggregation reference are **not to be conflated**. Point-local gravity is the **physical reference for computing surface slope at each measurement position**; the patch-level reference is a **unified reference for display, comparison, and aggregation**, derived from the **declared gravity model** of the patch. The patch reference is **not a substitute** for local measurements, and aggregation **must not** hide changes in gravity direction within the patch.

**Adopted decision (binding):**

| Item | Decision |
|---|---|
| Measurement reference | **Point-local gravity vector** |
| Display / aggregation reference | **Patch-level reference** |
| Relation between them | The aggregation reference **does not replace** local measurements |
| Gravity variation within the patch | **Retained** if it is **significant** relative to the required measurement accuracy |
| Definition of local horizontal | The plane **perpendicular to the local gravity vector** |
| Gravity-model update | Changes the **accuracy of the vector estimate**, **not** the geometric definition |

**Additional binding constraint:** if the change in gravity direction within the patch is **non-negligible** relative to the required measurement accuracy, a **single representative vector must not be assumed sufficient**; the **spatial variation must be retained**, or the **patch must be divided** into suitable sub-scopes.

**Local horizontal — binding definition:** *"The local horizontal plane is the plane perpendicular to the local gravity vector."* The **geometric definition is fixed**; the **gravity model used to estimate the vector is updatable**; updating the model changes the **accuracy of the direction estimate**, **not** the meaning of the local horizontal plane. A uniform gravity direction over the lunar surface is a **model assumption**, **not** part of the definition.

**Status of Questions A and B:** **Closed.** Next: Question C (relation to `Stability margin`).

### C.8 — Stage 3: `Slope angle` — Question C settled (relation to `Stability margin`)

**Status:** Settled. The relation is a **declared usage relation with explicit limits**, **not** a derivation relation and **not** an exclusive dependency.

**Terminological correction (binding):** `Slope angle` is **not** to be described as an absolutely "necessary" input; mechanical formulations of stability margin **may** use surface geometry **directly** without invoking an independent slope-angle variable. The adopted formulation is therefore:

> **`Slope angle` is an explicitly identified terrain-related input to the `Stability margin` formulation, but it is neither sufficient on its own nor assumed to be the only representation of terrain effects.**

**Consequences (binding):**

1. Slope angle is a **declared input** in the relation between the two measures.
2. It is **not sufficient alone** to derive `Stability margin`.
3. It is **not assumed to be the only input** representing terrain effects.
4. A mechanical formulation using **surface geometry directly** is **not prohibited**, provided it is **justified** when `Stability margin` is formulated.
5. The directional relation `Slope angle → Stability margin` is **a usage relation, not an exclusive mathematical dependency**.

**Deferred to the `Stability margin` step (binding return obligation, not an open-ended deferral):**

| Deferred item | Status |
|---|---|
| Mechanism of insertion (linear / non-linear, threshold / distributional) | Deferred to `Stability margin` formulation |
| Mechanical formulation and its detailed inputs | Deferred to `Stability margin` formulation |
| Support geometry | Deferred — explicit return obligation |
| Contact conditions | Deferred — explicit return obligation |
| Mass distribution / center of gravity | Deferred — explicit return obligation |
| Any additional input the mechanical formulation reveals as necessary | Deferred — explicit return obligation |

**Non-finality of the listed inputs (binding):** the list above is **not** declared final, and the three named inputs are **not** declared sufficient.

**Status of the three `Slope angle` framework questions (A, B, C):** **Closed.** Next per the adopted work order: `Stability margin` formulation, including the settlement of #3 and #6.

### C.8 — Stage 3: `Stability margin` — Question A settled (model type)

**Status:** Settled. **Quasi-static formulation** is adopted as the **initial basis**, with a **conditional dynamic extension**. **Slip is treated within the contact/friction model — not as a dynamic correction.**

**Mechanical correction (binding):** the statement that a quasi-static model "fails at slip" is **incorrect**. Slip is **not necessarily a dynamic phenomenon** — it may occur in a quasi-static state as well, and a dynamic correction **does not automatically address slip**. Three distinct matters must therefore be **separated**:

| Matter | Meaning |
|---|---|
| **Quasi-static stability** | Evaluation of the stability margin under the assumption of force/moment equilibrium, or neglect of inertial effects |
| **Dynamic stability** | Evaluation of the effect of acceleration and dynamic forces/moments |
| **Contact / slip state** | The contact and friction state — **independent** of the choice between quasi-static and dynamic model |

**Adopted formulation (binding):**

> Adopt a **quasi-static formulation** as the initial basis, with a **dynamic extension** kept as a **declared option conditional on representing acceleration and dynamic forces**. **Slip is not treated as a mere dynamic correction**; it is handled **within the contact and friction model**.

**Consequences (binding):**

1. The quasi-static formulation is the **initial basis** and does **not** claim completeness.
2. The dynamic extension is **declared and conditional** — it requires a **representation of acceleration and dynamic forces** before adoption.
3. **Slip** is a **contact/friction matter** and is **not** resolved by the quasi-static / dynamic distinction.
4. Adopting the quasi-static basis now **does not** mean the hybrid formulation is complete, and does **not** settle #6.

**Status of `Stability margin` questions:** A **closed**; B and C **open**. Next: Question B (tipping axes).

### C.8 — Stage 3: `Stability margin` — Question B settled (tipping axes)

**Status:** Settled. Tipping axes are handled via **body-fixed reference axes** for description and comparison **plus configuration-dependent tipping axes** derived from support geometry and contact. The reference axes **do not substitute** for the actual axes.

**Mechanical distinction (binding):**

| Axis type | Role |
|---|---|
| **Body-fixed reference axes** | Geometric axes attached to the rover body, used for **description and comparison** |
| **Configuration-dependent tipping axes** | **Actual tipping axes**, derived from the **support-point and contact geometry at the current configuration** |

**Consequences (binding):**

1. Reference axes **do not replace** actual tipping axes.
2. Use of reference axes **must not** hide a possible tip-over about an axis **not represented** among them.
3. The handling of multiple tipping axes must remain **consistent with the no-merge decision** — aggregation **must not** hide a critical boundary violation **on any single axis**.

**Question B.1 — critical boundary per axis (settled):**

> The critical stability boundary **may differ** across tipping axes, depending on support geometry, contact configuration, and applicable mechanical conditions. **Equality of critical boundaries across axes must not be assumed without justification.**

**Consequences (binding):** differing boundaries **are permitted**; they are **not assumed** to differ necessarily; a **uniform boundary is not adopted without mechanical justification**; **numerical values and the method of computing boundaries are deferred** to the detailed mechanical formulation.

**Question B.2 — multi-axis verification (settled):**

> Stability assessment **must account for all mechanically relevant tipping axes** arising from the current support configuration. Any aggregation across axes **must preserve critical boundary violations**, and a **safe result on one axis must not compensate for a critical violation on another**.

**Consequences (binding):** multi-axis verification is **mandatory**; actual axes are determined **by support and contact configuration**; **no compensation** between axes when a critical violation exists.

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| Difference of critical boundaries | **Permitted**; equality **not assumed** without justification |
| Number of axes | **All mechanically relevant axes** |
| Verification | **Multi-axis** |
| Aggregation | **Must not hide** a critical violation on any single axis |
| Numerical values and computation method | **Deferred** to the detailed mechanical formulation |

**Status of `Stability margin` questions:** A, B **closed**; C **open**. Next: Question C (#3 and #6).

### C.8 — Stage 3: `Stability margin` — Question C settled (#3 speed, #6 contact conditions)

**Status:** Settled at the **level of structural principles**. The **numerical model** — friction equation, slip model, contact-point computation method — remains **deferred** to the detailed mechanical formulation (next step).

**#3 Rover speed — settled (binding):**

> Rover speed **may contribute** to the quasi-static formulation through **explicitly justified** contact, friction, or slip-related models. In the dynamic extension, **acceleration and other relevant inertial effects** determine the dynamic contributions. **Speed and acceleration must not be treated as interchangeable inputs.**

**Roles distinguished (binding):**

| Context | Role of speed |
|---|---|
| Quasi-static | May enter through the **contact / friction / slip model**, **if justified** |
| Dynamic | Enters as part of the kinematic state, but **inertial forces are tied to acceleration** and dynamic effects |
| General constraint | Speed alone **must not** substitute for acceleration |

**Residual openness (binding):** whether speed is **necessary or optional** in the quasi-static formulation is **not yet settled** — it depends on the **contact model** to be adopted.

**#6 Contact conditions — settled (binding) — four principles:**

| # | Principle | Meaning |
|---|---|---|
| 1 | **Friction** | **Must not be reduced** to a constant value **without physical or empirical justification**. A constant coefficient **may** be used if the **model scope and conditions justify it**. |
| 2 | **Slip state** | An **independent element** of the contact model — **not** a mere dynamic correction. |
| 3 | **Contact points** | Determined by **rover configuration, support geometry, and current contact conditions**; they **may change** during motion or configuration change. |
| 4 | **Contact-state validity** | The validity of a **previous contact-point set must not be assumed** after the support configuration changes, **without re-evaluation**. |

**Limits of this settlement (binding):** what is settled now is the **structural requirements of the inputs**. **Not** adopted at this stage: a friction equation, a slip model, or a contact-point computation method — **all deferred** to the detailed mechanical formulation.

**Status of the three `Stability margin` framework questions (A, B, C):** **Closed.** #3 and #6 **settled at the level of structural principles**. Next: detailed mechanical formulation of `Stability margin`.

### C.8 — Stage 3: `Stability margin` — detailed mechanical formulation — Question A settled (order of construction) and Question B settled (quantitative representation structure)

**Status:** Both settled. **Order of construction** fixed; **representation structure** adopted as a **structural decision about representation**, **not** a decision about the mathematical formula of the margin.

**Question A — order of construction (settled, binding):** the general formulation precedes the contact-model choice, **not only** to avoid imposing a mathematical form in advance, but to **preserve the independence of the measure's definition from the model used to compute it**. The adopted order is:

1. Define the **mechanical quantity** that `Stability margin` represents.
2. Fix its **relation to the actual tipping boundaries**.
3. Fix **how the margin is represented per axis**.
4. Fix the **role of forces, moments, and support geometry**.
5. Choose the **contact and friction model** that supplies the required inputs.
6. Fix the **computation and verification method**.

**Consequence (binding):** `Coulomb friction` or `friction cone` is **not chosen before** the requirements the contact model must serve are known.

**Question B — quantitative representation structure (settled, binding):** representation is a **set of independent margins per relevant tipping axis**:

$$\mathbf{M}_{stab} = \begin{bmatrix} M_1 \\ M_2 \\ \vdots \\ M_n \end{bmatrix}$$

where $M_i$ is the **stability margin associated with actual tipping axis $i$**, and $n$ is the **number of mechanically relevant axes in the current support configuration**. **Each axis has its own critical boundary**, which may differ from other axes' boundaries.

**Explicit non-definition (binding):** $M_i$ is **not** defined at this stage as a **moment difference**, a **moment ratio**, or a **geometric distance**. These are **possible formulations**, **not necessarily equivalent** — the choice is **deferred**.

**Sign and meaning constraint (binding):** it is **not sufficient** to name the output a "vector" — the **sign and mechanical meaning of each component must be consistent** with the earlier stability decision, **while the computation method remains open**.

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| Order of formulation | **General formulation first**, then the contact model |
| Quantitative representation | **A set of independent margins per axis** |
| Definition of $M_i$ | **Deferred** |
| Moment ratio | **Not adopted** |
| Distance in state space | **Not adopted** |
| Aggregation | **Must not hide** a critical violation on any single axis |

**Nature of this decision (binding):** it is a decision about the **structure of representation**, **not** about the **mathematical formula of the margin**.

**Status of `Stability margin` questions:** A, B **closed**; next: **definition of $M_i$**.

### C.8 — Stage 3: `Stability margin` — conceptual definition of $M_i$ settled (boundary-referenced mechanical margin)

**Status:** Settled at the **conceptual level**. No **mathematical form** is imposed — $M_i$ is **not** a moment difference, a moment ratio, or a geometric distance at this stage.

**Conceptual correction (binding):** a distinction must be drawn between two things: (a) $M_i$ being **tied to the tipping boundary** — required for the definition of the margin; (b) $M_i$ being **necessarily a relative quantity** — a **mathematical choice not yet settled**. The claim that an absolute quantity makes inter-axis comparison impossible is **not accurate**: it is possible to have independent moment margins per axis, each with its own critical boundary, and to evaluate each margin **against its own boundary** **without** converting the original quantity into a ratio. The **difference of critical boundaries** across axes does **not force** a relative formula — it forces the **acceptance criterion of each axis to be tied to that axis's own boundary**.

**Adopted concept (binding):** *boundary-referenced mechanical margin*. $M_i$ is the **amount by which the current mechanical state departs from the actual tipping boundary of axis $i$**, while **preserving its tie to that axis's own boundary**. Conceptually:

> $M_i$ = margin of the current mechanical state relative to the critical tipping boundary of axis $i$.

This is **not a computational equation** and **does not** fix whether the margin is a moment difference, a ratio, or a geometric distance.

**Consequences (binding):**

1. The margin has **no meaning without a specified reference tipping boundary**.
2. **Each axis has its own reference boundary**.
3. The **sign** must express the **side of the boundary** on which the state lies, according to a **unified convention**.
4. Margins are **not required to be numerically directly comparable across axes** before an appropriate computational formula is adopted.
5. **Aggregation must not hide** a critical violation on any single axis.

**Adopted decision (binding) — summary:**

| Option | Evaluation |
|---|---|
| A — absolute quantity independent of the boundary | **Conceptually rejected** as a definition of the margin |
| B — quantity tied to the tipping boundary | **Accepted after modification** (boundary-referenced mechanical margin) |
| C — dual quantity | **Not necessary** at this stage |

**Nature of this decision (binding):** it settles the **physical meaning** of $M_i$ **without** imposing a mathematical form. Whether the computational formula is a difference, a ratio, or a distance remains **deferred**.

**Status of `Stability margin` questions:** conceptual definition of $M_i$ **closed**. Next: the **computational form** of $M_i$ (difference / ratio / distance / other) and its **sign convention**.

### C.8 — Stage 3: `Stability margin` — two foundational questions settled (per-axis formula variation; sign convention)

**Status:** Both settled. **Neither** decision adopts a computational formula (moment difference, moment ratio, geometric distance). They **constrain the choice** of the formula.

**Foundational Question 1 — per-axis formula variation (settled, binding):** the computational formula **may differ across tipping axes** if the **mechanical nature requires it**, **provided the justification is documented**. Binding constraint:

> Differences in computational formulation across tipping axes **must preserve the same conceptual meaning of `Stability margin`** and the **same safety interpretation of its sign**.

**Consequences (binding):** differing equations **do not permit** the margin to represent a **mechanical resistance** on one axis and a **non-equivalent geometric distance** on another **without proving consistency of meaning**. **Independent verifiability per axis** is preserved, and a **critical violation must not be hidden**.

**Foundational Question 2 — sign convention (settled, binding):**

| Sign | Meaning |
|---|---|
| $M_i > 0$ | The state lies on the **safe side** of the tipping boundary |
| $M_i = 0$ | The state is **at** the critical tipping boundary |
| $M_i < 0$ | The state has **crossed the calculated stability boundary** under the adopted mechanical model |

**Meaning constraint (binding):** a **negative** value does **not** mean the rover has **actually tipped over**; it means the state has **crossed the calculated stability boundary**. **Actual tip-over remains an independent empirical outcome**.

**Additional constraint (binding):** every **axis-specific** model **must preserve this convention**, **even if** its computational formula differs.

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| Formula across axes | **May differ** with mechanical justification |
| Consistency of meaning | **Mandatory** across all axes |
| Positive | Safe side of the boundary |
| Zero | At the tipping boundary |
| Negative | Crossed the calculated stability boundary |
| Actual tip-over | **Independent empirical evaluation** |

**Nature of this decision (binding):** these two decisions **do not adopt** a computational formula; they **set the conditions for choosing** one.

**Status of `Stability margin` — foundational questions:** **Closed.** Next: examination of the candidate computational formulas themselves.

### C.8 — Stage 3: `Stability margin` — computational formula deferred; seven acceptance conditions adopted

**Status:** The computational formula is **not adopted** at this stage. Option (b) adopted: **defer the choice**, and **fix the conditions any future formula must satisfy**. **Not an arbitrary deferral** — a **methodological decision** preventing a stable conceptual definition from being converted into a **mechanically unjustified equation**.

**Mechanical reason (binding) — why no base formula is adopted now:** `Stability margin` is tied to the tipping boundary, but **how that boundary is represented mechanically is not yet settled**. A **moment difference** assumes the resistance and tip-over moments about the axis in question can be determined; a **moment ratio** adds a dependence on a denominator that must be defined and valid; a **state-space distance** requires defining the state space and a mechanically meaningful metric. Choosing any of them now would **precede** the requirements the formula must satisfy.

**Seven acceptance conditions (binding):**

| # | Condition | Meaning |
|---|---|---|
| 1 | **Boundary correspondence** | The formula represents the relation between the current mechanical state and the **actual tipping boundary of the axis** |
| 2 | **Sign consistency** | Satisfies the adopted convention: $M_i > 0 \Rightarrow$ safe side; $M_i = 0 \Rightarrow$ critical boundary; $M_i < 0 \Rightarrow$ boundary crossed |
| 3 | **Mechanical validity** | Based on a **justified mechanical model**, **not** a formal mathematical transformation |
| 4 | **Axis-specific validity** | Valid for the **specific axis** and preserves **differences of boundaries across axes** where they exist |
| 5 | **Critical-violation preservation** | The formula and any later aggregation **must not hide** a critical violation |
| 6 | **Computability** | Computable from **operational inputs or declared estimates**, with **documented sources and validity limits** |
| 7 | **Independent empirical evaluation** | **Does not conflate** crossing the calculated boundary with the rover's **actual tip-over** |

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| Base formula | **Not adopted** at this stage |
| Moment difference | **Candidate, not adopted** |
| Moment ratio | **Candidate, not adopted** |
| State-space distance | **Candidate, not adopted** |
| Formula acceptance conditions | **Adopted now** |
| Formula choice | **Deferred** until the mechanical requirements are complete |

**Nature of this decision (binding):** deferring the formula is **not arbitrary** — it is a methodological decision preventing a stable conceptual definition from being converted into a mechanically unjustified equation.

**Status of `Stability margin`:** computational formula **deferred by design** with binding acceptance conditions. Next: **mechanical requirements** — how the tipping boundary is represented mechanically, and the forces/moments/support geometry that must be characterized before a formula can be chosen.

### C.8 — Stage 3: `Stability margin` — order fixed: mechanical definition of the tipping boundary first

**Status:** Settled. The next step is the **mechanical definition of the tipping boundary** — fixing the **mechanical condition at which the rover is deemed to have reached the tipping boundary** about a given actual axis. **Not** the equation of the boundary in isolation from forces and support geometry.

**Conceptual correction (binding):** the phrase "forces and geometry are inputs to determining the boundary" must **not** be read as if they come **after** the boundary is fully defined; the mechanical boundary **cannot be defined in isolation** from support geometry and the acting-force state. The correct order is: **fix the condition for reaching the boundary first**, then **fix the variables needed to represent it**.

**Three concepts distinguished (binding):**

| Concept | Meaning |
|---|---|
| **Support configuration** | The contact/support point configuration from which the **actual tipping axes** arise |
| **Mechanical equilibrium** | Force/moment equilibrium in the current state, per the quasi-static model or its dynamic extension |
| **Tipping boundary** | The boundary at which the state **loses the capacity to maintain stability** about a given tipping axis, per the adopted model |

**Non-equivalences (binding):**

1. **Loss of a single contact point is not automatically equivalent to actual tip-over** — the support configuration may change **without** tip-over occurring.
2. The condition for reaching the boundary is **not assumed** to be **always** "zero resistance moment" — this is **not fixed before** the contact model and forces are determined.

**Required outputs of this step (binding):**

1. A **clear mechanical definition** of reaching the tipping boundary.
2. The **relation between the boundary and the actual tipping axis**.
3. A decision on whether the boundary is tied to **loss of equilibrium**, to a **change in support state**, or to a **composite mechanical condition**.
4. Keeping the **computational formula of $M_i$ open**.
5. **Not adopting** the friction model or moment equations **before** the requirements are known.

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| Order of work | **Mechanical boundary first** |
| Subject of settlement | **The condition for reaching the tipping boundary** |
| Support geometry | Its requirements are **derived from the boundary definition** |
| Forces and moments | Their requirements are **derived from the boundary definition** |
| Final equation | **Deferred** |

**Status of `Stability margin`:** order fixed — **mechanical tipping-boundary condition first**; the computational formula remains **open**. Next question: **is reaching the tipping boundary defined as loss of a stable equilibrium about the tipping axis, or is a broader mechanical condition permitted — one that may include stability limits reached before loss of equilibrium?**

### C.8 — Stage 3: `Stability margin` — structure of the tipping-boundary condition settled (composite boundary permitted, not presumed)

**Status:** Settled. Option (c) adopted with a **controlling qualification**: the tipping boundary is **not** adopted as **necessarily** consisting of several conditions; what is adopted is that its definition **permits a composite conditional structure if mechanical analysis proves it necessary**. This preserves openness **without** turning "composite condition" into an **a priori mechanical assumption**.

**Evaluation of the options (binding):**

| Option | Evaluation |
|---|---|
| (a) Loss of stable equilibrium | **Too narrow** at this stage — may not capture stability limits tied to a change in support or contact state |
| (b) Broader mechanical condition | Acceptable in direction, but "any unsafe state" is **not an operational definition** before its conditions are specified |
| (c) Declared composite condition | **Best**, if formulated as a **permitted structure**, **not** a **pre-assumed set of conditions** |

**Adopted formulation (binding):**

> The mechanical tipping boundary is defined through an **explicitly specified mechanical boundary condition** for each actual tipping axis. This condition **may be represented by a single mechanical criterion or by a composite set of mechanically justified conditions**. **No specific constituent condition is adopted at this stage.**

**Four constraints (binding):**

1. **Each actual tipping axis has a specified boundary condition.**
2. The condition **may be single or composite**.
3. **No condition is included** without a **clear mechanical justification** and a **declared relation to reaching the stability boundary** about the axis.
4. It is **not assumed** that **every** change in support or contact means the tipping boundary has been reached.

**Separation constraint (binding):** the tipping boundary must be kept **separate from other hazards such as slip**. Slip may affect the stability state or change contact conditions, but it is **not automatically synonymous with tip-over**. Including it within a **composite boundary condition** requires a **separate mechanical justification**.

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| Structure of the boundary condition | **Composite permitted, not presumed** |
| Constituent conditions | **Not adopted** at this stage |
| Relation to slip | **Separate**; inclusion requires independent mechanical justification |

**Status of `Stability margin`:** structure of the tipping-boundary condition **closed**; **constituent mechanical conditions not yet adopted**. Next: examination of **loss of equilibrium about the tipping axis** as the **first candidate** condition, then **change in support/contact state** as **independent candidates**.

### C.8 — Stage 3: `Stability margin` — order of candidate-condition examination settled

**Status:** Settled. Candidate conditions are examined **independently**, one at a time, **without pre-selection**. Examination is **not** choosing the first candidate; it is assessing whether a candidate is **valid as a standalone boundary condition**, **valid as a possible component in a composite condition**, or **insufficient**.

**Adopted examination order (binding):**

1. **Loss of equilibrium about the tipping axis** — first.
2. **Change in support / contact state** — second.
3. **Slip** — third, under the adopted separation constraint.

**Methodological clarification (binding):** the three candidates are **not** examined together, to avoid **false coherence** between distinct phenomena and to preserve **one question at a time**.

**Conceptual clarification (binding) — not all "loss of equilibrium" is the same:** the following must be **distinguished**, and **not merged** before deciding whether **both** are needed to define the tipping boundary:

| Concept | Meaning |
|---|---|
| **Existence of a mechanical equilibrium** | Whether an equilibrium state about the tipping axis is **possible** in the first place |
| **Stability of that equilibrium under small perturbation** | Whether an existing equilibrium state **survives a small perturbation** |
| **Capacity to maintain posture without incipient tipping motion about the axis** | Whether the rover can hold its configuration **without initiating tipping motion** about the axis |

**Binding consequence:** an **instantaneous equilibrium may exist while being unstable**; **proving force/moment balance alone is not sufficient to judge stability**.

**Status of `Stability margin`:** examination order fixed; candidate 1 (loss of equilibrium) is the first subject of examination. Next: **what exactly is meant by "loss of equilibrium"** — is it loss of the **existence of a possible equilibrium** about the tipping axis, or loss of **stability of an existing equilibrium state under perturbation**? These are **not** to be conflated before deciding whether both are needed to define the tipping boundary.

### C.8 — Stage 3: `Stability margin` — candidate 1 (loss of equilibrium) split into two independent candidates

**Status:** Settled. Option (d) adopted: **equilibrium existence** and **equilibrium stability** are examined as **two independent candidates**, **not merged**. Merging them now would turn a **genuine mechanical difference** into a composite condition **before the need is established**.

**Two independent candidates (binding):**

| Candidate | Mechanical question | What is to be established |
|---|---|---|
| **A — Equilibrium existence** | Does a possible mechanical equilibrium state about the axis **exist**? | **Possibility** of achieving equilibrium |
| **B — Equilibrium stability** | Is the existing equilibrium state **stable under small perturbation**? | The state's **capacity to resist perturbation** |

**Two binding qualifications:**

1. **Absence of an equilibrium solution is not necessarily equivalent to the tipping boundary.** It may result from **model assumptions or contact constraints**. The **validity and scope of the model must be examined before** interpreting the absence of a solution as exceeding the stability boundary.
2. **Loss of stability under small perturbation does not necessarily mean the rover has actually begun to tip.** It is a **stability judgment under the adopted model**.

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| Option (d) | **Adopted** |
| Equilibrium existence | Examined as an **independent candidate** |
| Equilibrium stability | Examined as an **independent candidate** |
| Merging the two | **Not at this stage** |
| Which is a standalone condition / composite component / insufficient | **Not yet settled** |

**Status of `Stability margin`:** candidate 1 split into two independent candidates; examination proceeds with **Candidate A (equilibrium existence)** first. Next question: **what is the scope of equilibrium under examination** — equilibrium of forces/moments **in the current contact configuration only**, or also allowing **redistribution of contact forces within the physical constraints of the same contact configuration**?

### C.8 — Stage 3: `Stability margin` — scope of `Equilibrium existence` settled

**Status:** Settled. Option (b) adopted. The scope separates three things: (i) whether equilibrium **can be achieved in the current support configuration**; (ii) **redistribution of contact forces within that configuration**; (iii) **changing the support configuration itself** — which is the subject of **Candidate 2**, **not** this examination.

**Why (b) is the most appropriate (binding):** the existence of a **single** contact-force distribution that fails to achieve equilibrium **does not prove** that equilibrium is impossible. What is required is to examine whether **at least one physically admissible distribution** satisfies the equilibrium conditions **within the current support configuration**. Allowing the support points to change would **alter the mechanical problem** being examined.

**Adopted formulation (binding):**

> **Equilibrium existence is assessed over the set of physically admissible contact-force distributions within the current support configuration. Equilibrium exists if at least one admissible distribution satisfies the required force and moment equilibrium conditions. Changes to the support configuration are excluded from this assessment.**

**Three binding constraints:**

| # | Constraint | Meaning |
|---|---|---|
| 1 | **Existence, not uniqueness** | **Uniqueness** of the contact-force distribution is **not required**; **one** admissible distribution is **sufficient** |
| 2 | **Physical admissibility** | A **mathematical** solution is **not accepted** if it requires **physically impossible** contact forces |
| 3 | **Fixed support configuration** | This examination **does not permit** gaining a new support point or losing an existing one |

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| Scope of equilibrium | **Current support configuration** |
| Redistribution of contact forces | **Permitted** |
| Multiple solutions | **Permitted**; uniqueness is **not required** |
| Detailed physical constraints | **Deferred** to the next step |
| Changing support configuration | **Excluded** from this examination |

**Methodological reservation (binding):** the **existence** of a possible equilibrium solution **does not prove** that the state is **stable under perturbation**. That is **Candidate B**, examined **independently**.

**Status of `Stability margin`:** scope of `Equilibrium existence` **closed**. Next question: **the physically admissible constraints on contact forces** — what constraints must a contact-force distribution satisfy to count as physically admissible?

### C.8 — Stage 3: `Stability margin` — basic physical admissibility constraints on contact forces settled

**Status:** Settled. Option (b) adopted, with a **terminological refinement**: (a) and (c) are **not fully independent** — the **non-negativity of the normal force** is the **mathematical expression** of the **inability of a contact surface to exert a tensile force**. They are therefore adopted as **one rule with two levels**: a **physical principle** and a **mathematical formulation**.

**Constraint 1 — Unilateral contact (binding):**

> A contact surface **can push** but **cannot pull** the rover toward it. The normal component of the contact force at each contact point $i$ satisfies $f_{n,i} \geq 0$.

**Constraint 2 — Geometric admissibility (binding):**

1. Contact forces are applied **only at the actual support points** in the current configuration.
2. **Adding fictitious contact points is not permitted.**
3. **Changing the support configuration during the equilibrium-existence test is not permitted.**
4. Contact-point positions are **tied to rover geometry and terrain surface**.

**Deferred (binding):**

| Constraint | Status |
|---|---|
| Friction and its limits | **Deferred** to the contact-model choice |
| Pressure / material deformation limits | **Deferred** to model specification |
| Friction coefficients | **Not adopted** |
| Coulomb model | **Not adopted** |

**Adopted formulation (binding):**

> **Physical admissibility of contact forces requires unilateral contact (non-negative normal force, with no tensile contact force) and geometric consistency with the existing support configuration. Tangential friction constraints and material/contact deformation limits remain open until the contact model is specified.**

**Important reservation (binding):** $f_{n,i} = 0$ means the **normal force at a contact point vanishes**, but **does not by itself** mean the rover has tipped over or that the support configuration has actually changed. These cases **require independent examination** when **Candidate 2** is studied.

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| Unilateral contact ($f_{n,i} \geq 0$) | **Adopted** |
| Geometric admissibility | **Adopted** |
| Friction constraints | **Deferred** to contact model |
| Material/deformation limits | **Deferred** to model specification |
| Coulomb friction | **Not adopted** |

**Status of `Stability margin`:** basic physical admissibility constraints **closed** — without adopting a friction model. Next: **equilibrium-stability conditions (Candidate B)** — the examination of stability of an existing equilibrium state under small perturbation, following the same independent-examination discipline.

### C.9 — Stage 3: `Stability margin` — physically admissible constraints on contact forces settled

**Status:** Settled. Option (b) adopted, with a unifying terminological adjustment: constraints (a) and (g) are **not independent** — non-negativity of the normal force is the **mathematical expression** of the physical condition that a contact surface cannot exert a tensile force. They are adopted as **one rule with two levels**: a physical principle and its mathematical formulation.

**Why this unification (binding):** treating non-negativity as a separate constraint from unilateral contact would **double-count** the same physical fact. The binding structure is therefore: (1) **Unilateral contact** — the physical principle (the surface can push, not pull); (2) **Non-negative normal force** — its mathematical statement $f_{n,i} \geq 0$ at each contact point $i$.

**Adopted rule 1 — Unilateral contact (binding):**

> A contact surface can **push** but **cannot pull** the rover toward it. At each contact point $i$, the normal component of the contact force satisfies $f_{n,i} \geq 0$.

**Adopted rule 2 — Geometric admissibility (binding):**

| # | Constraint | Meaning |
|---|---|---|
| 1 | Contact forces applied **only** at the actual support points of the **current** configuration | No virtual/assumed contact points |
| 2 | **No** addition of hypothetical contact points | — |
| 3 | **No** change to the support configuration **during** the equilibrium-existence test | Consistent with C.8 |
| 4 | Contact-point positions are **tied** to rover geometry and terrain surface | — |

**Deferred (binding):**

| Constraint | Status |
|---|---|
| Friction and its limits | **Deferred** to contact-model selection |
| Compression / material deformation limits | **Deferred** to model specification |
| Friction coefficients | **Not adopted** |
| Coulomb model | **Not adopted** |

**Adopted formulation (binding):**

> **Physical admissibility of contact forces requires unilateral contact (non-negative normal force, with no tensile contact force) and geometric consistency with the existing support configuration. Tangential friction constraints and material/contact deformation limits remain open until the contact model is specified.**

**Methodological reservation (binding):** $f_{n,i} = 0$ at a contact point means **loss of normal force at that point**; it does **not** by itself mean the rover has tipped over or that the support configuration has actually changed. Those cases require **independent examination** under **Candidate 2**.

**Status of `Stability margin`:** basic constraints on contact forces **closed** without adopting any friction model. Next step: definition of stability under small perturbations.

### C.10 — Stage 3: `Stability margin` — definition of stability under small perturbations settled (conceptual level)

**Status:** Settled at the **conceptual level**. Option (a) adopted. The English formulation and the three binding constraints are adopted **as-is**; no substantive amendment is required.

**Candidate separation (binding):** the formulation preserves the necessary separation between two independent candidates:

| Candidate | Question |
|---|---|
| **A — Equilibrium existence** | Does a **physically possible** equilibrium state exist? (closed in C.8/C.9) |
| **B — Equilibrium stability** | Does an **existing** equilibrium state **retain its stability properties** under **small admissible perturbations**? (this examination) |

**Two refinements adopted (binding):**

| # | Refinement | Meaning |
|---|---|---|
| 1 | **Return to the original state is NOT part of the general definition** | Return is a **stronger** condition (closer to Lyapunov); inserting it now would **narrow** the definition **before** the mathematical framework is chosen |
| 2 | **No pre-set numerical perturbation size** | The phrase `sufficiently small admissible perturbations` does **NOT** fix a numerical magnitude in advance; the magnitude is settled when the model and test conditions are specified |

**Adopted formulation (binding, unchanged):**

> **Equilibrium stability under small perturbations concerns whether a mechanically existing equilibrium state retains its stability properties when subjected to sufficiently small admissible perturbations, under the declared mechanical model and its applicable constraints.**

**Three binding constraints (unchanged):**

| # | Constraint | Meaning |
|---|---|---|
| 1 | **Existing equilibrium** | Equilibrium existence is **not** re-examined here — settled as independent Candidate A |
| 2 | **Admissible perturbations** | Perturbations violating adopted physical constraints (unilateral contact, geometric consistency) are **not** tested |
| 3 | **No premature mathematical commitment** | Linear stability, Lyapunov stability, and practical stability are **not adopted now**, and their equivalence is **not assumed** |

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| Option (a) | **Adopted** |
| English formulation | **Adopted as-is** |
| The three constraints | **Adopted** |
| Return to the original state | **Not imposed** |
| Numerical perturbation magnitude | **Deferred** |
| Choice among linear / Lyapunov / practical stability | **Deferred** |
| Equating instability with actual tipping | **Rejected** |

**Methodological reservation (binding):** instability of equilibrium under a small perturbation **does not equal** actual tipping, and does **not** by itself prove the rover exceeded the tipping threshold under all possible models.

**Status of Candidate B:** the general definition is **closed at the conceptual level**; the mathematical specification and test criteria **remain open**. Next step: **what counts as an admissible mechanical perturbation in this test** — without yet selecting a stability theory.

### C.11 — Stage 3: `Stability margin` — ordering of the physical-nature examination settled; preliminary open classification adopted

**Status:** Settled. Option (a) adopted — the **physical nature** of admissible perturbations is examined **first**. With a small methodological refinement: the physical nature is **not** to be restricted in advance to displacement, velocity, force, or moment as **mutually exclusive** options. A perturbation may be an **imposed displacement**, a **change in the state of motion**, or an **external influence**, and some of these forms may be **mechanically interrelated**.

**Adopted decision (binding):** ordering (a) adopted, with the list treated as a **preliminary, open, non-exhaustive** classification — **not** a final list.

**Adopted preliminary classification (binding, open):**

| Family | Examples | Nature of the perturbation |
|---|---|---|
| **Kinematic perturbations** | Displacement, small positional change | Change in the **geometric or kinematic** state |
| **Dynamic perturbations** | Velocity change, external force or moment | Change in the **state of motion or in the applied influences** |
| **Contact-related perturbations** | Change in contact state **within the existing configuration** | Change in the **interaction state at support points** |

**Binding qualifications on the classification:**

| # | Qualification | Meaning |
|---|---|---|
| 1 | **No mechanical model is presupposed** | The classification does **not** adopt any specific mechanical model |
| 2 | **Non-exhaustive** | It does **not** mean every family will be used in the test |
| 3 | **No family is adopted for testing at this stage** | The classification is a **vocabulary**, not a test plan |

**Governing constraints (inherited from C.9/C.10, binding):**

| # | Constraint | Meaning |
|---|---|---|
| 1 | **Admissible perturbations only** | Every tested perturbation must be consistent with the adopted physical constraints |
| 2 | **No violation of unilateral contact** | No perturbation may assume a tensile force across a contact point |
| 3 | **No violation of geometric consistency** | No perturbation may assume virtual contact points or a change in the support configuration |
| 4 | **No pre-set numerical magnitude** | Magnitude is settled when the model and test conditions are specified |
| 5 | **No premature mathematical commitment** | The nature of the perturbation (bounded, infinitesimal, random, …) is **not** adopted now |

**Three qualifications adopted (binding):**

| # | Qualification | Meaning |
|---|---|---|
| 1 | **No change to the support configuration** | The perturbation **does not permit** adding or removing support points **during** this examination |
| 2 | **Not every dynamic perturbation requires a change in contact force** | A dynamic perturbation may be a perturbation **in the state itself** |
| 3 | **Magnitude, duration, and application conditions** | Remain **deferred** |

**Adopted formulation (binding):**

> **The physical nature of admissible perturbations shall be examined first. Candidate perturbations may include kinematic, dynamic, and contact-related disturbances. This classification is preliminary and non-exhaustive; no perturbation family is adopted for testing at this stage.**

**Status:** the **ordering** of the examination is **closed**; the **final list of perturbations** is **not**. Next step: selecting which family (or families) to specify first for test-condition definition — still **without** selecting a stability theory.

### C.12 — Stage 3: `Stability margin` — Kinematic perturbations selected for first specification

**Status:** Settled. Option (a) adopted — **Kinematic perturbations** are specified first.

**Binding rationale:** the **geometric change** in state can be defined **without** prior commitment to a force model or a friction model. This preserves the **independence of the definition of the perturbation** from the **computational model** to be used later.

**Binding safeguard (adopted):** Kinematic perturbation is **not** equated with an **imposed displacement at a specific point**; doing so would **fix in advance** the application location and the mode of imposition.

**Adopted decision (binding) — scope of the first specification:**

| # | Decision | Status |
|---|---|---|
| 1 | Begin with the **Kinematic** family | **Adopted** |
| 2 | Keep **Dynamic** and **Contact-related** families open | **Adopted** |
| 3 | **No** specific application point adopted | **Adopted** |
| 4 | **No** assumption that the perturbation is restricted to the center of mass or to a contact point | **Adopted** |
| 5 | **No** decision yet on whether the change concerns **orientation only** or **position only** or **both** | **Adopted** |

**Adopted formulation (binding):**

> **Kinematic perturbations shall be examined first as geometric or positional changes relative to an existing equilibrium state. Their specific representation, application location, and affected state variables remain open for independent examination. No particular perturbation mechanism or mechanical model is adopted at this stage.**

**Status:** the **first-specification family** is **closed** (Kinematic); its **content** remains **open**. Next question (inside Kinematic): **the nature of the change itself** — the **overall rover-body pose**, the **relative geometric configuration** of rover components and support points, or **both as independent images**?

### C.13 — Stage 3: `Stability margin` — two independent representations of kinematic perturbations adopted

**Status:** Settled. Option (c) adopted — **both representations as independent**.

**Binding rationale:** this preserves an important **mechanical distinction** without imposing a **mathematical or causal relation** between the two representations **before** the model is specified.

**Adopted representations (binding):**

| Representation | What changes | What is examined |
|---|---|---|
| **Rover-body pose perturbation** | The **overall pose** of the rover body | The effect of a change in the body's **position** or **orientation** on stability |
| **Relative geometric configuration perturbation** | The **relative geometric relations** between rover components and support points | The effect of a change in the **internal configuration** on stability |

**Four binding constraints adopted:**

| # | Constraint | Meaning |
|---|---|---|
| 1 | **Independent examination** | Each representation is examined **independently**; neither is presumed to entail the other |
| 2 | **No premature coupling** | Their representation as a **unified state** is **not** imposed now |
| 3 | **Fixed support topology** | The second representation **does not permit** adding, removing, or substituting support points; it examines **geometric change within the permitted configuration** |
| 4 | **No metric commitment** | No **measure of distance** between states and no **quantitative measure** of change is adopted yet |

**Binding refinement (adopted):** the **independence of the two representations in the examination** does **not** mean their **mechanical independence in reality**; a change in the body pose **may** be linked to a change in the relative configuration. This relation **remains open** for the later model.

**Adopted formulation (binding):**

> **Kinematic perturbations shall be examined through two independent representations: (1) rover-body pose perturbations, and (2) relative geometric configuration perturbations. Each representation shall be examined independently, without presuming mechanical independence or imposing a unified state representation at this stage. Changes to the support configuration remain excluded from this examination.**

**Status:** the two **representations** are **closed**; their **internal content** remains **open**. Next question: **what falls specifically within `Rover-body pose`** — or first examine the **limits of `Relative geometric configuration`**?

### C.14 — Stage 3: `Stability margin` — ordering: Rover-body pose specified first

**Status:** Settled. Option (a) adopted — **Rover-body pose** specified first.

**Binding rationale (adopted):** the strongest reason is **not** merely that this representation is more abstract, but that it allows the **reference description of the body's state** to be established **before** moving to relative geometric relations. This reduces the risk of introducing **assumptions about the rover's structure** into the definition of the kinematic perturbation.

**Five binding limits adopted:**

| # | Limit | Meaning |
|---|---|---|
| 1 | **Rover-body pose specified first** | — |
| 2 | **Relative geometric configuration remains open** | Not settled implicitly |
| 3 | **No assumed rover structure** | No specific number of wheels/legs; no specific architecture |
| 4 | **No decision yet** on reference frame, mathematical representation, or measure of change | Deferred |
| 5 | **Independence in examination does not negate possible mechanical coupling** | Preserved as open |

**Adopted formulation (binding):**

> **Rover-body pose perturbations shall be specified first, before relative geometric configuration perturbations. This ordering establishes the reference description of the rover body's overall state without presupposing a particular rover configuration or mechanical model. Relative geometric configuration perturbations remain independently open for subsequent specification.**

**Status:** the **ordering** is **closed**; the **content of Rover-body pose** remains **open**. Next question (inside Rover-body pose): **the conceptual decomposition into independent dimensions** — position and orientation — examined dimension by dimension **without** necessarily adopting them as separate test perturbations; or **pose as one undivided concept** at this stage?

### C.15 — Stage 3: `Stability margin` — conceptual decomposition of Rover-body pose into position and orientation

**Status:** Settled. Option (a) adopted — **position** and **orientation** as **conceptually distinct dimensions**.

**Binding rationale:** this is the most appropriate separation at this stage; it identifies the **two components of the pose description** **without** automatically converting them into **two separate test perturbations**.

**Adopted dimensions (binding):**

| Dimension | Conceptual meaning |
|---|---|
| **Position** | The **position** of the rover body |
| **Orientation** | The **orientation** of the rover body |

**Five binding constraints adopted:**

| # | Constraint | Meaning |
|---|---|---|
| 1 | **Each dimension examined conceptually on its own** | — |
| 2 | **Not yet adopted as an independent test perturbation** | Deferred |
| 3 | **Mechanical independence is NOT presumed** | Conceptual independence in description and examination is **not** physical independence |
| 4 | **Reference frame / mathematical representation not settled** | Deferred |
| 5 | **No quantitative measure of change adopted** | Deferred |

**Binding clarification (adopted):** no assumption is made that a change in **position** does **not** mechanically affect **orientation**, or vice versa. The independence here is **conceptual in description and examination**, **not** **physical independence**.

**Adopted formulation (binding):**

> **Rover-body pose shall be conceptually decomposed into two distinct dimensions: position and orientation. Each dimension shall be examined separately at the conceptual level, without presuming mechanical independence or requiring separate perturbation tests. Their combined representation and test implementation remain open.**

**Status:** the **conceptual decomposition** is **closed**; the **limits of each dimension** remain **open**. Next question: specify **the conceptual limits of `position` first**, keeping **`orientation` open** for the moment; or specify **the limits of both dimensions together** before detailing either?

### C.16 — Stage 3: `Stability margin` — Position specified first within Rover-body pose

**Status:** Settled. Option (a) adopted, with a **binding correction** to the proposed rationale.

**Binding correction (adopted):** the statement *"orientation depends on position"* is **not mechanically accurate**. The orientation of the rover body **can** be described **without** knowing its position; both are **independent dimensions in description**, even though they are **related when the overall pose is represented**.

**Binding rationale (adopted, corrected):** the strongest reason for starting with **position** is that its **conceptual limits are directly tied to geometric consistency and support-point locations**, two constraints **already settled in C.9 and C.11**.

**Six binding limits adopted:**

| # | Limit | Meaning |
|---|---|---|
| 1 | **Position specified first** | — |
| 2 | **Orientation kept open for the moment** | — |
| 3 | **Specifying position does NOT settle the reference frame** | — |
| 4 | **No specific reference point for the rover body chosen** | — |
| 5 | **Position is NOT assumed to mean the position of a single point only** | — |
| 6 | **This ordering does NOT convert into a mechanical dependency between the two dimensions** | — |

**Adopted formulation (binding):**

> **Position shall be specified first within the conceptual examination of Rover-body pose. This ordering allows its geometric limits to be examined against the established support-consistency constraints before proceeding to orientation. It does not imply that orientation depends on position, nor does it establish a mechanical dependency between the two dimensions. The conceptual limits of orientation remain open.**

**Status:** the **ordering** is **closed**; the **content of Position** remains **open**. Next question (inside Position): **what falls conceptually within the position of the rover body** — before any reference frame, reference point, or measure of change is chosen?

### C.17 — Stage 3: `Stability margin` — conceptual meaning of Position settled; representational choice deferred

**Status:** Settled. Option (d) adopted **in a constrained form**.

**Binding distinction (adopted):** a difference is made between two questions:

| Question | Content | Status |
|---|---|---|
| **Conceptual question** | What do we mean by the position of the rover body? | **Settled** — the body's **spatial location**, as a dimension of its overall pose |
| **Representational question** | Is this location represented by a reference point, a set of points, or the body's spatial extent? | **Deferred** |

**Binding rationale:** this leaves Position **not without content**, and **not** committed to a representation that might impose a structure not yet adopted.

**Five binding limits adopted:**

| # | Limit | Meaning |
|---|---|---|
| 1 | **Position means the spatial location of the rover body** | Conceptual meaning — settled |
| 2 | **It is NOT reduced to the location of a single reference point** | — |
| 3 | **No set of points or geometric extent adopted as the final representation** | Deferred |
| 4 | **No reference point or coordinate frame specified** | Deferred |
| 5 | **Representation choice remains tied to what the mechanical formulation will require later** | — |

**Adopted formulation (binding):**

> **Position refers conceptually to the spatial location of the rover body as a dimension of its overall pose. It is not restricted to the location of a single reference point. Whether this spatial location is represented through a reference point, a set of points, or the body's spatial extent remains open pending mechanical formulation. No reference point, coordinate frame, or mathematical representation is adopted at this stage.**

**Status:** the **conceptual meaning** of Position is **closed**; the **representational means** is **open**. Next question: **the conceptual meaning of Orientation** — or another ordering the examination requires?

### C.18 — Stage 3: `Stability margin` — conceptual meaning of Orientation settled; representational choice deferred

**Status:** Settled. Option (a) adopted, with a **binding linguistic and conceptual refinement**.

**Binding refinement (adopted):** Orientation is **not** to be defined as *"orientation with respect to a reference"* at this stage; that would **insert the reference frame into the definition before it is adopted**. The accurate separation is:

| Level | Content | Status |
|---|---|---|
| **Conceptual meaning** | The **manner in which** the rover body is **oriented in space** | **Settled** |
| **Representational meaning** | How this orientation is described or measured — reference frame, axes, angles, etc. | **Deferred** |

**Six binding limits adopted:**

| # | Limit | Meaning |
|---|---|---|
| 1 | **Orientation means the spatial orientation of the rover body** | Conceptual meaning — settled |
| 2 | **Not reduced in advance to Roll/Pitch/Yaw** | — |
| 3 | **No body axes or reference axes adopted** | — |
| 4 | **No reference orientation from which rotational displacement is measured is assumed** | — |
| 5 | **No mathematical representation or measure of change is settled** | Deferred |
| 6 | **Orientation is NOT assumed mechanically independent of Position** | — |

**Adopted formulation (binding):**

> **Orientation refers conceptually to the spatial orientation of the rover body. Its meaning is distinguished from its mathematical representation: no reference frame, body axes, reference orientation, angular parameterization, or quantitative measure of change is adopted at this stage. Orientation remains conceptually distinct from position without presuming their mechanical independence.**

**Status:** the **conceptual meaning** of Orientation is **closed**; the **representational means** is **open**. Next question: the **two dimensions are conceptually closed** — what is the next step in `Stability margin`?

### C.19 — Stage 3: `Stability margin` — Relative geometric configuration selected as the next step

**Status:** Settled. Option (a) adopted — **relative geometric configuration** specified next.

**Binding rationale (adopted):** the reason is **not** merely to complete the ordering of C.13, but to **preserve the separation** between the **definition of the kinematic perturbation** and the **model** that will compute its mechanical effect.

**Binding limit adopted:** the specification of this representation **shall not** turn into an **assumption that the rover consists of wheels, legs, or support points in a specific arrangement**.

**Adopted first question (binding):** the first question in this stage is:

> **What is meant conceptually by `Relative geometric configuration`?**

i.e., do we mean the **geometric relations between parts of the rover body and the locations of support points** — or is the **scope of the concept wider than that**? This question **must be settled before** selecting the geometric elements that will enter the representation, **with the constraints of C.9 and C.11 remaining in force**.

**Status:** the **next step** is **closed** (relative geometric configuration); the **conceptual scope** is **open**. Next question: **the conceptual scope of `Relative geometric configuration`**.

### C.20 — Stage 3: `Stability margin` — conceptual scope of Relative geometric configuration settled

**Status:** Settled. Option (d) adopted, **with a binding conceptual constraint**.

**Binding conceptual constraint (adopted):** *"all of the above"* does **not** mean combining three kinds of relations into **one assumed structure**. The accurate formulation is an **open scope** that includes **three possible levels**:

| Level | Content | Status |
|---|---|---|
| **1 — Relations among body components** | Internal geometric relations between body components, **without** assuming their number or nature | **Included** |
| **2 — Relations among support locations** | Geometric relations between support locations **within the existing configuration** | **Included** |
| **3 — Relations between body components and support locations** | Geometric relation between the body configuration and its support locations | **Included** |

These are **included levels** within the concept; they are **not mandatory elements** that must all be present in every case.

**Binding distinction (adopted):**

| Concept | Content |
|---|---|
| **Rover-body pose** | The **spatial position and orientation of the body as a whole** |
| **Relative geometric configuration** | The **relative geometric relations within the configuration**, among its components, and between them and support locations |

**Consequence (binding):** **whole-body motion without a change in relative relations** is **not** automatically a perturbation of the second kind. This preserves the **independence of the two representations** (C.13) **without** presuming mechanical coupling or mutual entailment.

**Adopted formulation (binding):**

> **Relative geometric configuration refers conceptually to the geometric relationships within the rover's configuration, including relationships among body components, among support locations, and between body components and support locations. These categories define an open conceptual scope; they do not require all such relationships to be present or represented in every rover configuration. No specific rover structure, component arrangement, support-point topology, reference frame, or mathematical representation is adopted at this stage. The examination concerns changes in geometric relationships within an existing support configuration and does not include changes to the support configuration itself.**

**Status:** the **conceptual scope** of Relative geometric configuration is **closed**; the **geometric elements** to be represented remain **open**. Both independent representations of kinematic perturbations are now **conceptually closed**. Next question: **what is the next step in `Stability margin`?**

### C.21 — Stage 3: `Stability margin` — transition to the Dynamic family

**Status:** Settled. Option (a) adopted — transition to the **Dynamic** family, **with a binding conceptual constraint**.

**Binding rationale (adopted):** the work at this stage is on **building a classificatory vocabulary** of perturbations that may affect `Stability margin` — **not** on building the model that will compute their effect.

**Current state of the classification:**

| Family | Status |
|---|---|
| **Kinematic** | **Conceptually closed** (C.14–C.20) |
| **Dynamic** | **Open** — this stage |
| **Contact-related** | **Deferred** |

**Binding conceptual constraint (adopted):** it is **not** to be assumed in advance that:

| Element | Status |
|---|---|
| Velocity change | Not assumed to be at the same conceptual level as the others |
| Acceleration change | Not assumed to be at the same conceptual level as the others |
| External force | Not assumed to be at the same conceptual level as the others |
| External moment | Not assumed to be at the same conceptual level as the others |

There is a **possible distinction** between a **change in the dynamic state of motion** and the **external mechanical influences** that may cause that change. This distinction is **not** to be settled now; it is to be **part of the definitional question itself**.

**Adopted first question (binding):**

> **What is meant conceptually by `Dynamic perturbation`?**

i.e., **what makes a perturbation Dynamic**, and **what are the limits of this concept compared to Kinematic perturbation**? This question **must be settled before** selecting the variables or influences that will enter the representation.

**Governing constraints (inherited, binding):**

| # | Constraint |
|---|---|
| 1 | **No mechanical model chosen** |
| 2 | **No variables or equations specified** |
| 3 | **No causal relation between perturbations presumed in advance** |
| 4 | **No quantitative measure** |
| 5 | **No assumed rover structure** |
| 6 | **Classification independence is conceptual, not a presumption of physical independence** |

**Adopted decision (binding):**

| Item | Decision |
|---|---|
| Previous step closed | **Kinematic** |
| Next family opened | **Dynamic** |
| First question | **Conceptual definition of `Dynamic perturbation`** |
| Selection of dynamic elements | **Deferred** until the conceptual scope is settled |
| **Contact-related** | **Kept deferred** |

**Status:** the **transition** is **closed** (to Dynamic); the **conceptual scope** is **open**. Next question: **the conceptual definition of `Dynamic perturbation`** and its limits vis-à-vis Kinematic perturbation.

### C.22 — Stage 3: `Stability margin` — conceptual definition of `Dynamic perturbation` settled

**Status:** Settled. Option (c) adopted, **with a binding conceptual constraint** and a **binding terminological refinement**.

**Binding scope adopted:**

| Form | Content | Status |
|---|---|---|
| **1 — Dynamic-state perturbation** | A change in the **dynamic state of motion** of the system | **Included** |
| **2 — External mechanical influence** | A change or perturbation in the **external mechanical influences** applied to the system | **Included** |

These are **two conceptually distinguishable forms included in the classification**; they are **not necessarily physically independent or mutually exclusive**.

**Binding conceptual constraint (adopted):** adopting the two forms does **not** mean:

| # | Non-implication |
|---|---|
| 1 | Every external influence **necessarily** produces a change in the dynamic state |
| 2 | Every change in the dynamic state **necessarily** results from an external influence |
| 3 | The **presence of both forms together** is a **condition** for defining a dynamic perturbation |
| 4 | The **causal relationship** between them has been **settled** |

The classification identifies **two possible sources of perturbation at the conceptual level**; it does **not** build a **causal model** between them.

**Binding terminological refinement (adopted):** the English formulation uses **`conceptually distinguishable forms`** rather than **`independent forms`**; the word *independent* may suggest a **physical independence** that is **not** being assumed.

**Adopted formulation (binding):**

> **Dynamic perturbation encompasses two conceptually distinguishable forms:** **(1) a dynamic-state perturbation — a change in the system's dynamic state of motion; (2) an external mechanical influence — a change or perturbation in the external mechanical influences applied to the system.** **These forms are included as conceptually distinguishable categories. They are neither assumed to be physically independent nor mutually exclusive. No causal relationship between them is presumed at this stage. Neither category requires the presence of the other. Their inclusion does not establish a mechanical model, specify dynamic variables, or determine how either form affects the system's stability.**

**Adopted decision (binding) — summary:**

| Item | Status |
|---|---|
| **Dynamic-state perturbation** | **Included** |
| **External mechanical influence** | **Included** |
| **Causal relationship** | **Not settled** |
| **Physical independence** | **Not presumed** |
| **Mutual exclusivity** | **Not presumed** |
| **Model and variables** | **Deferred** |

**Status:** the **conceptual definition** of `Dynamic perturbation` is **closed**; its **scope of elements** and **representation** remain **open**. Next question: **what falls within the scope of the elements of `Dynamic perturbation`** — before selecting any dynamic variable or representation?

### C.23 — Stage 3: `Stability margin` — classificatory scope of `Dynamic perturbation` elements settled

**Status:** Settled. Option (d) adopted — **open scope organized around general categories**, **with a binding constraint preserving direct linkage to C.22**.

**Binding rationale (adopted):** a distinction is preserved between **closing the conceptual scope** and **closing the list of elements**.

**Adopted structure (binding):**

| Level | Content | Status |
|---|---|---|
| **Level 1 — Conceptual categories** | Categories tied to the two forms adopted in **C.22** | **Closed** |
| **Level 2 — Specific elements within each category** | Remain **open**, without inventory or selection | **Open** |

**Adopted scope (binding):**

| Category | Conceptual scope | Status |
|---|---|---|
| **Dynamic-state-related elements** | Elements related to the **dynamic state of motion** of the system | **Included, not inventoried** |
| **External-mechanical-influence-related elements** | Elements related to **external mechanical influences** | **Included, not inventoried** |

**Binding constraint (adopted):** the two categories **organize the conceptual scope**; they do **not** represent a **closed list** or a **set of mandatory elements**. It is **not** assumed that every possible element must be represented, nor that the two categories **exhaust in advance** all possible forms of dynamic perturbation.

**Binding qualification (adopted):** the separation between the two categories does **not** imply their **physical independence** or their **non-overlap**.

**Adopted formulation (binding):**

> **The conceptual scope of Dynamic perturbation is organized around two open, conceptually distinguishable categories: (1) dynamic-state-related elements — elements related to the system's dynamic state of motion; (2) external-mechanical-influence-related elements — elements related to external mechanical influences. These categories establish an open conceptual scope rather than a closed or exhaustive inventory of elements. No specific variables, physical quantities, or mathematical representations are selected at this stage. The categories do not impose mandatory elements for every case, nor do they imply physical independence, mutual exclusivity, or a predetermined causal relationship.**

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| **General categories** | **Two** |
| **Elements within categories** | **Open and not inventoried** |
| **List exhaustiveness** | **Not presumed** |
| **Element mandatory-ness** | **Not presumed** |
| **Physical relation between categories** | **Not settled** |
| **Variables and representation** | **Deferred** |

**What is closed and what remains open (binding):**

| Item | Status |
|---|---|
| **Classificatory scope** of `Dynamic perturbation` elements | **Closed** |
| **Specific elements** within each category | **Open** |
| **Variable selection / mathematical formulation** | **Not yet entered** |

**Methodological sequence preserved (binding):**

> **Conceptual Definition → Conceptual Scope → Element Selection → Representation**

**Status:** the **classificatory scope** of `Dynamic perturbation` elements is **closed**; the **specific elements** remain **open**. Next question: **what is the next step in `Stability margin`** — proceed within Dynamic, or move to the **Contact-related** family?

### C.24 — Stage 3: `Stability margin` — opening of the `Contact-related` family

**Status:** Settled. Option (a) adopted — **transition to the `Contact-related` family**, with a **binding conceptual constraint** fixed before the first question is opened.

**Binding rationale (adopted):** the initial classification (C.11) consists of three families; the first two are conceptually closed (Kinematic: C.14–C.20; Dynamic: C.21–C.23); the third remains open. Moving to the mechanical model before completing the third family would let the model implicitly participate in defining the classificatory vocabulary — contrary to the adopted sequence.

**Family status (binding):**

| Family | Status |
|---|---|
| **Kinematic** | **Conceptually closed** (C.14–C.20) |
| **Dynamic** | **Conceptually closed** (C.21–C.23) |
| **Contact-related** | **Open; not yet detailed** |

**Binding conceptual constraint (adopted):** a distinction is preserved between:

- **Relative geometric configuration** — change in relative geometric relations within the existing support configuration (C.20).
- **Contact-related perturbation** — change related to the **contact state itself**.

It is **not** assumed that a change in geometric relations necessarily implies a change in contact state, nor the reverse.

**Inherited constraints (binding):** unilateral contact and geometric consistency (C.9, C.11) are preserved.

**First question (adopted):**

> **What is meant conceptually by Contact-related perturbation?**

i.e. what makes a perturbation *Contact-related*, and what conceptual boundaries separate it from Kinematic and Dynamic perturbations. This question selects **no** specific contact cases, contact points, surfaces, or support structure.

**Inherited constraints on the question (binding):**

| Constraint | Status |
|---|---|
| Assumption of a specific rover structure | **Not made** |
| Selection of specific contact elements | **Not made** |
| Mathematical representation / mechanical model | **Not made** |
| Quantitative measure | **Not made** |
| Causal relation between the three families | **Not assumed** |
| Unilateral contact and geometric consistency | **Preserved** |
| Classificatory independence | **Conceptual, not physical** |

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| **Previous step (Dynamic)** | **Closed** |
| **Third family (Contact-related)** | **Opened** |
| **First question** | **Conceptual definition of Contact-related perturbation** |
| **Contact cases and elements** | **Deferred until conceptual scope is settled** |
| **Mechanical model** | **Deferred** |

**Methodological note (binding):** after the three families are closed, an **initial conceptual classification** will be complete — but this will **not** automatically mean that all perturbation dimensions are complete, nor that direct transition to implementation is valid.

**Status:** the `Contact-related` family is **open**; the first question — **conceptual definition of Contact-related perturbation** — is **posed, not yet answered**. Next question: **what is meant conceptually by Contact-related perturbation?**

### C.25 — Stage 3: `Stability margin` — conceptual definition of `Contact-related perturbation`

**Status:** Settled. Option (a) adopted — **Contact-state change** as the starting point of the definition, with the methodological constraints fixed as stated.

**Central question (adopted):**

> **What is meant conceptually by Contact-related perturbation?**

**Binding distinction (adopted):** before selecting a definition, one conceptual distinction is settled: is what is meant the **change in the contact state itself**, or **every geometric or mechanical change that could affect contact**? Option (a) preserves the boundary fixed in **C.24**: the subject of this family is the **contact state itself**, not everything that might affect it.

**Options examined (binding record):**

| Option | Content | Status |
|---|---|---|
| **(a) Contact-state change** | A perturbation related to a change in the **contact state itself** — transition from one contact state to another, or change in the existing state — without assuming the nature or mechanism of that change. The contact state is the defining criterion of the family. | **Adopted as starting point** |
| **(b) Contact-condition change** | A perturbation related to a change in the **conditions governing contact**, whether or not this leads to a change in the contact state. Broader than (a). | **Not adopted at this stage** |
| **(c) Contact-interaction change** | A perturbation related to a change in the **mechanical interaction associated with contact**, not necessarily in the contact state itself. Opens a scope broader than classifying contact states. | **Not adopted at this stage** |
| **(d) Combined conceptual scope** | The family as a conceptual umbrella covering three distinguishable aspects — contact-state changes, contact-condition changes, contact-interaction changes — without assuming physical independence, mutual exclusivity, or that every case requires their conjunction. | **Not adopted at this stage** |

**Binding rationale (adopted):** option (a) preserves the boundary fixed in **C.24**; options (b), (c), and (d) widen the scope before the minimum boundary is settled, contrary to the sequence adopted in **C.23** (Definition → Scope → Element Selection → Representation). It remains possible, **after the definition is closed**, to examine whether contact conditions and mechanical interaction fall within the classificatory scope.

**Distinction from the two preceding families (binding, starting point only):**

| Family | Conceptual criterion |
|---|---|
| **Kinematic** | Change in the kinematic state or in spatial geometric relations |
| **Dynamic** | Change in the dynamic state of motion or in external mechanical influences |
| **Contact-related** | Change related to the **contact state itself**, according to the boundaries this decision settles |

The `Contact-related` row remains **open** — the table is a **starting point**, not a final definition of the third family.

**Continuing methodological constraint (binding) — not determined now:**

| Item | Status |
|---|---|
| Possible contact states or transition types between them | **Not determined** |
| Contact points, surfaces, or their structure | **Not determined** |
| Mathematical conditions or quantitative variables | **Not determined** |
| Mechanical model or causal relations | **Not determined** |
| Mandatory relation between Contact-related and Kinematic or Dynamic | **Not assumed** |
| Unilateral contact and geometric consistency (C.9, C.11) | **Preserved** |

**Status:** the conceptual definition of `Contact-related perturbation` is **settled at its starting point (option a)**; the scope of contact conditions and mechanical interaction is **deferred** until after the definition is closed. Next question: **does the definition remain restricted to contact-state change, or does it require widening after the definition is closed?**

### C.26 — Stage 3: `Stability margin` — sufficiency test of the conceptual boundary; definition of `Contact-related perturbation` closed

**Status:** Settled. Option (a) adopted — **sufficiency of contact-state change**; the conceptual definition of `Contact-related perturbation` is **closed**. The next step is the **classificatory scope** of `Contact-related`, separate from the definition.

**Question (adopted):**

> **Is contact-state change, by itself, sufficient to define the conceptual boundary of Contact-related perturbation?**

**Options examined (binding record):**

| Option | Content | Status |
|---|---|---|
| **(a) Sufficiency of contact-state change** | Retain change in contact state as the **complete defining boundary** of the family. Contact conditions or mechanical interactions do not enter the definition merely because they affect contact; the subject of the perturbation must be the **contact state itself**. | **Adopted** |
| **(b) Contact-state change as the primary criterion, with an open boundary** | Retain contact state as the primary criterion, leaving open the possibility of later inclusion of other aspects if shown necessary. Does not widen the definition now, but does not treat its boundaries as complete. | **Not adopted** |
| **(c) Insufficiency of contact-state change** | Treat contact-state change as insufficient on its own, and open the definition now to include contact conditions or mechanical interaction — i.e. revisit the boundary adopted in C.25. | **Not adopted** |

**Binding rationale (adopted):** C.25 chose contact state as the defining criterion, and no conceptual justification has yet appeared requiring its widening. Introducing conditions and interactions now would return us to a broader scope before the need is established. This preserves the sequence of **C.23** (Definition → Scope → Element Selection → Representation) and prevents mixing the definition with element selection.

**What remains fixed in the test (binding):**

| Constraint | Status |
|---|---|
| Selection of specific contact states | **Not made** |
| Determination of transition types between states | **Not made** |
| Selection of contact points or surfaces | **Not made** |
| Addition of variables or mathematical conditions | **Not made** |
| Causal relation between the three families | **Not assumed** |
| Unilateral contact and geometric consistency | **Preserved** |

**Effect of the decision (binding):**

| Item | Status |
|---|---|
| Conceptual definition of `Contact-related perturbation` | **Closed** (option a; C.25–C.26) |
| Families conceptually closed | **Three**: Kinematic (C.14–C.20), Dynamic (C.21–C.23), Contact-related (C.24–C.26) |
| Next step | **Classificatory scope** of `Contact-related`, separate from the definition |
| Variables, representation, mechanical model | **Deferred** |

**Status:** the conceptual definition of `Contact-related perturbation` is **closed**; the classificatory scope of the family remains **open, not yet determined**. Next question: **what is the classificatory scope of `Contact-related` elements?**

### C.27 — Stage 3: `Stability margin` — classificatory scope of `Contact-related perturbation` elements settled

**Status:** Settled. Option (c) adopted — **open classification around contact-state change**, with a binding constraint: the openness lies at the level of **elements and details**, not in the conceptual definition closed in **C.26**.

**Central question (adopted):**

> **What is the appropriate classificatory scope of contact-state changes?**

**Options examined (binding record):**

| Option | Content | Status |
|---|---|---|
| **(a) State-transition-based classification** | Organize the scope around changes occurring in the contact state, treated as transitions or changes between different states; the axis of classification is the change in the state itself, without pre-determining possible states or transitions. | **Not adopted** |
| **(b) State-configuration-based classification** | Organize the scope around the different configuration forms of the contact state, without requiring that classification be based on transition from one state to another; focuses on the difference of states, not exclusively on transitional change between them. | **Not adopted** |
| **(c) Open classification around contact-state change** | Adopt an open classificatory scope comprising two levels: **contact-state categories** — general conceptual categories of contact states; **contact-state changes** — changes occurring within or between these categories. Categories and changes are not specified in detail now, and the organization is not assumed to exhaust in advance all possible forms. | **Adopted** |

**Binding rationale (adopted):** option (c) preserves the distinction between three levels — **Definition** (closed in C.26), **Classificatory scope** (open at the level of categories), **Element selection** (deferred) — the same distinction adopted in **C.23** between closing the conceptual scope and closing the list of elements. Options (a) and (b) close the axis of classification on "transition" or "configuration" respectively without justification, imposing a classificatory structure before the need is established.

**Binding constraint (adopted):** the two levels — **contact-state categories** and **contact-state changes** — **organize the scope**; they do **not** represent a **closed list** or a **set of mandatory elements**. It is **not** assumed that this organization exhausts in advance all possible forms of contact-state change. The openness lies in **elements and details**, not in the conceptual definition closed in **C.26**.

**Three-level distinction preserved (binding):**

| Level | Question | Status |
|---|---|---|
| **Definition** | What makes a perturbation *Contact-related*? Change in the contact state itself. | **Closed** (C.26) |
| **Classificatory scope** | What general categories can organize the forms of this change? | **Open at the level of categories** |
| **Element selection** | What specific states and changes will be selected later? | **Deferred** |

**Decision boundaries (binding) — not determined now:**

| Constraint | Status |
|---|---|
| Selection of specific contact states | **Not made** |
| Determination of transition types or directions | **Not made** |
| Assumption of a specific number of contact points or surfaces | **Not made** |
| Selection of specific geometric or mechanical elements | **Not made** |
| Addition of mathematical conditions or variables | **Not made** |
| Causal relation between the three families | **Not assumed** |
| Unilateral contact and geometric consistency (C.9, C.11) | **Preserved** |

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| **Classificatory scope of `Contact-related`** | **Open classification around contact-state change** |
| **Organization levels** | **Two**: contact-state categories; contact-state changes |
| **Elements within categories** | **Open and not inventoried** |
| **List exhaustiveness** | **Not presumed** |
| **Element mandatory-ness** | **Not presumed** |
| **Variables and representation** | **Deferred** |

**Methodological sequence preserved (binding):**

> **Conceptual Definition → Conceptual Scope → Element Selection → Representation**

**Status:** the **classificatory scope** of `Contact-related` elements is **settled as open around contact-state change**; the **specific elements** remain **open**; variable selection and mathematical formulation are **not yet entered**. With this, an **initial conceptual classification** of the three families is complete — but this does **not** mean all perturbation dimensions are complete, nor that direct transition to implementation is valid. Next question: **what is the next step in `Stability margin`** — proceed to element selection within Contact-related, or close the classificatory phase?

### C.28 — Stage 3: `Stability margin` — next step: joint classificatory review of the three families

**Status:** Settled. Option (b) adopted — **opening a joint classificatory review of the three families**, with a binding constraint: the review confers **no authority to modify definitions or widen closed scopes automatically**; any potential modification requires an **independent, justified decision**.

**Question (adopted):** what is the next step in `Stability margin`? The current state is distinguished: the **initial conceptual classification** of the three families is **complete**, but the level of **specific elements** is **not yet complete**.

**Options examined (binding record):**

| Option | Content | Status |
|---|---|---|
| **(a) Transition to Element Selection within Contact-related** | Begin determining contact states and changes to enter the classification. **Methodological problem:** element selection would begin within one family before a decision is taken on whether the level of elements should be reviewed consistently across the three families. | **Not adopted** |
| **(b) Open a joint classificatory review of the three families** | Examine consistency across the three classification levels, **without reopening closed definitions**: Kinematic — definition and conceptual scope closed, specific elements not settled here; Dynamic — definition and classificatory scope closed, specific elements still open; Contact-related — definition closed, classificatory scope open around contact-state change. The aim is to determine whether the current classificatory structure is **consistent enough** to move to element selection. | **Adopted** |
| **(c) Close the classificatory phase provisionally** | Document the completion of the initial conceptual classification of the three families, recording that element selection, mathematical representation, and the mechanical model are **deferred** stages. This does **not** mean all perturbation dimensions are complete. | **Not adopted at this stage** |

**Binding rationale (adopted):** option (a) opens element selection within one family before verifying consistency across the three families, contrary to the logic of consistent construction adopted in **C.23** and **C.27** (the same level distinction across the three families). Option (c) closes the classificatory phase before the level of elements is addressed — closing now would record a "completion" that is **not consistent**: the three families are **not in the same position** regarding elements. Option (b) is the only one that addresses this **disparity** without reopening what has been closed.

**Binding constraint (adopted):** the review **does not** confer authority to modify definitions or widen closed scopes automatically. Any potential modification requires an **independent, justified decision**.

**Family status entering the review (binding):**

| Family | Definition | Conceptual / classificatory scope | Specific elements |
|---|---|---|---|
| **Kinematic** | **Closed** (C.14–C.20) | **Closed** (C.14–C.20) | **Not settled here** |
| **Dynamic** | **Closed** (C.21–C.23) | **Closed** (C.23) | **Still open** |
| **Contact-related** | **Closed** (C.24–C.26) | **Open around contact-state change** (C.27) | **Open** |

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| **Next step** | **Joint classificatory review of the three families** |
| **Authority to modify closed definitions** | **Not granted** |
| **Authority to widen closed scopes** | **Not granted** |
| **Modification route** | **Independent, justified decision required** |
| **Aim of the review** | **Determine whether the structure is consistent enough to move to element selection** |
| **Element selection** | **Deferred pending the review outcome** |
| **Mechanical model / representation** | **Deferred** |

**Status:** a **joint classificatory review** of the three families is **opened**; all previous decisions (C.14–C.27) remain **binding**; the review confers **no authority** to modify closed definitions or widen closed scopes. Next question: **what is the consistency criterion by which the review judges whether the three families are consistent enough to move to element selection?**

### C.29 — Stage 3: `Stability margin` — consistency criterion for the joint classificatory review

**Status:** Settled. Option (d) adopted — **combined consistency criterion** as the binding criterion for the joint classificatory review. The adoption fixes the **instrument of examination only**; the **outcome** of its application remains an **independent decision**.

**Central question (adopted):**

> **What constitutes classificatory consistency across the three perturbation families?**

**Binding note (adopted):** consistency does **not** mean that the three families are identical in their internal structure, but that the **differences between them are justified** and do **not** lead to mixing classification levels.

**Options examined (binding record):**

| Option | Content | Status |
|---|---|---|
| **(a) Level consistency** | The three families operate according to the same methodological sequence — Conceptual Definition → Conceptual Scope → Element Selection → Representation. The criterion does not require identity of content, only consistency of processing levels. | **Not adopted alone** |
| **(b) Boundary consistency** | Each family has a conceptual boundary distinguishable from the other two, without assuming physical independence or non-overlap of effects. | **Not adopted alone** |
| **(c) Classification consistency** | The classificatory categories in each family are organized at an appropriate conceptual level, without imposing a closed list or mandatory elements before the selection stage. | **Not adopted alone** |
| **(d) Combined consistency criterion** | Adopt the three criteria together: **level consistency** — consistency of methodological construction levels; **boundary consistency** — clarity of conceptual boundaries between families; **classification consistency** — consistency of the way classificatory scopes are organized. With **no** requirement of identical internal structure and **no** assumption of physical independence between families. | **Adopted** |

**Binding rationale (adopted):** each criterion addresses a different problem.

| Criterion | What it prevents |
|---|---|
| **Level consistency** | Moving to element selection in one family before the same level is addressed in the other families |
| **Boundary consistency** | Mixing Kinematic, Dynamic, and Contact-related |
| **Classification consistency** | Imposing a classificatory structure or element list without justification |

**Binding constraint (adopted):** the adoption of (d) does **not** mean the three families have **already passed** the review. It defines the **instrument of examination only**; the **outcome** of its application remains an **independent decision**. The review **does not** possess authority to reopen definitions or widen closed scopes automatically, in accordance with **C.28**.

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| **Consistency criterion** | **Combined**: level + boundary + classification consistency |
| **Meaning of consistency** | **Justified differences**, not identical internal structure |
| **Scope of the adoption** | **Instrument of examination only** |
| **Outcome of application** | **Independent decision** |
| **Authority to reopen definitions** | **Not granted** (C.28) |
| **Authority to widen closed scopes** | **Not granted** (C.28) |
| **Physical independence of families** | **Not assumed** |

**Status:** the combined consistency criterion is **adopted as binding**; the three families have **not yet been examined** against it; the outcome of the application remains an **independent decision**. Next question: **do the three families pass the consistency criterion, and is the classificatory structure consistent enough to move to element selection?**

### C.29 — Stage 3: `Stability margin` — consistency criterion for the joint classificatory review

**Status:** Settled. Option (d) adopted — **combined consistency criterion** as the binding criterion for the joint classificatory review. The adoption fixes the **instrument of examination only**; the **outcome** of its application remains an **independent decision**.

**Central question (adopted):**

> **What constitutes classificatory consistency across the three perturbation families?**

**Binding note (adopted):** consistency does **not** mean that the three families are identical in their internal structure, but that the **differences between them are justified** and do **not** lead to mixing classification levels.

**Options examined (binding record):**

| Option | Content | Status |
|---|---|---|
| **(a) Level consistency** | The three families operate according to the same methodological sequence — Conceptual Definition → Conceptual Scope → Element Selection → Representation. The criterion does not require identity of content, only consistency of processing levels. | **Not adopted alone** |
| **(b) Boundary consistency** | Each family has a conceptual boundary distinguishable from the other two, without assuming physical independence or non-overlap of effects. | **Not adopted alone** |
| **(c) Classification consistency** | The classificatory categories in each family are organized at an appropriate conceptual level, without imposing a closed list or mandatory elements before the selection stage. | **Not adopted alone** |
| **(d) Combined consistency criterion** | Adopt the three criteria together: **level consistency** — consistency of methodological construction levels; **boundary consistency** — clarity of conceptual boundaries between families; **classification consistency** — consistency of the way classificatory scopes are organized. With **no** requirement of identical internal structure and **no** assumption of physical independence between families. | **Adopted** |

**Binding rationale (adopted):** each criterion addresses a different problem.

| Criterion | What it prevents |
|---|---|
| **Level consistency** | Moving to element selection in one family before the same level is addressed in the other families |
| **Boundary consistency** | Mixing Kinematic, Dynamic, and Contact-related |
| **Classification consistency** | Imposing a classificatory structure or element list without justification |

**Binding constraint (adopted):** the adoption of (d) does **not** mean the three families have **already passed** the review. It defines the **instrument of examination only**; the **outcome** of its application remains an **independent decision**. The review **does not** possess authority to reopen definitions or widen closed scopes automatically, in accordance with **C.28**.

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| **Consistency criterion** | **Combined**: level + boundary + classification consistency |
| **Meaning of consistency** | **Justified differences**, not identical internal structure |
| **Scope of the adoption** | **Instrument of examination only** |
| **Outcome of application** | **Independent decision** |
| **Authority to reopen definitions** | **Not granted** (C.28) |
| **Authority to widen closed scopes** | **Not granted** (C.28) |
| **Physical independence of families** | **Not assumed** |

**Status:** the combined consistency criterion is **adopted as binding**; the three families have **not yet been examined** against it; the outcome of the application remains an **independent decision**. Next question: **do the three families pass the consistency criterion, and is the classificatory structure consistent enough to move to element selection?**

### C.30 — Stage 3: `Stability margin` — application of the C.29 criterion: classificatory consistency of the three families

**Status:** Applied. The combined consistency criterion of **C.29** is **applied** to the three families. **Result: the classificatory structure is consistent enough to move to the next stage.** The result is **strictly classificatory**; it does **not** reopen any closed definition or widen any closed scope; any modification requires an **independent, justified decision** (C.28).

**Scope of the application (binding):** this is an **examination of the classificatory review**, not yet a mechanical, experimental, or software test. The result does **not** authorize modification of closed definitions or scopes.

**1. Level consistency — result: satisfied.**

| Family | Definition | Scope | Element Selection | Representation |
|---|---|---|---|---|
| **Kinematic** | Closed (C.14–C.20) | Closed (C.14–C.20) | **Not settled here** — not yet opened | Deferred |
| **Dynamic** | Closed (C.21–C.22) | Closed (C.23) | **Open** (not selected) | Deferred |
| **Contact-related** | Closed (C.24–C.26) | Open around contact-state change (C.27) | **Open** (not selected) | Deferred |

The three families operate according to the same methodological sequence (Definition → Scope → Element Selection → Representation); **no** family has moved to Representation, and **no** specific element has been selected in any. **Note on Kinematic:** "not settled here" means the element level was not opened in C.14–C.20 — this is **consistency of level**, not a deficiency.

**2. Boundary consistency — result: satisfied.**

| Family | Conceptual criterion |
|---|---|
| **Kinematic** | Change in the kinematic state or in spatial geometric relations |
| **Dynamic** | Change in the dynamic state of motion or in external mechanical influences |
| **Contact-related** | Change related to the contact state itself (C.25–C.26) |

Each family has a distinguished conceptual criterion; the constraints adopted in C.20 (relative geometric relations), C.23 (the two open categories), and C.26 (contact state) do **not** overlap definitionally; **no** physical independence was assumed in any decision.

**3. Classification consistency — result: satisfied.**

| Family | Organization of the classificatory scope | Status |
|---|---|---|
| **Kinematic** | Conceptually closed (C.14–C.20) | **Closed** |
| **Dynamic** | Two open categories: Dynamic-state-related / External-mechanical-influence-related (C.23) | **Closed as organization, open as elements** |
| **Contact-related** | Two open levels: Contact-state categories / Contact-state changes (C.27) | **Closed as organization, open as elements** |

All families adopt a **conceptually open, non-inventoried organization** — no closed list, no mandatory elements, no presumption of completeness.

**Overall result (binding):**

| Criterion | Result |
|---|---|
| **Level consistency** | **Satisfied** |
| **Boundary consistency** | **Satisfied** |
| **Classification consistency** | **Satisfied** |
| **Overall** | **The classificatory structure is consistent enough to move to the next stage** |

**Binding constraints on the result:**

| Constraint | Status |
|---|---|
| Nature of the result | **Classificatory only** — not mechanical, experimental, or software |
| Reopening closed definitions | **Not authorized** |
| Widening closed scopes | **Not authorized** |
| Route for any modification | **Independent, justified decision** (C.28) |
| Transition to Element Selection | **Not automatic** — requires an independent decision specifying which family is opened first, and on what logic |
| Physical independence of families | **Not assumed** |

**Status:** the combined consistency criterion of C.29 is **applied**; the **result is positive** — the classificatory structure is consistent enough to move to the next stage. The result authorizes **no** modification of closed definitions or scopes, and does **not** automatically open Element Selection. Next question: **which family is opened first in Element Selection, and on what logic?**

### C.31 — Stage 3: `Stability margin` — `Element Selection` stage opened; shared framework adopted

**Status:** Settled. Option (c) adopted — **parallel, within a shared framework**. The transition to `Element Selection` is **decided** (not tested), following the positive result of **C.30**. Actual selections **begin only after** this decision is documented.

**Binding distinction (adopted):** the transition to `Element Selection` is no longer being **tested**; it has been **settled positively** in C.30. What begins now is the **next level of work**.

**Option adopted (binding record):**

| Option | Content | Status |
|---|---|---|
| **(a) Sequential** | Open one family completely, then the next | **Not adopted** |
| **(b) Parallel, family by family** | Open the three families together, each in an independent track | **Not adopted** |
| **(c) Parallel, within a shared framework** | Open the three families together **within a shared framework** that determines the shape of the question and the selection rules, while preserving the **classificatory independence** of each family's content | **Adopted** |

**Binding rationale (adopted):** option (a) imposes an ordering for which there is no conceptual justification now; option (b) risks leakage between tracks without a governing framework; option (c) preserves what was adopted in **C.23** and **C.27** (the same distinction between organization and elements across the three families) and prevents the "shared stage" from becoming a mixing of levels.

**Shared framework (binding) — five items adopted:**

| Item | Content |
|---|---|
| **1. Question Structure** | The element-selection question is posed in a **unified form**, taking into account each family's specific classificatory categories. |
| **2. Acceptance Rule** | An element is **accepted** if it is compatible with the family's **closed conceptual definition**, falls within its **classificatory scope**, and is **classificatory distinguishable**. |
| **3. Rejection Rule** | An element is **rejected** if it mixes processing levels, assumes a variable or representation, or entails **reopening a closed definition**. |
| **4. Classification Containment** | Each element is assigned to **one classificatory family** at this stage. **Binding constraint (adopted):** containment does **not** mean each element must be physically independent or that effects do not overlap; it means **classificatory assignment to one family at this stage**. If an element **cannot be clearly assigned**, no **forced classification** is imposed — it is **recorded as an unsettled case**. |
| **5. Deferred Commitments** | **No** selection of quantitative variables, reference frame, mathematical representation, mechanical model, or software implementation. |

**Decision boundaries (binding):**

| Boundary | Status |
|---|---|
| The three families | **Opened in parallel** |
| Each family | **Independent selection track** |
| Shared framework | **Governs the method of selection, not its content** |
| Transfer of elements or categories between families merely by similarity | **Not permitted** |
| Reopening C.14–C.30 automatically | **Not permitted** |

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| **Stage** | **Element Selection** — **opened** |
| **Ordering** | **Parallel, within a shared framework** |
| **Framework items** | **Five**, as above |
| **Classification containment** | **One family per element**, no forced classification, unsettled cases recorded |
| **Physical independence** | **Not assumed** |
| **Variables / representation / mechanical model / software** | **Deferred** |
| **Reopening C.14–C.30** | **Not automatic** |
| **Actual selections** | **Begin only after this decision is documented** |

**Status:** the `Element Selection` stage is **opened**; the shared framework is **adopted**; actual selections **begin after** this documentation. Next question: **what is the first element-selection question posed within the shared framework — and to which family does it belong?**

### C.31 — Stage 3: `Stability margin` — `Element Selection` stage opened; shared framework adopted

**Status:** Settled. Option (c) adopted — **parallel, within a shared framework**. The transition to `Element Selection` is **decided** (not tested), following the positive result of **C.30**. Actual selections **begin only after** this decision is documented.

**Option adopted (binding record):**

| Option | Content | Status |
|---|---|---|
| **(a) Sequential** | Open one family completely, then the next | **Not adopted** |
| **(b) Parallel, family by family** | Open the three families together, each in an independent track | **Not adopted** |
| **(c) Parallel, within a shared framework** | Open the three families together **within a shared framework** that determines the shape of the question and the selection rules, while preserving the **classificatory independence** of each family's content | **Adopted** |

**Binding rationale (adopted):** option (a) imposes an ordering for which there is no conceptual justification now; option (b) risks leakage between tracks without a governing framework; option (c) preserves what was adopted in **C.23** and **C.27** and prevents the "shared stage" from becoming a mixing of levels.

**Shared framework (binding) — five items adopted:**

| Item | Content |
|---|---|
| **1. Question Structure** | The element-selection question is posed in a **unified form**, taking into account each family's specific classificatory categories. |
| **2. Acceptance Rule** | An element is **accepted** if it is compatible with the family's **closed conceptual definition**, falls within its **classificatory scope**, and is **classificatory distinguishable**. |
| **3. Rejection Rule** | An element is **rejected** if it mixes processing levels, assumes a variable or representation, or entails **reopening a closed definition**. |
| **4. Classification Containment** | Each element is assigned to **one classificatory family** at this stage. **Binding constraint:** containment does **not** mean each element must be physically independent or that effects do not overlap; it means **classificatory assignment to one family at this stage**. If an element **cannot be clearly assigned**, no **forced classification** is imposed — it is **recorded as an unsettled case**. |
| **5. Deferred Commitments** | **No** selection of quantitative variables, reference frame, mathematical representation, mechanical model, or software implementation. |

**Decision boundaries (binding):**

| Boundary | Status |
|---|---|
| The three families | **Opened in parallel** |
| Each family | **Independent selection track** |
| Shared framework | **Governs the method of selection, not its content** |
| Transfer of elements or categories between families merely by similarity | **Not permitted** |
| Reopening C.14–C.30 automatically | **Not permitted** |

**Adopted decision (binding) — summary:**

| Item | Decision |
|---|---|
| **Stage** | **Element Selection** — **opened** |
| **Ordering** | **Parallel, within a shared framework** |
| **Framework items** | **Five**, as above |
| **Classification containment** | **One family per element**, no forced classification, unsettled cases recorded |
| **Physical independence** | **Not assumed** |
| **Variables / representation / mechanical model / software** | **Deferred** |
| **Reopening C.14–C.30** | **Not automatic** |
| **Actual selections** | **Begin only after this decision is documented** |

### C.32 — Stage 3: `Stability margin` — first element-selection question (unified form, three parallel tracks)

**Status:** Settled. The first element-selection question is **unified in form** and **posed in parallel** across the three tracks. It is **not** specific to one family — that would introduce an implicit ordering not adopted in **C.31**.

**Shared question (adopted):**

> **Which conceptually identifiable elements fall within the established classificatory scope of each perturbation family, while remaining consistent with its closed conceptual definition?**

**Application (binding) — three independent tracks:**

| Track | Field of the question |
|---|---|
| **Kinematic** | Elements falling within the classificatory scope of Kinematic |
| **Dynamic** | Elements falling within the two categories: Dynamic-state-related and External-mechanical-influence-related |
| **Contact-related** | Elements falling within the scope of Contact-state categories and Contact-state changes |

**Boundaries of this step (binding):**

| Boundary | Status |
|---|---|
| Adoption of any element in advance | **Not made** |
| Assumption that every category must yield the same number of elements | **Not made** |
| Imposition of list completeness | **Not made** |
| Clearly unassignable cases | **Remain unsettled** |
| Transition to representation or measurement | **Not made** |

**Binding rationale (adopted):** a single question in method, three independent tracks in content — this preserves **true parallelism** and prevents introducing an implicit ordering among the families.

**Status:** the first element-selection question is **posed** across the three tracks; **no element has yet been adopted or rejected**; the three tracks are **open in parallel**. Next question: **which elements are proposed within each track, and how are they evaluated against the Acceptance and Rejection Rules (C.31)?**

### C.32.1 — Stage 3: `Stability margin` — first element-selection round: proposed candidates

**Status:** Applied (annex to **C.32**, not a new decision). The first **candidate inventory** is proposed across the three parallel tracks; each candidate is evaluated against the **Acceptance** and **Rejection** rules of **C.31**. No candidate is **finally adopted**; adoption requires an independent decision.

**Binding distinction (adopted):**

| State | Meaning |
|---|---|
| **Proposed** | Candidate submitted for examination; not yet adopted |
| **Accepted** | Passed the C.31 acceptance rules; pending independent adoption |
| **Rejected** | Fails the C.31 rules; may be reconsidered at Representation stage |
| **Unsettled** | Cannot be clearly assigned; no forced classification (C.31, item 4) |

**Track 1 — Kinematic (binding record):**

| # | Candidate | Evaluation against C.31 | Result |
|---|---|---|---|
| **K-1** | Position change | Compatible with the closed definition (C.14–C.20); within scope; distinguishable from Dynamic and Contact-related | **Accepted** |
| **K-2** | Orientation change | Compatible; within scope; distinguishable | **Accepted** |
| **K-3** | Relative geometric configuration change | Compatible with C.20; within scope | **Accepted** |
| **K-4** | Velocity | **Rejected at this stage** — entails a quantitative variable and reference frame; deferred under C.31/item 5 | **Rejected** |
| **K-5** | Acceleration | **Rejected at this stage** — entails a quantitative variable and representation | **Rejected** |

**Track 2 — Dynamic (binding record):**

| # | Candidate | Evaluation against C.31 | Result |
|---|---|---|---|
| **D-1** | Dynamic state of motion change | Compatible with C.21–C.22; within Dynamic-state-related (C.23) | **Accepted** |
| **D-2** | External mechanical influence | Compatible; within External-mechanical-influence-related (C.23) | **Accepted** |
| **D-3** | Force | **Rejected at this stage** — entails a quantitative variable and representation | **Rejected** |
| **D-4** | Torque | **Rejected at this stage** — entails a quantitative variable and representation | **Rejected** |
| **D-5** | Motion-state change caused by external influence | **Unsettled** — could be assigned to Dynamic-state-related or External-mechanical-influence-related; no forced classification (C.31/item 4) | **Unsettled** |

**Track 3 — Contact-related (binding record):**

| # | Candidate | Evaluation against C.31 | Result |
|---|---|---|---|
| **C-1** | Contact-state change | Compatible with C.25–C.26; within Contact-state changes (C.27) | **Accepted** |
| **C-2** | Contact-state category | Compatible; within Contact-state categories (C.27) | **Accepted** |
| **C-3** | Loss of contact | Compatible as a form of contact-state change; no variable assumed | **Accepted** (as a subtype of C-1, not an independent element) |
| **C-4** | Contact force | **Rejected at this stage** — entails a quantitative variable and representation | **Rejected** |
| **C-5** | Geometric change affecting contact without changing the contact state itself | **Unsettled** — may fall outside the closed definition of C.26; no forced classification | **Unsettled** |

**Binding notes on this round:**

| # | Note |
|---|---|
| 1 | **Accepted here is not final adoption** — it is the result of evaluation against C.31; it requires an independent decision to fix. |
| 2 | **Rejected for methodological, not conceptual, reasons** — velocity, acceleration, force, and torque are not outside the families, but entail a quantitative variable and representation, deferred under C.31/item 5. They may be reconsidered at the Representation stage. |
| 3 | **Unsettled is recorded, not settled** — per the binding constraint added to item 4 of C.31. |
| 4 | **C-3 (loss of contact)** is recorded as a subtype of C-1, not an independent element — to avoid inflating the list without classificatory justification. |
| 5 | **No transition to representation or measurement** in this round. |

**Status:** the first candidate inventory is **proposed** across the three tracks; **no candidate is finally adopted**; next question: **is the candidate inventory accepted as a working basis for the next round — and which Accepted candidates are to be adopted independently?**

### C.32.1 — Annex: `Candidate Level Normalization`

**Status:** Applied (annex to **C.32.1**, not a new decision). The first candidate inventory is **retained** as **`First Candidate Inventory — Pending Level Normalization`**; its Accepted/Rejected/Unsettled states are **provisional** until normalization is complete. **C.14–C.30 are not reopened.**

**Binding methodological observation (adopted):** several candidates from the first round **restate categories or definitional boundaries** rather than extracting elements from them — contrary to the **second rejection rule of C.31** (no mixing of processing levels). This does **not** require reopening C.14–C.30; it reveals that some candidates require **re-classification within the Element Selection stage itself**.

**Three levels adopted for classification (binding):**

| Level | Definition | Example |
|---|---|---|
| **Classificatory category** | The category that organizes the field | Dynamic-state-related elements; Contact-state categories |
| **Candidate element** | The specific conceptual element candidate for selection | Position change; Loss of contact |
| **Specific form / instance** | A specific form falling under an element or category | Contact-state transition; Geometric relation variation |

**Track 1 — Kinematic (binding record):**

| # | Candidate | Correct level | Note |
|---|---|---|---|
| **K-1** | Position change | **Candidate element** | Sound as is |
| **K-2** | Orientation change | **Candidate element** | Sound as is |
| **K-3** | Relative geometric configuration change | **Classificatory category** (or intermediate level) | Not a specific element; requires re-classification — may subsume K-1 and K-2 or remain a general category |

**Track 2 — Dynamic (binding record):**

| # | Candidate | Correct level | Note |
|---|---|---|---|
| **D-1** | Dynamic state of motion change | **Classificatory category** — restates the definition/category, not an element | **Specific elements** must be extracted within it |
| **D-2** | External mechanical influence | **Classificatory category** — restates one of the two categories of C.23 | **Specific elements** must be extracted within it |
| **D-5** | Motion-state change caused by external influence | **Unsettled — level must first be determined** | May be an element or a form; not settled before its level is determined |

**Track 3 — Contact-related (binding record):**

| # | Candidate | Correct level | Note |
|---|---|---|---|
| **C-1** | Contact-state change | **Classificatory category** — restates the definitional boundary of C.26 | **Specific elements** must be extracted within it |
| **C-2** | Contact-state category | **Classificatory category** per C.27 | Not a specific element |
| **C-3** | Loss of contact | **Candidate element** | A specific form examinable within contact-state changes |
| **C-5** | Geometric change affecting contact without changing contact state | **Unsettled — level must first be determined** | May fall outside the closed definition of C.26; not settled before its level is determined |

**Result after Level Normalization (binding):**

| Level | Items |
|---|---|
| **Classificatory category** | K-3, D-1, D-2, C-1, C-2 |
| **Candidate element** | K-1, K-2, C-3 |
| **Specific form / instance** | (none yet declared) |
| **Unsettled (level to be determined)** | D-5, C-5 |

**Provisional states after Level Normalization (binding):**

| State | Before | After |
|---|---|---|
| **Accepted** | 7 + C-3 | **3 only** (K-1, K-2, C-3) — the rest moved to the level of Classificatory category |
| **Rejected** | 5 | 5 (unchanged) |
| **Unsettled** | 2 | **4** (D-5, C-5, plus D-1, D-2, C-1, C-2 which are no longer Accepted as elements — but are **not rejected**; they are classified as categories) |
| **Classificatory categories (re-classified)** | — | K-3, D-1, D-2, C-1, C-2 |

**Binding note:** re-classification does **not** discard D-1, D-2, C-1, C-2 — it moves them from the level of "element" to the level of "category", and opens the need to **extract specific elements** within them in a subsequent round. This preserves their content without mixing levels.

**Boundaries of this step (binding):**

| Boundary | Status |
|---|---|
| Final adoption of any element | **Not made** |
| Reopening C.14–C.30 | **Not made** |
| Transition to representation or measurement | **Not made** |
| Accepted/Rejected/Unsettled states | **Provisional** until examination is complete |
| C.32.1 | **Remains open** as `Pending Level Normalization` until specific elements are extracted within the re-classified categories |

**Status:** the first candidate inventory is **retained** as `First Candidate Inventory — Pending Level Normalization`; Level Normalization is **applied**; **3 candidate elements** (K-1, K-2, C-3) and **5 classificatory categories** (K-3, D-1, D-2, C-1, C-2) are identified; **4 cases remain unsettled** (D-5, C-5, and the re-classified categories pending element extraction). Next question: **what specific elements are extracted within the re-classified categories (K-3, D-1, D-2, C-1, C-2)?**

### C.32.1 — Corrective annex: `Level Normalization` count correction and `C-3` level assignment

**Status:** Applied (corrective annex to **C.32.1**, not a new decision). The two corrections are **binding**. **C.14–C.30 are not reopened.**

**Correction 1 — `Unsettled` count (binding):** the previous `Unsettled` tally incorrectly listed D-1, D-2, C-1, C-2 as unsettled although they are classified as **Classificatory categories**. This was a new level mixing inside the annex that was created to correct level mixing. The corrected tally is:

| Classification | Count |
|---|---|
| **Candidate elements** | **2** (K-1, K-2) — see Correction 2 |
| **Classificatory categories** | **5** (K-3, D-1, D-2, C-1, C-2) |
| **Unsettled** | **2** (D-5, C-5) |
| **Rejected** | **5** (K-4, K-5, D-3, D-4, C-4) |
| **Specific forms / instances** | **1** (C-3) — see Correction 2 |

**Correction 2 — level of `C-3` (binding):** `Loss of contact` is assigned the level of **Specific form / instance** of `Contact-state change`, **not** an independent **Candidate element**. **Binding rationale:** loss of contact is not a general conceptual element — it is a **specific form** of contact-state change. Keeping it at the Candidate element level would have inflated the list without classificatory justification and would have reproduced the very level mixing addressed for D-1, D-2, C-1, C-2. This constitutes the **first actual declaration** at the Specific form / instance level.

**Final tally after correction (binding):**

| Level | Items |
|---|---|
| **Candidate elements** | **K-1** (Position change), **K-2** (Orientation change) — **2 only** |
| **Classificatory categories** | K-3, D-1, D-2, C-1, C-2 — **5** |
| **Specific forms / instances** | **C-3** (Loss of contact) — **1** |
| **Unsettled** | D-5, C-5 — **2** |
| **Rejected** | K-4, K-5, D-3, D-4, C-4 — **5** |

**Binding note:** C.32.1 **remains open** as `Pending Level Normalization` until specific elements are extracted within the re-classified categories (K-3, D-1, D-2, C-1, C-2). This step is **not yet complete**.

**Status:** the corrective annex is **applied**; the corrected tally is **2 candidate elements, 5 classificatory categories, 1 specific form, 2 unsettled, 5 rejected**; C.32.1 remains open as `Pending Level Normalization`. Next question: **what specific elements are extracted within the re-classified categories (K-3, D-1, D-2, C-1, C-2)?**

### C.32.2 — Stage 3: `Stability margin` — extraction round: proposed elements within the five categories

**Status:** Applied (annex to **C.32.1**, not a new decision). The extraction round is **proposed**; no element is **finally adopted**. **C.14–C.30 are not reopened.** No transition to representation or measurement.

**Governing question (adopted):**

> **Which specific, conceptually identifiable elements can be extracted within each established classificatory category, without introducing a new category, changing a closed definition, or prematurely specifying variables or representations?**

**Binding rule of the round:** no new category; no reopening a closed definition; no variables or representation. Any candidate that reproduces an existing category or assumes a variable → **Rejected** or **Unsettled**, not Candidate element.

**Category K-3 — Relative geometric configuration change (binding record):**

| # | Candidate | Level | Evaluation against C.31 | Result |
|---|---|---|---|---|
| **K-3.1** | Relative distance change between two reference points | Candidate element | Compatible with C.20; within K-3; no variable assumed | **Accepted** |
| **K-3.2** | Relative angle change between two axes | Candidate element | Compatible; within K-3 | **Accepted** |
| **K-3.3** | Relative configuration change between two components | Candidate element | Compatible; within K-3; but very close to K-3 itself | **Unsettled** — may be a duplicate of K-3, not an independent element |

**Category D-1 — Dynamic-state-related elements (binding record):**

| # | Candidate | Level | Evaluation against C.31 | Result |
|---|---|---|---|---|
| **D-1.1** | State of motion change | Candidate element | Compatible with C.21–C.22; within D-1 | **Accepted** |
| **D-1.2** | Rest-state change | Candidate element | Compatible; within D-1 | **Accepted** |
| **D-1.3** | Motion-pattern change | Candidate element | Compatible; within D-1; no variable assumed | **Accepted** |
| **D-1.4** | Rate of motion change | — | **Rejected** — entails a quantitative variable (C.31/item 5) | **Rejected** |

**Category D-2 — External-mechanical-influence-related elements (binding record):**

| # | Candidate | Level | Evaluation against C.31 | Result |
|---|---|---|---|---|
| **D-2.1** | Direct external mechanical influence | Candidate element | Compatible with C.23; within D-2 | **Accepted** |
| **D-2.2** | Indirect external mechanical influence | Candidate element | Compatible; within D-2 | **Accepted** |
| **D-2.3** | Time-varying external influence | — | **Rejected** — entails a time frame and representation | **Rejected** |
| **D-2.4** | Constant external influence | Candidate element | Compatible; within D-2; no variable assumed | **Accepted** |

**Category C-1 — Contact-state changes (binding record):**

| # | Candidate | Level | Evaluation against C.31 | Result |
|---|---|---|---|---|
| **C-1.1** | Contact → no-contact transition | **Specific form** of C-3 (Loss of contact) | Compatible; a form under C-3, not an independent element | **Specific form** |
| **C-1.2** | No-contact → contact transition | Candidate element | Compatible with C.26; within C-1 | **Accepted** |
| **C-1.3** | Contact-pattern change without loss | Candidate element | Compatible; within C-1; no variable assumed | **Accepted** |
| **C-1.4** | Change in number of contact points | — | **Unsettled** — may assume a specific contact structure, which is deferred | **Unsettled** |

**Category C-2 — Contact-state categories (binding record):**

| # | Candidate | Level | Evaluation against C.31 | Result |
|---|---|---|---|---|
| **C-2.1** | Unilateral contact category | Classificatory category | **Rejected as element** — a category per C.27, not an element | **Rejected as element** |
| **C-2.2** | Multi-point contact category | Classificatory category | **Rejected as element** — a category | **Rejected as element** |
| **C-2.3** | Continuous contact category | Classificatory category | **Rejected as element** — a category | **Rejected as element** |

**Binding note on C-2:** C-2 is the **category of categories** — it organizes contact-state categories. Extracting elements from it means extracting **sub-categories**, not elements. This falls outside the scope of the current question and requires an independent decision on whether sub-categories count as elements or as categories.

**Tally after the round (binding):**

| State | Count | Items |
|---|---|---|
| **Accepted** (pending independent adoption) | **10** | K-3.1, K-3.2, D-1.1, D-1.2, D-1.3, D-2.1, D-2.2, D-2.4, C-1.2, C-1.3 |
| **Specific form** | **2** | C-1.1 (under C-3); C-3 (from v98) |
| **Rejected** | **5** | D-1.4, D-2.3, C-2.1, C-2.2, C-2.3 |
| **Unsettled** | **2** | K-3.3, C-1.4 |
| **Sub-categories requiring a decision** | **3** | C-2.1, C-2.2, C-2.3 |

**Binding notes on the round:**

| # | Note |
|---|---|
| 1 | **Accepted here is not final adoption** — it requires an independent decision. |
| 2 | **C-2 produces no elements** — it is the category of categories; extracting elements from it requires a decision on sub-categories. |
| 3 | **C-1.1** is a form under C-3, not an independent element — consistent with the classification of C-3 in v98. |
| 4 | **No transition to representation or measurement.** |

**Status:** the extraction round is **applied**; **10 candidate elements accepted pending independent adoption**; **2 specific forms**; **5 rejected**; **2 unsettled**; **3 sub-categories requiring a decision**; C.32.1 remains open as `Pending Level Normalization`. Next question: **are the accepted candidate elements adopted as a working basis, and how is the sub-category question in C-2 resolved?**

### C.32.3 — Stage 3: `Stability margin` — review round: D-1, D-2, C-1 — level and distinctness

**Status:** Applied (annex to **C.32.2** / **C.32.1**, not a new decision). All states are **provisional**. **C.14–C.30 are not reopened.** **C.33 is not opened.** C.32.2 remains an extraction round of proposed candidates; C.32.1 remains open. No transition to Representation or Measurement.

**Governing question (adopted):**

> **Within D-1, D-2, and C-1: what distinguishes a candidate element from a category restatement, and from a specific form — and is the direct/indirect distinction in D-2 an element-level classification or a description of influence paths?**

**Axis 1 — D-1: candidate element vs. category restatement (binding record):**

| Candidate | Evaluation | Result |
|---|---|---|
| **D-1.1** State of motion change | Restates the D-1 category itself (Dynamic-state-related elements) — adds no specification | **Rejected — category restatement** |
| **D-1.2** Rest-state change | Rest is a form of motion states, not necessarily an independent element; classificatory independence not established | **Unsettled — possible specific form** |
| **D-1.3** Motion-pattern change | What distinguishes it from D-1 or D-1.1 is not clear; "pattern" is unspecified | **Unsettled — level and distinctness** |

**Result of Axis 1:** D-1 currently yields **no adopted Candidate element**. A further round is needed after settling the criterion distinguishing an "element" from a "category restatement".

**Axis 2 — D-2: direct vs. indirect distinction (binding record):**

| Candidate | Evaluation | Result |
|---|---|---|
| **D-2.1** Direct external mechanical influence | The direct/indirect distinction assumes an **influence path or causal relation** not adopted in C.23 | **Unsettled** |
| **D-2.2** Indirect external mechanical influence | Same issue; a linguistic difference does not establish classificatory independence | **Unsettled** |
| **D-2.4** Constant external influence | The constancy description assumes a **temporal judgment**; rejecting D-2.3 does not justify accepting D-2.4 | **Rejected at this stage** |

**Result of Axis 2:** the direct/indirect distinction is **not an element-level classification** at this stage — it is a description of influence paths, requiring an independent decision on whether it enters the classificatory scope of D-2 at all. **D-2 currently yields no adopted Candidate element.**

**Axis 3 — C-1: candidate element vs. specific form (binding record):**

| Candidate | Evaluation | Result |
|---|---|---|
| **C-1.1** Contact → no-contact | A specific transition form — treated on the same principle as C-3 | **Specific form** |
| **C-1.2** No-contact → contact | **Binding re-classification:** a specific transition form, as C-1.1 — the opposite direction cannot be a Candidate element merely because the direction differs | **Specific form** |
| **C-1.3** Contact-pattern change without loss | "Pattern" is unspecified; may mix contact-state change with geometric change (C.24) | **Unsettled** |
| **C-1.4** Change in number of contact points | May assume a specific contact structure | **Unsettled** |

**Result of Axis 3:** C-1 currently yields **no adopted Candidate element**; it yields **two specific forms** (C-1.1, C-1.2) under C-3.

**C-2 — independent classificatory question (binding):**

**Question (adopted):** Is `Contact-state categories` in C.27 merely an **organizational level**, or is the later creation of a **set of sub-categories** within it required?

**Decision (binding):** C-2 is **kept outside element adoption** in this round. The sub-category decision is **deferred** until its position within the three levels is clarified. Describing `unilateral contact` as a category does **not** automatically mean it is a suitable sub-category in our current classification. C-2.1, C-2.2, C-2.3 are **rejected as elements**, and are **not** simultaneously adopted as sub-categories — their status is **suspended** pending an independent decision.

**Final tally after the review (provisional, binding):**

| State | Items |
|---|---|
| **Accepted provisionally** | K-3.1, K-3.2 — **2** |
| **Specific forms** | C-1.1, C-1.2, C-3 — **3** |
| **Unsettled** | K-3.3, D-1.2, D-1.3, D-2.1, D-2.2, C-1.3, C-1.4 — **7** |
| **Rejected** | D-1.1, D-1.4, D-2.3, D-2.4, C-2.1, C-2.2, C-2.3 — **7** |
| **Suspended (C-2 as category of categories)** | C-2 itself — independent decision required |

**Binding note:** there is currently **no adopted Candidate element** from D-1, D-2, or C-1. The only provisionally accepted items are K-3.1 and K-3.2. This **sharp decrease** from the previous ten reflects **higher consistency** with the framework, not a failure of the round.

**Status:** the review round is **applied**; **2 provisionally accepted** (K-3.1, K-3.2); **3 specific forms** (C-1.1, C-1.2, C-3); **7 unsettled**; **7 rejected**; **C-2 suspended** pending an independent decision; C.32.1 remains open as `Pending Level Normalization`. Next question: **what criterion distinguishes an "element" from a "category restatement" within D-1 — and what criterion distinguishes "element" from "specific form" within C-1 — so that the unsettled items can be resolved?**

### C.32.3 — Stage 3: `Stability margin` — review round: D-1, D-2, C-1 — level and distinctness

**Status:** Applied (annex to **C.32.2** / **C.32.1**, not a new decision). All states are **provisional**. **C.14–C.30 are not reopened.** **C.33 is not opened.** C.32.2 remains an extraction round of proposed candidates; C.32.1 remains open. No transition to Representation or Measurement.

**Governing question (adopted):**

> **Within D-1, D-2, and C-1: what distinguishes a candidate element from a category restatement, and from a specific form — and is the direct/indirect distinction in D-2 an element-level classification or a description of influence paths?**

**Axis 1 — D-1: candidate element vs. category restatement (binding record):**

| Candidate | Evaluation | Result |
|---|---|---|
| **D-1.1** State of motion change | Restates the D-1 category itself (Dynamic-state-related elements) — adds no specification | **Rejected — category restatement** |
| **D-1.2** Rest-state change | Rest is a form of motion states, not necessarily an independent element; classificatory independence not established | **Unsettled — possible specific form** |
| **D-1.3** Motion-pattern change | What distinguishes it from D-1 or D-1.1 is not clear; "pattern" is unspecified | **Unsettled — level and distinctness** |

**Result of Axis 1:** D-1 currently yields **no adopted Candidate element**. A further round is needed after settling the criterion distinguishing an "element" from a "category restatement".

**Axis 2 — D-2: direct vs. indirect distinction (binding record):**

| Candidate | Evaluation | Result |
|---|---|---|
| **D-2.1** Direct external mechanical influence | The direct/indirect distinction assumes an **influence path or causal relation** not adopted in C.23 | **Unsettled** |
| **D-2.2** Indirect external mechanical influence | Same issue; a linguistic difference does not establish classificatory independence | **Unsettled** |
| **D-2.4** Constant external influence | The constancy description assumes a **temporal judgment**; rejecting D-2.3 does not justify accepting D-2.4 | **Rejected at this stage** |

**Result of Axis 2:** the direct/indirect distinction is **not an element-level classification** at this stage — it is a description of influence paths, requiring an independent decision on whether it enters the classificatory scope of D-2 at all. **D-2 currently yields no adopted Candidate element.**

**Axis 3 — C-1: candidate element vs. specific form (binding record, hierarchy adjusted):**

| Candidate | Evaluation | Result |
|---|---|---|
| **C-1.1** Contact → no-contact | A specific transition form of contact-state change; corresponds to loss of contact (C-3) | **Specific form** |
| **C-1.2** No-contact → contact | A specific transition form of contact-state change; corresponds to the **reverse transition** (restoration of contact) — not a form under C-3 | **Specific form** |
| **C-1.3** Contact-pattern change without loss | "Pattern" is unspecified; may mix contact-state change with geometric change (C.24) | **Unsettled** |
| **C-1.4** Change in number of contact points | May assume a specific contact structure | **Unsettled** |

**Binding hierarchy note (adopted):** C-1.1 and C-1.2 are specific transition forms of contact-state change. C-1.1 corresponds to loss of contact (C-3), whereas C-1.2 corresponds to the reverse transition. **C-3 is not widened** to include restoration of contact; it remains a specific form of loss of contact.

**Result of Axis 3:** C-1 currently yields **no adopted Candidate element**; it yields **two specific transition forms** (C-1.1, C-1.2), with C-1.1 corresponding to C-3 and C-1.2 corresponding to the reverse transition.

**C-2 — independent classificatory question (binding):**

**Question (adopted):** Is `Contact-state categories` in C.27 merely an **organizational level**, or is the later creation of a **set of sub-categories** within it required?

**Decision (binding):** C-2 is **kept outside element adoption** in this round. The sub-category decision is **deferred** until its position within the three levels is clarified. Describing `unilateral contact` as a category does **not** automatically mean it is a suitable sub-category in our current classification. C-2.1, C-2.2, C-2.3 are **rejected as elements**, and are **not** simultaneously adopted as sub-categories — their status is **suspended** pending an independent decision.

**Final tally after the review (provisional, binding):**

| State | Items |
|---|---|
| **Accepted provisionally** | K-3.1, K-3.2 — **2** |
| **Specific forms** | C-1.1 (corresponds to C-3), C-1.2 (reverse transition), C-3 (loss of contact) — **3** |
| **Unsettled** | K-3.3, D-1.2, D-1.3, D-2.1, D-2.2, C-1.3, C-1.4 — **7** |
| **Rejected** | D-1.1, D-1.4, D-2.3, D-2.4, C-2.1, C-2.2, C-2.3 — **7** |
| **Suspended (C-2 as category of categories)** | C-2 itself — independent decision required |

**Binding note:** there is currently **no adopted Candidate element** from D-1, D-2, or C-1. The only provisionally accepted items are K-3.1 and K-3.2. This **sharp decrease** from the previous ten reflects **higher consistency** with the framework, not a failure of the round.

**Next questions (adopted, kept separate):**

| # | Question | Family |
|---|---|---|
| **1** | **What makes a proposal a specific element within the category, rather than a restatement of the category itself?** | **D-1** |
| **2** | **When is a proposal a specific transition form, and when is it a more general conceptual element?** | **C-1** |

**Binding note:** the two questions are kept **separate** — one criterion for two different classificatory levels would blur the distinction the round was meant to settle.

**Status:** the review round is **applied**; **2 provisionally accepted** (K-3.1, K-3.2); **3 specific forms** (C-1.1 corresponding to C-3, C-1.2 reverse transition, C-3); **7 unsettled**; **7 rejected**; **C-2 suspended** pending an independent decision; C.32.1 remains open as `Pending Level Normalization`. **Next questions (separate):** (1) D-1 — what makes a proposal a specific element rather than a category restatement? (2) C-1 — when is a proposal a specific transition form, and when a more general conceptual element?

### C.32.4 — Stage 3: `Stability margin` — methodological principle: classification serves experimental operationalization

**Status:** Settled. The principle is adopted as a **binding constraint on subsequent stages**, without opening **C.33** and without bypassing the adopted sequence.

**Principle (adopted, binding):**

> **The conceptual classification must serve experimental operationalization, not become an independent documentation endpoint.**

**Binding application:** every subsequent classificatory decision must serve a later **experimental question**, or prepare the way for **Representation**. A decision that serves neither is **recorded as a deferred case**, not as a new documentation layer.

**Binding clarification (adopted):** what has been accomplished in Stage 3 is **conceptual classification construction**, not experimental testing of rover stability. Representation has not yet been reached, nor has an experimental protocol. This is **not a failure** — it is the sequence adopted (Conceptual Definition → Conceptual Scope → Element Selection → Representation). The principle prevents the sequence from becoming an end in itself.

**What is currently in place (binding record):**

| Item | Status |
|---|---|
| Definitions of the three families | **Closed** |
| Classificatory scopes | **Determined** |
| Element-selection framework | **Adopted** (C.31) |
| Element extraction and review rounds | **In progress** (C.32.1–C.32.3) |
| Final adopted set of elements | **Not yet adopted** |
| Computable or measurable representation | **Not yet determined** |
| Experimental test of rover stability | **Not yet reached** |

**Adopted transition path (binding):**

| # | Step |
|---|---|
| 1 | Settle the **D-1** question |
| 2 | Settle the **C-1** question |
| 3 | Complete element selection within the existing categories, keeping unsettled cases visible |
| 4 | Move to **Representation** to determine how the selected elements are represented |
| 5 | Build an **experimental protocol** and test rover stability under the specified perturbations |

**Binding constraints on the transition path:**

| Constraint | Status |
|---|---|
| Opening C.33 now | **Not proposed** |
| Bypassing the adopted stages | **Not proposed** |
| Documentation as an independent goal | **Not permitted** |
| Final goal | **A protocol able to test whether the rover maintains stability, under which perturbations, and with what stability margin** |

**Status:** the principle is **adopted as binding**; the transition path is **recorded**; **C.33 is not opened**; the adopted sequence is **not bypassed**. Next steps: **settle the D-1 question, then the C-1 question — each in its own place, not merged.**

### C.32.5 — Stage 3: `Stability margin` — D-1 criterion for identifying a Candidate element

**Status:** Settled. The three-test criterion is **adopted**; **no new element is adopted**. **C.14–C.30 are not reopened**; **C.33 is not opened**; no transition to Representation.

**Adopted question (binding):**

> **What makes a proposal a specific element within the category, rather than a restatement of the category itself?**

**Three-test criterion (adopted, binding):**

| Test | Question |
|---|---|
| **Specificity** | Does the proposal specify a particular aspect of dynamic change, rather than renaming the category? |
| **Distinguishability** | Can it be conceptually distinguished from other proposals without assuming physical independence? |
| **Experimental relevance** | Can it later lead to a distinguishable experimental condition or perturbation type that can be represented? |

**Classification rules (binding):**

| State | Condition |
|---|---|
| **Category restatement** | Fails the first test (Specificity) |
| **Unsettled** | Passes the first, but distinction from other proposals is unclear (Distinguishability) |
| **Specific form / instance** | A particular form of a more general element |
| **Candidate element (eligible)** | Passes all three tests — **eligible for consideration for adoption**, not finally adopted |

**Binding note:** **Experimental relevance** is the **governing test**, applying the constraint of **C.32.4** — it prevents the criterion from becoming a classificatory layer isolated from experiment.

**Initial application (binding, provisional):**

| Proposal | Evaluation against the criterion |
|---|---|
| **D-1.1** State of motion change | **Rejected — Category restatement** |
| **D-1.2** Rest-state change | **Unsettled — may be a Specific form** |
| **D-1.3** Motion-pattern change | **Unsettled — conceptual distinctness not established** |

**Unresolved point (binding):** can `Rest-state change` be an independent element, or is it a specific form of dynamic-state change? The criterion alone **does not permit settling this** before the conceptual meaning of `rest-state change` is clarified.

**Boundaries of this step (binding):**

| Boundary | Status |
|---|---|
| Adoption of new elements | **Not made** |
| Reopening C.14–C.30 | **Not made** |
| Opening C.33 | **Not made** |
| Transition to Representation | **Not made** |
| D-1 currently yields an adopted Candidate element | **No** — the criterion is adopted, not the elements |

**Status:** the D-1 criterion is **adopted as binding**; **no candidate element** is currently adopted within D-1; D-1.1 is **rejected as category restatement**; D-1.2 and D-1.3 remain **unsettled**. Next question: **what is conceptually meant by `rest-state change`, and can it be settled as a specific form rather than an independent element?**

### C.33 — Stage 3: `Stability margin` — K-3.3 experimental operationalization gate opened

**Status:** Settled. The **experimental operationalization gate** for **K-3.3** is **opened** — **no experiment is authorized** until a protocol is explicitly adopted.

**Binding reference state (adopted):**

| Element | Status |
|---|---|
| **K-3.1** | **Provisionally accepted**; experimental campaign **closed** |
| **K-3.2** | **Provisionally accepted**; experimental campaign **closed** |
| **K-3.3** | **Unsettled**; **no operational definition, no experimental protocol yet** |

**Binding rationale (adopted):** moving directly to experiments without an operational definition of K-3.3 would repeat the problem encountered at the start of K-3.2 — an element nominally identified but not ready for testing. The preparatory gate prevents this.

**Gate scope (binding):**

| Boundary | Status |
|---|---|
| Reopening the conceptual classification | **Not permitted** |
| Revisiting K-3.1 or K-3.2 | **Not permitted** |
| Adding new elements to the scope | **Not permitted** |
| Running experiments before explicit protocol adoption | **Not permitted** |
| Adopting the experimental protocol | **Required output of this gate** |

**Required output (binding, single):**

> **An experimental protocol specifying: the perturbation, the variables, the metric, the baseline, and the validity conditions of results.**

**Decision required after the gate (binding):** the start of the K-3.3 campaign remains an **independent decision** — not opened automatically by this gate.

**Sequence preserved (binding):**

> **K-3.1 → K-3.2 → K-3.3**

**Rule preserved (binding):** any unsettled element requires **explicit authorization** before entering experiments.

**Status:** the K-3.3 operationalization gate is **open**; **no experiment is authorized**; the required output is a single **experimental protocol**; the campaign start remains an independent decision. Next question: **what is the operational definition of K-3.3 (the perturbation), and what protocol follows from it?**

### C.33.1 — Stage 3: `Stability margin` — K-3.3 operational protocol draft (no experiment, no data, no campaign authorization)

**Status:** Draft only. The protocol is a **single experimental protocol** awaiting adoption. **No experiment is authorized. No data is produced. No campaign is opened.**

**Binding reference (adopted):** K-3.3 is recorded in the working log as *Relative configuration change between two components*. It remained **Unsettled** because its independence from the general category K-3 was not settled. The operationalization gate (C.33) is directed at **converting this description into a measurable perturbation**, without assuming a particular mechanical arrangement of components.

**1. Perturbation (adopted in the draft):** change in the **relative configuration between two specified components, A and B**, with the internal configuration of each component held fixed. The experimental variable is the **magnitude of change in the geometric relation between them**, not the internal change in the shape of either.

**2. Variables (draft):**

| Variable | Role |
|---|---|
| **Relative configuration** | The relative geometric state between A and B |
| **Perturbation magnitude** | Magnitude of the imposed change |
| **Perturbation direction** | Direction of the change within the adopted representation |
| **Component geometry** | Fixed |
| **Internal configuration** | Fixed |
| **Global reference** | Fixed |

No wheels, legs, contact points, or specific geometric arrangement are specified at this stage.

**3. Metric (draft):** `Minimum Static Stability Margin` is retained as the **primary metric**, for tracking the effect of the relative change on stability within the existing experimental frame. **However**, the protocol must also record the **magnitude of the relative geometric change itself** — recording the stability margin alone is not sufficient.

**4. Baseline (draft):**

| Item | Content |
|---|---|
| Nominal state | The nominal state of components A and B |
| Pre-perturbation measurement | Measurement of the relative configuration before perturbation |
| Nominal stability margin | Measurement of the nominal stability margin |
| Comparison | Perturbed vs nominal, with all other model conditions held fixed |

**5. Validity conditions (draft):**

| Condition | Status |
|---|---|
| The change between components is independently measurable | **Required** |
| The internal configuration of neither component changes | **Required** |
| Relative displacement is not mixed with a change in the global pose of the system | **Required** |
| The nominal state is reproducible | **Required** |
| Geometric-invalidity cases are distinguished from loss-of-stability cases | **Required** |
| Comparison between states rests on unified computational conditions | **Required** |

**6. Representation decision (adopted as draft, binding on the protocol):**

**Question:** is the relative configuration between A and B represented by **Relative Position only**, or by **Relative Pose (Position + Orientation)**?

**Adopted (draft):** **Relative Pose** is adopted as the **initial representational frame**, **without assuming that all its components will be perturbed experimentally**. The protocol begins with **one controlled degree of freedom**, to be selected **after the geometric representation is fixed**.

**Binding clarification:** the selection of **which** degree of freedom is perturbed first remains **open** — it is a subsequent decision, not settled in this draft.

**What is NOT settled by this draft (binding):**

| Item | Status |
|---|---|
| Which degree of freedom is perturbed first | **Open** |
| Which two components A and B are | **Open** |
| Specific geometric arrangement | **Open** |
| Campaign start | **Not authorized** |
| Any experiment | **Not authorized** |
| Any data | **Not produced** |

**Status:** the K-3.3 protocol **draft** is recorded; **no experiment is authorized**; **no data is produced**; **no campaign is opened**. The single required output of the gate (C.33) remains the **adopted experimental protocol**. Next question: **which representation component is selected as the first controlled degree of freedom, and which two components A and B are specified?**

### C.33.2 — Stage 3: `Stability margin` — K-3.3 component inventory from the current model

**Status:** Reference only. No experiment, no data, no campaign. The K-3.3 protocol remains **Draft Only**. **A and B are not selected here** — the selection requires the inventory first.

**Binding rationale (adopted):** the first controlled degree of freedom should not be chosen in isolation from A and B; the choice must be applicable to the actual geometric relation between them. Therefore, the **components actually present in the current model** must be extracted before A and B are named.

**Binding scope of the inventory (adopted):** the model used in exp_001–020 is a **three-contact rover with a center of mass**. The inventory below is **restricted to this model**; it is **not** a list of components of a real rover.

**Component inventory from the current model (binding record):**

| # | Component | Geometric representation | Notes |
|---|---|---|---|
| **C-1** | Contact point V0 | 2D point in contact plane | Movable under K-3.1/K-3.2; rotational arc in exp_009–020 |
| **C-2** | Contact point V1 | 2D point in contact plane | Fixed in exp_009–020 |
| **C-3** | Contact point V2 | 2D point in contact plane | Fixed in exp_009–020 |
| **C-4** | Center of mass (COM) | 2D projection on contact plane, with height `com_height` above | Fixed at centroid in exp_001–020 |
| **C-5** | Support triangle | Derived from C-1, C-2, C-3 | Not an independent component — a **derived relation** |
| **C-6** | Circular evaluation path | 2D circle of radius `PATH_AMPLITUDE` around COM projection | Introduced for evaluation only; **not a physical component** |

**Classification of the inventory (binding):**

| Category | Components |
|---|---|
| **Independent geometric components (candidates for A, B)** | **C-1, C-2, C-3, C-4** |
| **Derived relations (not candidates for A, B)** | C-5 (support triangle) |
| **Evaluation artifacts (not candidates for A, B)** | C-6 (circular path) |

**Binding note:** only **C-1, C-2, C-3, C-4** satisfy the three conditions for A, B selection that were adopted:

| Condition | C-1 | C-2 | C-3 | C-4 | C-5 | C-6 |
|---|---|---|---|---|---|---|
| Independent geometric representation | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ |
| Relative Pose can be measured | ✅ | ✅ | ✅ | ✅ | — | — |
| Relative relation can be changed while internal configuration is fixed | ✅ | ✅ | ✅ | ✅ | — | — |

**Consequence (binding):** the possible **A, B pairs** from the current model are among:

| Possible pair | Notes |
|---|---|
| **(C-1, C-2)** | Two contact points |
| **(C-1, C-3)** | Two contact points |
| **(C-2, C-3)** | Two fixed contact points in exp_001–020 |
| **(C-1, C-4)** | Contact point and COM |
| **(C-2, C-4)** | Contact point and COM |
| **(C-3, C-4)** | Contact point and COM |

**What is NOT selected here (binding):**

| Item | Status |
|---|---|
| Which pair is A, B | **Open** |
| Which degree of freedom is perturbed first | **Open** |
| Any experiment | **Not authorized** |
| Any data | **Not produced** |
| Campaign start | **Not authorized** |

**Status:** the component inventory from the current model is **recorded**; **A and B are not selected**; the K-3.3 protocol remains **Draft Only**. Next question: **which pair from {C-1, C-2, C-3, C-4} is selected as A and B, and which component of Relative Pose is chosen as the first controlled degree of freedom?**

### C.33.2a — Stage 3: `Stability margin` — representability constraint on Relative Pose in the current model

**Status:** Reference only. No experiment, no data, no campaign. The K-3.3 protocol remains **Draft Only**. **A and B are not selected.** This annex **records a constraint** on the representation article of C.33.1, without modifying C.33.2's inventory.

**Binding observation (adopted):** the current model contains **geometric points**, not **rigid bodies with local frames**. Consequently:

| Component | Orientation status |
|---|---|
| **V0, V1, V2** | 2D points; no independent orientation |
| **COM projection** | 2D point; no independent orientation |

**Binding consequence:** the statement that *Relative Pose (Position + Orientation)* is measurable for all six pairs requires a structure **not present** in the current inventory. **Relative Position** is measurable for any pair from {C-1, C-2, C-3, C-4}; **Relative Orientation** is **not defined** for the current components.

**Adopted amendment to the representation article of C.33.1 (binding):**

| Item | Status |
|---|---|
| **Relative Pose** | **Initial conceptual frame** |
| **Relative Position** | **Measurable in the current model** |
| **Relative Orientation** | **Not defined for the current components** |
| **First controlled degree of freedom** | **Open** |
| **Pair A, B** | **Open** |

**Binding constraint (adopted):** **no hypothetical local frames are added** merely to preserve Relative Pose. The representation must reflect what the model can actually represent.

**Binding rationale (adopted):** selecting the pair A, B before settling the representability of the geometric relation would force the choice of a variable the model cannot measure as defined.

**Consequence for A, B selection (binding):** the six pairs (C-1, C-2), (C-1, C-3), (C-2, C-3), (C-1, C-4), (C-2, C-4), (C-3, C-4) remain **candidates**, **not selected**. The selection must be based on the **representation actually supported by the model** — i.e., **Relative Position only**, unless a representational extension is explicitly adopted later.

**What is NOT done here (binding):**

| Item | Status |
|---|---|
| Adding local frames | **Not done** |
| Selecting A, B | **Not done** |
| Selecting first controlled degree of freedom | **Not done** |
| Any experiment | **Not authorized** |
| Any data | **Not produced** |
| Campaign start | **Not authorized** |

**Status:** the representability constraint is **recorded**; the representation article of C.33.1 is **amended** (Relative Position measurable; Relative Orientation not defined); the six pairs remain candidates; **A and B are not selected**; the K-3.3 protocol remains **Draft Only**. Next question: **given that only Relative Position is measurable in the current model, which pair from the six candidates is selected as A and B, and which component of Relative Position is chosen as the first controlled degree of freedom?**

### Constraint on the boundary-question resolution

Resolving س١–س٥ must **not** be treated as a decision on C.1–C.9. In particular:

- Choosing "family of measures" for س١ does not fix which measures (C.1).
- Choosing "path level" for س٢ does not fix path-evaluation inputs (C.4).
- Choosing "hard constraint" for س٣ does not fix the threshold or violation semantics (C.8).
- Choosing "independent of L3" for س٤ does not authorize any L3 design decision.
- Choosing a conflict-resolution rule for س٥ does not fix `J_sci` (that belongs to a separate scientific-utility review).

### Note on س٤

س٤ is **not** deferred. Its proper place is among the boundary questions because it determines the limits of Review C itself. Answering it does **not** entail designing L3 or resolving any planner-specific detail.

---

## Substantive questions (C.1–C.9) — pending resolution of س١–س٥

| ID | Question |
|---|---|
| **C.1** | Definition of `R_safe`: what kind of quantity is it (risk function, hard constraint, threshold, or combination)? |
| **C.2** | Inputs of `R_safe`: which Review B quantities enter it (`s_hat`, full `Sigma_loc` or position block, `T_hat`, `Sigma_trv`)? |
| **C.3** | Role of `σθθ`: does it enter `R_safe`? In what form? (Resolves the B.3.5 deferral.) |
| **C.4** | Role of `Sigma_trv` in planning, distinguished explicitly between **path evaluation** (scoring a given path) and **path selection** (choosing among alternatives). The B.6.5 deferral concerns **path selection specifically**; C.4 must resolve whether `Sigma_trv` enters selection, and if so, in what form. |
| **C.5** | How `R_safe` is used in H1 and H2: as a constraint on B1–B3, as an independent measure, or both? |
| **C.6** | Relationship between `R_safe` and `J_sci`: explicit trade-off, hard constraint on `J_sci`, or full separation? |
| **C.7** | Definition of "safety" itself: which risk types are in scope (collision, rollover, slope, localization loss, mission failure)? |
| **C.8** | How `R_safe` is measured empirically: what conditions make a run "safe" or "unsafe"? |
| **C.9** | Anti-leakage in C: `R_safe` must not consume ground-truth **in the operational risk-estimation path**. This does **not** prohibit ground-truth use in post-hoc **Safety evaluation**, which is where ground-truth is required by design (see the three-way distinction below). C.9 resolves how the operational-path prohibition is verified. |

---

## General constraint: three-way distinction (binding on all of Review C)

Throughout Review C, three distinct things must not be conflated:

| Concept | Meaning |
|---|---|
| **Safety estimation** | Estimating risk from operational information |
| **Safety constraint** | Acceptance/rejection conditions related to safety |
| **Safety evaluation** | Measuring what actually happened, using evaluation data — including ground truth where required |

This distinction is binding. It prevents mixing *pre-decision risk estimation* with *post-hoc verification of outcome safety*.

---

## What Review C does not decide

- Reopening any decision from Review B.
- Definition of `J_sci` (belongs to a scientific-utility review).
- Definition of resource policy (Review D).
- Design of the planner (L3).
- Implementation of `R_safe` or any verification mechanism.
- Any authorization for simulation or execution.

---

## Review C — Open Items

| ID | Item | Blocking dependency |
|---|---|---|
| س١ | Single quantity vs family | — |
| س٢ | Path vs motion vs both | — |
| س٣ | Hard constraint vs soft penalty vs both | — |
| س٤ | Independence from L3 | — |
| س٥ | Relation to `J_sci` | — |
| C.1 | Definition of `R_safe` (measure family derivation and classification) | س١–س٥; C.7 structurally closed (v15) — **next open item** |
| C.2 | Inputs of `R_safe` | C.1 |
| C.3 | Role of `σθθ` (resolves B.3.5) | C.1, C.2 |
| C.4 | Role of `Sigma_trv` in path selection (resolves B.6.5) | C.1, C.2 |
| C.5 | Use in H1 and H2 | C.1–C.4 |
| C.6 | Relation to `J_sci` | س٥, C.1 |
| C.7 | Definition of "safety" and risk categories | **Structurally closed (v15)** — acceptance conditions, operational definitions, and thresholds remain for later items |
| C.8 | Empirical measurement of `R_safe` | C.1–C.7 |
| C.9 | Anti-leakage verification | C.2, C.8 |

**Review C is NOT closed.** Only its scope is defined. No boundary or substantive question is resolved. Implementation and simulation remain unauthorized.

---

## Deferred items that Review C resolves

Explicitly deferred from Review B and awaiting resolution in Review C:

- **B.3.5** — use of `σθθ` by L3 → resolved by C.3.
- **B.6.5** — whether `Sigma_trv` enters path selection → resolved by C.4.

Review C does **not** reopen B.3.1, B.3.2, B.6.1, B.6.6, or any other closed Review B decision. It only activates the two deferred items listed above.

---

## Change Log

- **2026-11-30 (v71)** — C.8 **Stage 3 — `Stability margin`, basic physical admissibility constraints on contact forces settled; option (b) adopted with a terminological refinement.** (a) and (c) are **not fully independent** — the **non-negativity of the normal force** is the **mathematical expression** of the **inability of a contact surface to exert a tensile force**; they are adopted as **one rule with two levels** (physical principle + mathematical formulation). **Constraint 1 — unilateral contact (binding):** a contact surface **can push** but **cannot pull** the rover toward it; $f_{n,i} \geq 0$. **Constraint 2 — geometric admissibility (binding):** (1) contact forces applied **only at the actual support points** in the current configuration; (2) **adding fictitious contact points is not permitted**; (3) **changing the support configuration during the equilibrium-existence test is not permitted**; (4) contact-point positions are **tied to rover geometry and terrain surface**. **Deferred (binding):** friction and its limits — **deferred** to the contact-model choice; pressure/material deformation limits — **deferred** to model specification; friction coefficients — **not adopted**; Coulomb model — **not adopted**. **Adopted formulation (binding):** *"Physical admissibility of contact forces requires unilateral contact (non-negative normal force, with no tensile contact force) and geometric consistency with the existing support configuration. Tangential friction constraints and material/contact deformation limits remain open until the contact model is specified."* **Important reservation (binding):** $f_{n,i} = 0$ means the **normal force at a contact point vanishes**, but **does not by itself** mean the rover has tipped over or that the support configuration has actually changed; these cases **require independent examination** when **Candidate 2** is studied. **Adopted decision (binding):** unilateral contact — **adopted**; geometric admissibility — **adopted**; friction constraints — **deferred** to contact model; material/deformation limits — **deferred** to model specification; Coulomb friction — **not adopted**. **Status:** basic physical admissibility constraints **closed** — without adopting a friction model. Next: **equilibrium-stability conditions (Candidate B)** — examination of stability of an existing equilibrium state under small perturbation, following the same independent-examination discipline.

- **2026-11-30 (v107)** — C.33.2a **Stage 3 — `Stability margin`, representability constraint on Relative Pose in the current model — reference only; no experiment, no data, no campaign; A and B not selected.** **Binding observation (adopted):** the current model contains geometric points, not rigid bodies with local frames; V0, V1, V2 are 2D points with no independent orientation; COM projection is a 2D point with no independent orientation. **Binding consequence:** the statement that Relative Pose (Position + Orientation) is measurable for all six pairs requires a structure not present in the current inventory; Relative Position is measurable for any pair from {C-1, C-2, C-3, C-4}; Relative Orientation is not defined for the current components. **Adopted amendment to the representation article of C.33.1 (binding):** Relative Pose — initial conceptual frame; Relative Position — measurable in the current model; Relative Orientation — not defined for the current components; first controlled degree of freedom — open; pair A, B — open. **Binding constraint (adopted):** no hypothetical local frames are added merely to preserve Relative Pose; the representation must reflect what the model can actually represent. **Binding rationale (adopted):** selecting the pair A, B before settling the representability of the geometric relation would force the choice of a variable the model cannot measure as defined. **Consequence for A, B selection (binding):** the six pairs (C-1, C-2), (C-1, C-3), (C-2, C-3), (C-1, C-4), (C-2, C-4), (C-3, C-4) remain candidates, not selected; the selection must be based on the representation actually supported by the model — i.e., Relative Position only, unless a representational extension is explicitly adopted later. **What is NOT done here (binding):** adding local frames — not done; selecting A, B — not done; selecting first controlled degree of freedom — not done; any experiment — not authorized; any data — not produced; campaign start — not authorized. **Status:** the representability constraint is recorded; the representation article of C.33.1 is amended; the six pairs remain candidates; A and B are not selected; the K-3.3 protocol remains Draft Only; next question — **given that only Relative Position is measurable in the current model, which pair from the six candidates is selected as A and B, and which component of Relative Position is chosen as the first controlled degree of freedom?**

- **2026-11-30 (v106)** — C.33.2 **Stage 3 — `Stability margin`, K-3.3 component inventory from the current model — reference only; no experiment, no data, no campaign; A and B not selected.** **Status:** reference only; the K-3.3 protocol remains Draft Only; A and B are not selected here. **Binding rationale (adopted):** the first controlled degree of freedom should not be chosen in isolation from A and B; the choice must be applicable to the actual geometric relation between them; therefore the components actually present in the current model must be extracted before A and B are named. **Binding scope of the inventory (adopted):** the model used in exp_001–020 is a three-contact rover with a center of mass; the inventory is restricted to this model; it is not a list of components of a real rover. **Component inventory from the current model (binding record):** C-1 — contact point V0, 2D point in contact plane, movable under K-3.1/K-3.2, rotational arc in exp_009–020; C-2 — contact point V1, 2D point in contact plane, fixed in exp_009–020; C-3 — contact point V2, 2D point in contact plane, fixed in exp_009–020; C-4 — center of mass (COM), 2D projection on contact plane with height com_height above, fixed at centroid in exp_001–020; C-5 — support triangle, derived from C-1, C-2, C-3, not an independent component but a derived relation; C-6 — circular evaluation path, 2D circle of radius PATH_AMPLITUDE around COM projection, introduced for evaluation only, not a physical component. **Classification of the inventory (binding):** independent geometric components (candidates for A, B) — C-1, C-2, C-3, C-4; derived relations (not candidates for A, B) — C-5 (support triangle); evaluation artifacts (not candidates for A, B) — C-6 (circular path). **Binding note:** only C-1, C-2, C-3, C-4 satisfy the three adopted conditions for A, B selection (independent geometric representation; Relative Pose can be measured; relative relation can be changed while internal configuration is fixed); C-5 and C-6 fail at least one condition. **Consequence (binding):** possible A, B pairs from the current model are among — (C-1, C-2), (C-1, C-3), (C-2, C-3), (C-1, C-4), (C-2, C-4), (C-3, C-4). **What is NOT selected here (binding):** which pair is A, B — **open**; which degree of freedom is perturbed first — **open**; any experiment — **not authorized**; any data — **not produced**; campaign start — **not authorized**. **Status:** the component inventory from the current model is recorded; A and B are not selected; the K-3.3 protocol remains Draft Only; next question — **which pair from {C-1, C-2, C-3, C-4} is selected as A and B, and which component of Relative Pose is chosen as the first controlled degree of freedom?**

- **2026-11-30 (v105)** — C.33.1 **Stage 3 — `Stability margin`, K-3.3 operational protocol draft recorded (no experiment, no data, no campaign authorization).** **Status:** draft only; the protocol is a single experimental protocol awaiting adoption; no experiment is authorized; no data is produced; no campaign is opened. **Binding reference (adopted):** K-3.3 is recorded in the working log as *Relative configuration change between two components*; it remained **Unsettled** because its independence from the general category K-3 was not settled; the operationalization gate (C.33) is directed at converting this description into a measurable perturbation, without assuming a particular mechanical arrangement of components. **1. Perturbation (adopted in the draft):** change in the relative configuration between two specified components, A and B, with the internal configuration of each component held fixed; the experimental variable is the magnitude of change in the geometric relation between them, not the internal change in the shape of either. **2. Variables (draft):** relative configuration — the relative geometric state between A and B; perturbation magnitude — magnitude of the imposed change; perturbation direction — direction of the change within the adopted representation; component geometry — fixed; internal configuration — fixed; global reference — fixed; no wheels, legs, contact points, or specific geometric arrangement specified at this stage. **3. Metric (draft):** Minimum Static Stability Margin retained as the primary metric for tracking the effect of the relative change on stability within the existing experimental frame; the protocol must also record the magnitude of the relative geometric change itself. **4. Baseline (draft):** nominal state of components A and B; pre-perturbation measurement of the relative configuration; nominal stability margin; comparison of perturbed vs nominal with all other model conditions held fixed. **5. Validity conditions (draft):** the change between components is independently measurable; the internal configuration of neither component changes; relative displacement is not mixed with a change in the global pose of the system; the nominal state is reproducible; geometric-invalidity cases are distinguished from loss-of-stability cases; comparison between states rests on unified computational conditions — **all required**. **6. Representation decision (adopted as draft, binding on the protocol):** question — is the relative configuration between A and B represented by Relative Position only, or by Relative Pose (Position + Orientation)?; adopted (draft) — **Relative Pose** as the initial representational frame, without assuming that all its components will be perturbed experimentally; the protocol begins with one controlled degree of freedom, to be selected after the geometric representation is fixed; binding clarification — the selection of which degree of freedom is perturbed first remains **open**. **What is NOT settled by this draft (binding):** which degree of freedom is perturbed first — **open**; which two components A and B are — **open**; specific geometric arrangement — **open**; campaign start — **not authorized**; any experiment — **not authorized**; any data — **not produced**. **Status:** the K-3.3 protocol draft is recorded; no experiment is authorized; no data is produced; no campaign is opened; the single required output of the gate (C.33) remains the adopted experimental protocol; next question — **which representation component is selected as the first controlled degree of freedom, and which two components A and B are specified?**

- **2026-11-30 (v104)** — C.33 **Stage 3 — `Stability margin`, K-3.3 experimental operationalization gate opened: no experiment authorized until a protocol is explicitly adopted.** **Status:** settled; the gate is opened; no experiment is authorized; the campaign start remains an independent decision. **Binding reference state (adopted):** K-3.1 — **provisionally accepted**, experimental campaign **closed**; K-3.2 — **provisionally accepted**, experimental campaign **closed**; K-3.3 — **unsettled**, no operational definition, no experimental protocol yet. **Binding rationale (adopted):** moving directly to experiments without an operational definition of K-3.3 would repeat the problem encountered at the start of K-3.2 — an element nominally identified but not ready for testing; the preparatory gate prevents this. **Gate scope (binding):** reopening the conceptual classification — **not permitted**; revisiting K-3.1 or K-3.2 — **not permitted**; adding new elements to the scope — **not permitted**; running experiments before explicit protocol adoption — **not permitted**; adopting the experimental protocol — **required output of this gate**. **Required output (binding, single):** *an experimental protocol specifying: the perturbation, the variables, the metric, the baseline, and the validity conditions of results.* **Decision required after the gate (binding):** the start of the K-3.3 campaign remains an independent decision — not opened automatically by this gate. **Sequence preserved (binding):** K-3.1 → K-3.2 → K-3.3. **Rule preserved (binding):** any unsettled element requires explicit authorization before entering experiments. **Status:** the K-3.3 operationalization gate is open; no experiment is authorized; the required output is a single experimental protocol; the campaign start remains an independent decision; next question — **what is the operational definition of K-3.3 (the perturbation), and what protocol follows from it?**

- **2026-11-30 (v103)** — C.32.5 **Stage 3 — `Stability margin`, D-1 criterion for identifying a Candidate element adopted.** **Status:** settled; the three-test criterion is adopted; **no new element is adopted**; C.14–C.30 are not reopened; C.33 is not opened; no transition to Representation. **Adopted question (binding):** *What makes a proposal a specific element within the category, rather than a restatement of the category itself?* **Three-test criterion (adopted, binding):** **Specificity** — does the proposal specify a particular aspect of dynamic change, rather than renaming the category?; **Distinguishability** — can it be conceptually distinguished from other proposals without assuming physical independence?; **Experimental relevance** — can it later lead to a distinguishable experimental condition or perturbation type that can be represented? **Classification rules (binding):** Category restatement — fails the first test (Specificity); Unsettled — passes the first, but distinction from other proposals is unclear (Distinguishability); Specific form / instance — a particular form of a more general element; Candidate element (eligible) — passes all three tests, eligible for consideration for adoption, not finally adopted. **Binding note:** experimental relevance is the **governing test**, applying the constraint of C.32.4 — it prevents the criterion from becoming a classificatory layer isolated from experiment. **Initial application (binding, provisional):** D-1.1 state of motion change — **rejected — category restatement**; D-1.2 rest-state change — **unsettled — may be a specific form**; D-1.3 motion-pattern change — **unsettled — conceptual distinctness not established**. **Unresolved point (binding):** can `Rest-state change` be an independent element, or is it a specific form of dynamic-state change? The criterion alone does not permit settling this before the conceptual meaning of `rest-state change` is clarified. **Boundaries of this step (binding):** adoption of new elements — not made; reopening C.14–C.30 — not made; opening C.33 — not made; transition to Representation — not made; D-1 currently yields an adopted Candidate element — **no** — the criterion is adopted, not the elements. **Status:** the D-1 criterion is adopted as binding; no candidate element is currently adopted within D-1; D-1.1 is rejected as category restatement; D-1.2 and D-1.3 remain unsettled; next question — **what is conceptually meant by `rest-state change`, and can it be settled as a specific form rather than an independent element?**

- **2026-11-30 (v102)** — C.32.4 **Stage 3 — `Stability margin`, methodological principle adopted: classification serves experimental operationalization, not an independent documentation endpoint.** **Status:** settled; the principle is adopted as a **binding constraint on subsequent stages**, without opening C.33 and without bypassing the adopted sequence. **Principle (adopted, binding):** *The conceptual classification must serve experimental operationalization, not become an independent documentation endpoint.* **Binding application:** every subsequent classificatory decision must serve a later experimental question, or prepare the way for Representation; a decision that serves neither is recorded as a deferred case, not as a new documentation layer. **Binding clarification (adopted):** what has been accomplished in Stage 3 is conceptual classification construction, not experimental testing of rover stability; Representation has not yet been reached, nor has an experimental protocol; this is not a failure — it is the sequence adopted (Conceptual Definition → Conceptual Scope → Element Selection → Representation); the principle prevents the sequence from becoming an end in itself. **What is currently in place (binding record):** definitions of the three families — **closed**; classificatory scopes — **determined**; element-selection framework — **adopted** (C.31); element extraction and review rounds — **in progress** (C.32.1–C.32.3); final adopted set of elements — **not yet adopted**; computable or measurable representation — **not yet determined**; experimental test of rover stability — **not yet reached**. **Adopted transition path (binding):** (1) settle the D-1 question; (2) settle the C-1 question; (3) complete element selection within the existing categories, keeping unsettled cases visible; (4) move to Representation to determine how the selected elements are represented; (5) build an experimental protocol and test rover stability under the specified perturbations. **Binding constraints on the transition path:** opening C.33 now — **not proposed**; bypassing the adopted stages — **not proposed**; documentation as an independent goal — **not permitted**; final goal — **a protocol able to test whether the rover maintains stability, under which perturbations, and with what stability margin**. **Status:** the principle is adopted as binding; the transition path is recorded; C.33 is not opened; the adopted sequence is not bypassed; next steps — **settle the D-1 question, then the C-1 question — each in its own place, not merged.**

- **2026-11-30 (v101)** — C.32.3 **Stage 3 — `Stability margin`, review round: D-1, D-2, C-1 — level and distinctness — annex to C.32.2/C.32.1 (not a new decision); hierarchy adjustment adopted.** **Status:** applied; all states provisional; **C.14–C.30 are not reopened**; **C.33 is not opened**; C.32.2 remains an extraction round of proposed candidates; C.32.1 remains open; no transition to Representation or Measurement. **Governing question (adopted):** *Within D-1, D-2, and C-1: what distinguishes a candidate element from a category restatement, and from a specific form — and is the direct/indirect distinction in D-2 an element-level classification or a description of influence paths?* **Axis 1 — D-1 (binding record):** D-1.1 state of motion change — **rejected — category restatement**; D-1.2 rest-state change — **unsettled — possible specific form**; D-1.3 motion-pattern change — **unsettled — level and distinctness**; result: D-1 currently yields no adopted Candidate element. **Axis 2 — D-2 (binding record):** D-2.1 direct external mechanical influence — **unsettled** (the direct/indirect distinction assumes an influence path or causal relation not adopted in C.23); D-2.2 indirect external mechanical influence — **unsettled** (same issue; a linguistic difference does not establish classificatory independence); D-2.4 constant external influence — **rejected at this stage** (the constancy description assumes a temporal judgment; rejecting D-2.3 does not justify accepting D-2.4); result: the direct/indirect distinction is not an element-level classification at this stage — it is a description of influence paths, requiring an independent decision; D-2 currently yields no adopted Candidate element. **Axis 3 — C-1 (binding record, hierarchy adjusted):** C-1.1 contact → no-contact — **specific form**, corresponds to loss of contact (C-3); C-1.2 no-contact → contact — **specific form**, corresponds to the **reverse transition** (restoration of contact) — **not a form under C-3**; C-1.3 contact-pattern change without loss — **unsettled** ("pattern" unspecified; may mix contact-state change with geometric change, C.24); C-1.4 change in number of contact points — **unsettled** (may assume a specific contact structure); **binding hierarchy note (adopted):** C-1.1 and C-1.2 are specific transition forms of contact-state change; C-1.1 corresponds to loss of contact (C-3), whereas C-1.2 corresponds to the reverse transition; **C-3 is not widened** to include restoration of contact; it remains a specific form of loss of contact; result: C-1 currently yields no adopted Candidate element; it yields two specific transition forms (C-1.1, C-1.2), with C-1.1 corresponding to C-3 and C-1.2 corresponding to the reverse transition. **C-2 — independent classificatory question (binding):** question — is `Contact-state categories` in C.27 merely an organizational level, or is the later creation of a set of sub-categories within it required? decision — C-2 is kept outside element adoption in this round; the sub-category decision is deferred until its position within the three levels is clarified; describing `unilateral contact` as a category does not automatically mean it is a suitable sub-category in the current classification; C-2.1, C-2.2, C-2.3 are **rejected as elements** and are **not** simultaneously adopted as sub-categories — their status is **suspended** pending an independent decision. **Final tally after the review (provisional, binding):** Accepted provisionally — **2** (K-3.1, K-3.2); Specific forms — **3** (C-1.1 corresponding to C-3, C-1.2 reverse transition, C-3); Unsettled — **7** (K-3.3, D-1.2, D-1.3, D-2.1, D-2.2, C-1.3, C-1.4); Rejected — **7** (D-1.1, D-1.4, D-2.3, D-2.4, C-2.1, C-2.2, C-2.3); Suspended — **C-2 itself** (independent decision required). **Binding note:** there is currently no adopted Candidate element from D-1, D-2, or C-1; the only provisionally accepted items are K-3.1 and K-3.2; this sharp decrease from the previous ten reflects higher consistency with the framework, not a failure of the round. **Next questions (adopted, kept separate):** (1) **D-1** — what makes a proposal a specific element within the category, rather than a restatement of the category itself? (2) **C-1** — when is a proposal a specific transition form, and when is it a more general conceptual element? **Binding note:** the two questions are kept separate — one criterion for two different classificatory levels would blur the distinction the round was meant to settle. **Status:** the review round is applied; 2 provisionally accepted; 3 specific forms; 7 unsettled; 7 rejected; C-2 suspended pending an independent decision; C.32.1 remains open as Pending Level Normalization; next questions (separate): (1) D-1 — what makes a proposal a specific element rather than a category restatement? (2) C-1 — when is a proposal a specific transition form, and when a more general conceptual element?

- **2026-11-30 (v100)** — C.32.3 **Stage 3 — `Stability margin`, review round: D-1, D-2, C-1 — level and distinctness — annex to C.32.2/C.32.1 (not a new decision).** **Status:** applied; all states provisional; **C.14–C.30 are not reopened**; **C.33 is not opened**; C.32.2 remains an extraction round of proposed candidates; C.32.1 remains open; no transition to Representation or Measurement. **Governing question (adopted):** *Within D-1, D-2, and C-1: what distinguishes a candidate element from a category restatement, and from a specific form — and is the direct/indirect distinction in D-2 an element-level classification or a description of influence paths?* **Axis 1 — D-1 (binding record):** D-1.1 state of motion change — **rejected — category restatement**; D-1.2 rest-state change — **unsettled — possible specific form**; D-1.3 motion-pattern change — **unsettled — level and distinctness**; result: D-1 currently yields no adopted Candidate element. **Axis 2 — D-2 (binding record):** D-2.1 direct external mechanical influence — **unsettled** (the direct/indirect distinction assumes an influence path or causal relation not adopted in C.23); D-2.2 indirect external mechanical influence — **unsettled** (same issue; a linguistic difference does not establish classificatory independence); D-2.4 constant external influence — **rejected at this stage** (the constancy description assumes a temporal judgment; rejecting D-2.3 does not justify accepting D-2.4); result: the direct/indirect distinction is not an element-level classification at this stage — it is a description of influence paths, requiring an independent decision; D-2 currently yields no adopted Candidate element. **Axis 3 — C-1 (binding record):** C-1.1 contact → no-contact — **specific form**; C-1.2 no-contact → contact — **specific form** (binding re-classification: the opposite direction cannot be a Candidate element merely because the direction differs); C-1.3 contact-pattern change without loss — **unsettled** ("pattern" unspecified; may mix contact-state change with geometric change, C.24); C-1.4 change in number of contact points — **unsettled** (may assume a specific contact structure); result: C-1 currently yields no adopted Candidate element; it yields two specific forms (C-1.1, C-1.2) under C-3. **C-2 — independent classificatory question (binding):** question — is `Contact-state categories` in C.27 merely an organizational level, or is the later creation of a set of sub-categories within it required? decision — C-2 is kept outside element adoption in this round; the sub-category decision is deferred until its position within the three levels is clarified; describing `unilateral contact` as a category does not automatically mean it is a suitable sub-category in the current classification; C-2.1, C-2.2, C-2.3 are **rejected as elements** and are **not** simultaneously adopted as sub-categories — their status is **suspended** pending an independent decision. **Final tally after the review (provisional, binding):** Accepted provisionally — **2** (K-3.1, K-3.2); Specific forms — **3** (C-1.1, C-1.2, C-3); Unsettled — **7** (K-3.3, D-1.2, D-1.3, D-2.1, D-2.2, C-1.3, C-1.4); Rejected — **7** (D-1.1, D-1.4, D-2.3, D-2.4, C-2.1, C-2.2, C-2.3); Suspended — **C-2 itself** (independent decision required). **Binding note:** there is currently no adopted Candidate element from D-1, D-2, or C-1; the only provisionally accepted items are K-3.1 and K-3.2; this sharp decrease from the previous ten reflects higher consistency with the framework, not a failure of the round. **Status:** the review round is applied; 2 provisionally accepted; 3 specific forms; 7 unsettled; 7 rejected; C-2 suspended pending an independent decision; C.32.1 remains open as Pending Level Normalization; next question — **what criterion distinguishes an "element" from a "category restatement" within D-1 — and what criterion distinguishes "element" from "specific form" within C-1 — so that the unsettled items can be resolved?**

- **2026-11-30 (v99)** — C.32.2 **Stage 3 — `Stability margin`, extraction round: proposed elements within the five categories — annex to C.32.1 (not a new decision).** **Status:** applied; the extraction round is proposed; no element is finally adopted; **C.14–C.30 are not reopened**; no transition to representation or measurement. **Governing question (adopted):** *Which specific, conceptually identifiable elements can be extracted within each established classificatory category, without introducing a new category, changing a closed definition, or prematurely specifying variables or representations?* **Binding rule of the round:** no new category; no reopening a closed definition; no variables or representation; any candidate that reproduces an existing category or assumes a variable → **Rejected** or **Unsettled**, not Candidate element. **Category K-3 (binding record):** K-3.1 relative distance change — candidate element, compatible with C.20, within K-3, no variable assumed — **accepted**; K-3.2 relative angle change — **accepted**; K-3.3 relative configuration change — **unsettled** (may be a duplicate of K-3). **Category D-1 (binding record):** D-1.1 state of motion change — **accepted**; D-1.2 rest-state change — **accepted**; D-1.3 motion-pattern change — **accepted**; D-1.4 rate of motion change — **rejected** (entails a quantitative variable, C.31/item 5). **Category D-2 (binding record):** D-2.1 direct external mechanical influence — **accepted**; D-2.2 indirect external mechanical influence — **accepted**; D-2.3 time-varying external influence — **rejected** (entails a time frame and representation); D-2.4 constant external influence — **accepted**. **Category C-1 (binding record):** C-1.1 contact → no-contact transition — **specific form** of C-3, not an independent element; C-1.2 no-contact → contact transition — **accepted**; C-1.3 contact-pattern change without loss — **accepted**; C-1.4 change in number of contact points — **unsettled** (may assume a specific contact structure, deferred). **Category C-2 (binding record):** C-2.1 unilateral contact category — **rejected as element** (a category per C.27, not an element); C-2.2 multi-point contact category — **rejected as element**; C-2.3 continuous contact category — **rejected as element**. **Binding note on C-2:** C-2 is the category of categories — it organizes contact-state categories; extracting elements from it means extracting sub-categories, not elements; this falls outside the scope of the current question and requires an independent decision. **Tally after the round (binding):** Accepted (pending independent adoption) — **10** (K-3.1, K-3.2, D-1.1, D-1.2, D-1.3, D-2.1, D-2.2, D-2.4, C-1.2, C-1.3); Specific form — **2** (C-1.1 under C-3; C-3 from v98); Rejected — **5** (D-1.4, D-2.3, C-2.1, C-2.2, C-2.3); Unsettled — **2** (K-3.3, C-1.4); Sub-categories requiring a decision — **3** (C-2.1, C-2.2, C-2.3). **Binding notes on the round:** (1) Accepted here is not final adoption — it requires an independent decision; (2) C-2 produces no elements — it is the category of categories; extracting elements from it requires a decision on sub-categories; (3) C-1.1 is a form under C-3, not an independent element — consistent with the classification of C-3 in v98; (4) no transition to representation or measurement. **Status:** the extraction round is applied; 10 candidate elements accepted pending independent adoption; 2 specific forms; 5 rejected; 2 unsettled; 3 sub-categories requiring a decision; C.32.1 remains open as Pending Level Normalization; next question — **are the accepted candidate elements adopted as a working basis, and how is the sub-category question in C-2 resolved?**

- **2026-11-30 (v98)** — C.32.1 **Corrective annex — `Level Normalization` count correction and `C-3` level assignment: applied (corrective annex to C.32.1, not a new decision).** **Correction 1 — `Unsettled` count (binding):** the previous tally incorrectly listed D-1, D-2, C-1, C-2 as unsettled although they are classified as **Classificatory categories**; the corrected tally is: **candidate elements — 2** (K-1, K-2); **classificatory categories — 5** (K-3, D-1, D-2, C-1, C-2); **unsettled — 2** (D-5, C-5); **rejected — 5** (K-4, K-5, D-3, D-4, C-4); **specific forms / instances — 1** (C-3). **Correction 2 — level of `C-3` (binding):** `Loss of contact` is assigned the level of **Specific form / instance** of `Contact-state change`, **not** an independent **Candidate element**; binding rationale: loss of contact is not a general conceptual element but a specific form of contact-state change; keeping it at the Candidate element level would have inflated the list without classificatory justification and would have reproduced the very level mixing addressed for D-1, D-2, C-1, C-2; this constitutes the first actual declaration at the Specific form / instance level. **Final tally after correction (binding):** candidate elements — K-1 (Position change), K-2 (Orientation change) — **2 only**; classificatory categories — K-3, D-1, D-2, C-1, C-2 — **5**; specific forms / instances — C-3 (Loss of contact) — **1**; unsettled — D-5, C-5 — **2**; rejected — K-4, K-5, D-3, D-4, C-4 — **5**. **Binding note:** C.32.1 remains open as `Pending Level Normalization` until specific elements are extracted within the re-classified categories (K-3, D-1, D-2, C-1, C-2); this step is not yet complete. **Status:** the corrective annex is applied; the corrected tally is 2 candidate elements, 5 classificatory categories, 1 specific form, 2 unsettled, 5 rejected; C.32.1 remains open as Pending Level Normalization; next question — **what specific elements are extracted within the re-classified categories (K-3, D-1, D-2, C-1, C-2)?**

- **2026-11-30 (v97)** — C.32.1 **Annex — `Candidate Level Normalization`: applied (annex to C.32.1, not a new decision).** **Status:** the first candidate inventory is retained as `First Candidate Inventory — Pending Level Normalization`; its Accepted/Rejected/Unsettled states are **provisional** until normalization is complete; **C.14–C.30 are not reopened**. **Binding methodological observation (adopted):** several candidates from the first round **restate categories or definitional boundaries** rather than extracting elements from them — contrary to the **second rejection rule of C.31** (no mixing of processing levels); this does not require reopening C.14–C.30, but reveals that some candidates require **re-classification within the Element Selection stage itself**. **Three levels adopted for classification (binding):** **Classificatory category** — the category that organizes the field (e.g. Dynamic-state-related elements; Contact-state categories); **Candidate element** — the specific conceptual element candidate for selection (e.g. Position change; Loss of contact); **Specific form / instance** — a specific form falling under an element or category (e.g. Contact-state transition; Geometric relation variation). **Track 1 — Kinematic (binding record):** K-1 position change — **candidate element**, sound as is; K-2 orientation change — **candidate element**, sound as is; K-3 relative geometric configuration change — **classificatory category** (or intermediate level), not a specific element, requires re-classification. **Track 2 — Dynamic (binding record):** D-1 dynamic state of motion change — **classificatory category** (restates the definition/category, not an element); specific elements must be extracted within it; D-2 external mechanical influence — **classificatory category** (restates one of the two categories of C.23); specific elements must be extracted within it; D-5 motion-state change caused by external influence — **unsettled — level must first be determined**. **Track 3 — Contact-related (binding record):** C-1 contact-state change — **classificatory category** (restates the definitional boundary of C.26); specific elements must be extracted within it; C-2 contact-state category — **classificatory category** per C.27, not a specific element; C-3 loss of contact — **candidate element**, a specific form examinable within contact-state changes; C-5 geometric change affecting contact without changing contact state — **unsettled — level must first be determined**. **Result after Level Normalization (binding):** classificatory category — K-3, D-1, D-2, C-1, C-2; candidate element — K-1, K-2, C-3; specific form / instance — none yet declared; unsettled (level to be determined) — D-5, C-5. **Provisional states after Level Normalization (binding):** Accepted — **3 only** (K-1, K-2, C-3); Rejected — 5 (unchanged); Unsettled — **4** (D-5, C-5, plus D-1, D-2, C-1, C-2 no longer Accepted as elements but not rejected — classified as categories); Classificatory categories (re-classified) — K-3, D-1, D-2, C-1, C-2. **Binding note:** re-classification does not discard D-1, D-2, C-1, C-2 — it moves them from the level of element to the level of category, and opens the need to extract specific elements within them in a subsequent round. **Boundaries of this step (binding):** final adoption of any element — **not made**; reopening C.14–C.30 — **not made**; transition to representation or measurement — **not made**; Accepted/Rejected/Unsettled states — **provisional** until examination is complete; C.32.1 — **remains open** as Pending Level Normalization until specific elements are extracted within the re-classified categories. **Status:** the first candidate inventory is retained as `First Candidate Inventory — Pending Level Normalization`; Level Normalization is applied; **3 candidate elements** (K-1, K-2, C-3) and **5 classificatory categories** (K-3, D-1, D-2, C-1, C-2) are identified; **4 cases remain unsettled**; next question — **what specific elements are extracted within the re-classified categories (K-3, D-1, D-2, C-1, C-2)?**

- **2026-11-30 (v96)** — C.32.1 **Stage 3 — `Stability margin`, first element-selection round: proposed candidates — annex to C.32 (not a new decision).** **Binding distinction (adopted):** Proposed — candidate submitted for examination, not yet adopted; Accepted — passed C.31 acceptance rules, pending independent adoption; Rejected — fails C.31 rules, may be reconsidered at Representation stage; Unsettled — cannot be clearly assigned, no forced classification (C.31/item 4). **Track 1 — Kinematic (binding record):** K-1 position change — compatible with the closed definition (C.14–C.20), within scope, distinguishable — **accepted**; K-2 orientation change — **accepted**; K-3 relative geometric configuration change — compatible with C.20, within scope — **accepted**; K-4 velocity — **rejected at this stage** (entails a quantitative variable and reference frame; deferred under C.31/item 5); K-5 acceleration — **rejected at this stage** (entails a quantitative variable and representation). **Track 2 — Dynamic (binding record):** D-1 dynamic state of motion change — compatible with C.21–C.22, within Dynamic-state-related (C.23) — **accepted**; D-2 external mechanical influence — compatible, within External-mechanical-influence-related (C.23) — **accepted**; D-3 force — **rejected at this stage**; D-4 torque — **rejected at this stage**; D-5 motion-state change caused by external influence — **unsettled** (could be assigned to Dynamic-state-related or External-mechanical-influence-related; no forced classification). **Track 3 — Contact-related (binding record):** C-1 contact-state change — compatible with C.25–C.26, within Contact-state changes (C.27) — **accepted**; C-2 contact-state category — compatible, within Contact-state categories (C.27) — **accepted**; C-3 loss of contact — compatible as a form of contact-state change, no variable assumed — **accepted as a subtype of C-1, not an independent element**; C-4 contact force — **rejected at this stage**; C-5 geometric change affecting contact without changing the contact state itself — **unsettled** (may fall outside the closed definition of C.26; no forced classification). **Binding notes on this round:** (1) Accepted here is not final adoption — it is the result of evaluation against C.31 and requires an independent decision to fix; (2) Rejected for methodological, not conceptual, reasons — velocity, acceleration, force, and torque are not outside the families, but entail a quantitative variable and representation, deferred under C.31/item 5; they may be reconsidered at the Representation stage; (3) Unsettled is recorded, not settled — per the binding constraint added to item 4 of C.31; (4) C-3 (loss of contact) is recorded as a subtype of C-1, not an independent element; (5) no transition to representation or measurement in this round. **Status:** the first candidate inventory is proposed across the three tracks; no candidate is finally adopted; next question — **is the candidate inventory accepted as a working basis for the next round — and which Accepted candidates are to be adopted independently?**

- **2026-11-30 (v95)** — C.32 **Stage 3 — `Stability margin`, first element-selection question posed: unified in form, posed in parallel across the three tracks — option adopted as stated.** **Shared question (adopted):** *Which conceptually identifiable elements fall within the established classificatory scope of each perturbation family, while remaining consistent with its closed conceptual definition?* **Application (binding) — three independent tracks:** Kinematic — elements falling within the classificatory scope of Kinematic; Dynamic — elements falling within the two categories: Dynamic-state-related and External-mechanical-influence-related; Contact-related — elements falling within the scope of Contact-state categories and Contact-state changes. **Boundaries of this step (binding):** adoption of any element in advance — **not made**; assumption that every category must yield the same number of elements — **not made**; imposition of list completeness — **not made**; clearly unassignable cases — **remain unsettled**; transition to representation or measurement — **not made**. **Binding rationale (adopted):** a single question in method, three independent tracks in content — preserves true parallelism and prevents introducing an implicit ordering among the families. **Status:** the first element-selection question is posed across the three tracks; no element has yet been adopted or rejected; the three tracks are open in parallel; next question — **which elements are proposed within each track, and how are they evaluated against the Acceptance and Rejection Rules (C.31)?**

- **2026-11-30 (v94)** — C.31 **Stage 3 — `Stability margin`, `Element Selection` stage opened; shared framework adopted: option (c) — parallel, within a shared framework — adopted, with five framework items (Question Structure; Acceptance Rule; Rejection Rule; Classification Containment with the binding constraint that containment means classificatory assignment, not physical independence, and that unassignable cases are recorded as unsettled; Deferred Commitments).** **Binding distinction (adopted):** the transition to Element Selection is no longer being tested; it has been settled positively in C.30; what begins now is the next level of work. **Option adopted (binding record):** **(a) Sequential** — not adopted; **(b) Parallel, family by family** — not adopted; **(c) Parallel, within a shared framework** — adopted. **Binding rationale (adopted):** option (a) imposes an ordering for which there is no conceptual justification now; option (b) risks leakage between tracks without a governing framework; option (c) preserves what was adopted in C.23 and C.27 and prevents the shared stage from becoming a mixing of levels. **Shared framework (binding) — five items adopted:** **1. Question Structure** — the element-selection question is posed in a unified form, taking into account each family's specific classificatory categories; **2. Acceptance Rule** — an element is accepted if it is compatible with the family's closed conceptual definition, falls within its classificatory scope, and is classificatory distinguishable; **3. Rejection Rule** — an element is rejected if it mixes processing levels, assumes a variable or representation, or entails reopening a closed definition; **4. Classification Containment** — each element is assigned to one classificatory family at this stage; binding constraint: containment does not mean each element must be physically independent or that effects do not overlap, but means classificatory assignment to one family at this stage; if an element cannot be clearly assigned, no forced classification is imposed — it is recorded as an unsettled case; **5. Deferred Commitments** — no selection of quantitative variables, reference frame, mathematical representation, mechanical model, or software implementation. **Decision boundaries (binding):** the three families — opened in parallel; each family — independent selection track; shared framework — governs the method of selection, not its content; transfer of elements or categories between families merely by similarity — not permitted; reopening C.14–C.30 automatically — not permitted. **Adopted decision (binding):** stage — Element Selection — opened; ordering — parallel, within a shared framework; framework items — five; classification containment — one family per element, no forced classification, unsettled cases recorded; physical independence — not assumed; variables / representation / mechanical model / software — deferred; reopening C.14–C.30 — not automatic; actual selections — begin only after this decision is documented. **Status:** the Element Selection stage is opened; the shared framework is adopted; actual selections begin after this documentation.

- **2026-11-30 (v93)** — C.31 **Stage 3 — `Stability margin`, `Element Selection` stage opened; shared framework adopted: option (c) — parallel, within a shared framework — adopted.** **Binding distinction (adopted):** the transition to `Element Selection` is no longer being tested; it has been settled positively in C.30; what begins now is the next level of work. **Option adopted (binding record):** **(a) Sequential** — open one family completely, then the next — **not adopted**; **(b) Parallel, family by family** — open the three families together, each in an independent track — **not adopted**; **(c) Parallel, within a shared framework** — open the three families together within a shared framework that determines the shape of the question and the selection rules, while preserving the classificatory independence of each family's content — **adopted**. **Binding rationale (adopted):** option (a) imposes an ordering for which there is no conceptual justification now; option (b) risks leakage between tracks without a governing framework; option (c) preserves what was adopted in C.23 and C.27 (the same distinction between organization and elements across the three families) and prevents the shared stage from becoming a mixing of levels. **Shared framework (binding) — five items adopted:** **1. Question Structure** — the element-selection question is posed in a unified form, taking into account each family's specific classificatory categories; **2. Acceptance Rule** — an element is accepted if it is compatible with the family's closed conceptual definition, falls within its classificatory scope, and is classificatory distinguishable; **3. Rejection Rule** — an element is rejected if it mixes processing levels, assumes a variable or representation, or entails reopening a closed definition; **4. Classification Containment** — each element is assigned to one classificatory family at this stage; binding constraint: containment does not mean each element must be physically independent or that effects do not overlap, but means classificatory assignment to one family at this stage; if an element cannot be clearly assigned, no forced classification is imposed — it is recorded as an unsettled case; **5. Deferred Commitments** — no selection of quantitative variables, reference frame, mathematical representation, mechanical model, or software implementation. **Decision boundaries (binding):** the three families — **opened in parallel**; each family — **independent selection track**; shared framework — **governs the method of selection, not its content**; transfer of elements or categories between families merely by similarity — **not permitted**; reopening C.14–C.30 automatically — **not permitted**. **Adopted decision (binding):** stage — **Element Selection** — **opened**; ordering — **parallel, within a shared framework**; framework items — **five**, as above; classification containment — **one family per element**, no forced classification, unsettled cases recorded; physical independence — **not assumed**; variables / representation / mechanical model / software — **deferred**; reopening C.14–C.30 — **not automatic**; actual selections — **begin only after this decision is documented**. **Status:** the Element Selection stage is opened; the shared framework is adopted; actual selections begin after this documentation; next question — **what is the first element-selection question posed within the shared framework — and to which family does it belong?**

- **2026-11-30 (v92)** — C.30 **Stage 3 — `Stability margin`, application of the C.29 criterion: classificatory consistency of the three families — result positive.** **Status:** applied; the combined consistency criterion of C.29 is applied to the three families; **result: the classificatory structure is consistent enough to move to the next stage**; the result is **strictly classificatory** — it does not reopen any closed definition or widen any closed scope; any modification requires an independent, justified decision (C.28). **Scope of the application (binding):** an examination of the classificatory review, not yet a mechanical, experimental, or software test; the result does not authorize modification of closed definitions or scopes. **1. Level consistency — result: satisfied:** Kinematic — definition **closed** (C.14–C.20), scope **closed** (C.14–C.20), element selection **not settled here** (not yet opened), representation **deferred**; Dynamic — definition **closed** (C.21–C.22), scope **closed** (C.23), element selection **open** (not selected), representation **deferred**; Contact-related — definition **closed** (C.24–C.26), scope **open around contact-state change** (C.27), element selection **open** (not selected), representation **deferred**; the three families operate according to the same methodological sequence; **no** family has moved to Representation; **no** specific element has been selected in any; note on Kinematic — "not settled here" means the element level was not opened in C.14–C.20, which is consistency of level, not a deficiency. **2. Boundary consistency — result: satisfied:** Kinematic — change in the kinematic state or in spatial geometric relations; Dynamic — change in the dynamic state of motion or in external mechanical influences; Contact-related — change related to the contact state itself (C.25–C.26); each family has a distinguished conceptual criterion; the constraints adopted in C.20, C.23, and C.26 do not overlap definitionally; no physical independence was assumed in any decision. **3. Classification consistency — result: satisfied:** Kinematic — conceptually closed (C.14–C.20) — **closed**; Dynamic — two open categories: Dynamic-state-related / External-mechanical-influence-related (C.23) — **closed as organization, open as elements**; Contact-related — two open levels: Contact-state categories / Contact-state changes (C.27) — **closed as organization, open as elements**; all families adopt a conceptually open, non-inventoried organization — no closed list, no mandatory elements, no presumption of completeness. **Overall result (binding):** Level consistency — **satisfied**; Boundary consistency — **satisfied**; Classification consistency — **satisfied**; Overall — **the classificatory structure is consistent enough to move to the next stage**. **Binding constraints on the result:** nature of the result — **classificatory only** (not mechanical, experimental, or software); reopening closed definitions — **not authorized**; widening closed scopes — **not authorized**; route for any modification — **independent, justified decision** (C.28); transition to Element Selection — **not automatic** — requires an independent decision specifying which family is opened first, and on what logic; physical independence of families — **not assumed**. **Status:** the combined consistency criterion of C.29 is applied; the result is positive — the classificatory structure is consistent enough to move to the next stage; the result authorizes no modification of closed definitions or scopes, and does not automatically open Element Selection; next question — **which family is opened first in Element Selection, and on what logic?**

- **2026-11-30 (v91)** — C.29 **Stage 3 — `Stability margin`, consistency criterion for the joint classificatory review settled: option (d) — combined consistency criterion — adopted as binding; the adoption fixes the instrument of examination only, and the outcome of its application remains an independent decision.** **Central question (adopted):** *What constitutes classificatory consistency across the three perturbation families?* **Binding note (adopted):** consistency does not mean that the three families are identical in their internal structure, but that the differences between them are justified and do not lead to mixing classification levels. **Options examined (binding record):** **(a) Level consistency** — the three families operate according to the same methodological sequence (Conceptual Definition → Conceptual Scope → Element Selection → Representation); the criterion does not require identity of content, only consistency of processing levels — **not adopted alone**; **(b) Boundary consistency** — each family has a conceptual boundary distinguishable from the other two, without assuming physical independence or non-overlap of effects — **not adopted alone**; **(c) Classification consistency** — the classificatory categories in each family are organized at an appropriate conceptual level, without imposing a closed list or mandatory elements before the selection stage — **not adopted alone**; **(d) Combined consistency criterion** — adopt the three criteria together: level consistency (consistency of methodological construction levels), boundary consistency (clarity of conceptual boundaries between families), classification consistency (consistency of the way classificatory scopes are organized), with no requirement of identical internal structure and no assumption of physical independence between families — **adopted**. **Binding rationale (adopted):** each criterion addresses a different problem: level consistency prevents moving to element selection in one family before the same level is addressed in the other families; boundary consistency prevents mixing Kinematic, Dynamic, and Contact-related; classification consistency prevents imposing a classificatory structure or element list without justification. **Binding constraint (adopted):** the adoption of (d) does not mean the three families have already passed the review; it defines the instrument of examination only; the outcome of its application remains an independent decision; the review does not possess authority to reopen definitions or widen closed scopes automatically, in accordance with C.28. **Adopted decision (binding):** consistency criterion — **combined**: level + boundary + classification consistency; meaning of consistency — **justified differences**, not identical internal structure; scope of the adoption — **instrument of examination only**; outcome of application — **independent decision**; authority to reopen definitions — **not granted** (C.28); authority to widen closed scopes — **not granted** (C.28); physical independence of families — **not assumed**. **Status:** the combined consistency criterion is adopted as binding; the three families have not yet been examined against it; the outcome of the application remains an independent decision; next question — **do the three families pass the consistency criterion, and is the classificatory structure consistent enough to move to element selection?**

- **2026-11-30 (v91)** — C.29 **Stage 3 — `Stability margin`, consistency criterion for the joint classificatory review settled: option (d) — combined consistency criterion — adopted as binding; the adoption fixes the instrument of examination only, and the outcome of its application remains an independent decision.** **Central question (adopted):** *What constitutes classificatory consistency across the three perturbation families?* **Binding note (adopted):** consistency does not mean that the three families are identical in their internal structure, but that the differences between them are justified and do not lead to mixing classification levels. **Options examined (binding record):** **(a) Level consistency** — the three families operate according to the same methodological sequence (Conceptual Definition → Conceptual Scope → Element Selection → Representation); the criterion does not require identity of content, only consistency of processing levels — **not adopted alone**; **(b) Boundary consistency** — each family has a conceptual boundary distinguishable from the other two, without assuming physical independence or non-overlap of effects — **not adopted alone**; **(c) Classification consistency** — the classificatory categories in each family are organized at an appropriate conceptual level, without imposing a closed list or mandatory elements before the selection stage — **not adopted alone**; **(d) Combined consistency criterion** — adopt the three criteria together: level consistency (consistency of methodological construction levels), boundary consistency (clarity of conceptual boundaries between families), classification consistency (consistency of the way classificatory scopes are organized), with no requirement of identical internal structure and no assumption of physical independence between families — **adopted**. **Binding rationale (adopted):** each criterion addresses a different problem: level consistency prevents moving to element selection in one family before the same level is addressed in the other families; boundary consistency prevents mixing Kinematic, Dynamic, and Contact-related; classification consistency prevents imposing a classificatory structure or element list without justification. **Binding constraint (adopted):** the adoption of (d) does not mean the three families have already passed the review; it defines the instrument of examination only; the outcome of its application remains an independent decision; the review does not possess authority to reopen definitions or widen closed scopes automatically, in accordance with C.28. **Adopted decision (binding):** consistency criterion — **combined**: level + boundary + classification consistency; meaning of consistency — **justified differences**, not identical internal structure; scope of the adoption — **instrument of examination only**; outcome of application — **independent decision**; authority to reopen definitions — **not granted** (C.28); authority to widen closed scopes — **not granted** (C.28); physical independence of families — **not assumed**. **Status:** the combined consistency criterion is adopted as binding; the three families have not yet been examined against it; the outcome of the application remains an independent decision; next question — **do the three families pass the consistency criterion, and is the classificatory structure consistent enough to move to element selection?**

- **2026-11-30 (v90)** — C.28 **Stage 3 — `Stability margin`, next step settled: option (b) — opening a joint classificatory review of the three families — adopted, with a binding constraint that the review confers no authority to modify definitions or widen closed scopes automatically; any potential modification requires an independent, justified decision.** **Question (adopted):** what is the next step in `Stability margin`? The current state is distinguished: the **initial conceptual classification** of the three families is **complete**, but the level of **specific elements** is **not yet complete**. **Options examined (binding record):** **(a) Transition to Element Selection within Contact-related** — methodological problem: element selection would begin within one family before a decision is taken on whether the level of elements should be reviewed consistently across the three families — **not adopted**; **(b) Open a joint classificatory review of the three families** — examine consistency across the three classification levels, without reopening closed definitions: Kinematic — definition and conceptual scope closed, specific elements not settled here; Dynamic — definition and classificatory scope closed, specific elements still open; Contact-related — definition closed, classificatory scope open around contact-state change; aim: determine whether the current classificatory structure is consistent enough to move to element selection — **adopted**; **(c) Close the classificatory phase provisionally** — document the completion of the initial conceptual classification, recording that element selection, mathematical representation, and the mechanical model are deferred stages; does not mean all perturbation dimensions are complete — **not adopted at this stage**. **Binding rationale (adopted):** option (a) opens element selection within one family before verifying consistency across the three families, contrary to the logic of consistent construction adopted in C.23 and C.27; option (c) closes the classificatory phase before the level of elements is addressed — closing now would record a "completion" that is not consistent, since the three families are not in the same position regarding elements; option (b) is the only one that addresses this disparity without reopening what has been closed. **Binding constraint (adopted):** the review does not confer authority to modify definitions or widen closed scopes automatically; any potential modification requires an independent, justified decision. **Family status entering the review (binding):** Kinematic — definition **closed** (C.14–C.20), conceptual/classificatory scope **closed** (C.14–C.20), specific elements **not settled here**; Dynamic — definition **closed** (C.21–C.23), classificatory scope **closed** (C.23), specific elements **still open**; Contact-related — definition **closed** (C.24–C.26), classificatory scope **open around contact-state change** (C.27), specific elements **open**. **Adopted decision (binding):** next step — **joint classificatory review of the three families**; authority to modify closed definitions — **not granted**; authority to widen closed scopes — **not granted**; modification route — **independent, justified decision required**; aim of the review — **determine whether the structure is consistent enough to move to element selection**; element selection — **deferred pending the review outcome**; mechanical model / representation — **deferred**. **Status:** a joint classificatory review of the three families is opened; all previous decisions (C.14–C.27) remain binding; the review confers no authority to modify closed definitions or widen closed scopes; next question — **what is the consistency criterion by which the review judges whether the three families are consistent enough to move to element selection?**

- **2026-11-30 (v89)** — C.27 **Stage 3 — `Stability margin`, classificatory scope of `Contact-related perturbation` elements settled: option (c) — open classification around contact-state change — adopted, with a binding constraint that the openness lies at the level of elements and details, not in the conceptual definition closed in C.26.** **Central question (adopted):** *What is the appropriate classificatory scope of contact-state changes?* **Options examined (binding record):** **(a) State-transition-based classification** — organize the scope around changes in the contact state treated as transitions between states; axis of classification is the change in the state itself, without pre-determining possible states or transitions — **not adopted**; **(b) State-configuration-based classification** — organize the scope around the different configuration forms of the contact state, without requiring transition-based classification; focuses on the difference of states, not exclusively on transitional change — **not adopted**; **(c) Open classification around contact-state change** — open classificatory scope comprising two levels: contact-state categories (general conceptual categories of contact states) and contact-state changes (changes within or between these categories); categories and changes not specified in detail now, and the organization not assumed to exhaust in advance all possible forms — **adopted**. **Binding rationale (adopted):** option (c) preserves the distinction between three levels — Definition (closed in C.26), Classificatory scope (open at the level of categories), Element selection (deferred) — the same distinction adopted in C.23; options (a) and (b) close the axis of classification on "transition" or "configuration" respectively without justification, imposing a classificatory structure before the need is established. **Binding constraint (adopted):** the two levels — contact-state categories and contact-state changes — organize the scope; they do not represent a closed list or a set of mandatory elements; it is not assumed that this organization exhausts in advance all possible forms of contact-state change; the openness lies in elements and details, not in the conceptual definition closed in C.26. **Three-level distinction preserved (binding):** Definition — what makes a perturbation Contact-related? Change in the contact state itself — **closed** (C.26); Classificatory scope — what general categories can organize the forms of this change? — **open at the level of categories**; Element selection — what specific states and changes will be selected later? — **deferred**. **Decision boundaries (binding) — not determined now:** selection of specific contact states — **not made**; determination of transition types or directions — **not made**; assumption of a specific number of contact points or surfaces — **not made**; selection of specific geometric or mechanical elements — **not made**; addition of mathematical conditions or variables — **not made**; causal relation between the three families — **not assumed**; unilateral contact and geometric consistency (C.9, C.11) — **preserved**. **Adopted decision (binding):** classificatory scope of `Contact-related` — **open classification around contact-state change**; organization levels — **two**: contact-state categories, contact-state changes; elements within categories — **open and not inventoried**; list exhaustiveness — **not presumed**; element mandatory-ness — **not presumed**; variables and representation — **deferred**. **Methodological sequence preserved (binding):** *Conceptual Definition → Conceptual Scope → Element Selection → Representation.* **Status:** the classificatory scope of `Contact-related` elements is settled as open around contact-state change; the specific elements remain open; variable selection and mathematical formulation are not yet entered; an initial conceptual classification of the three families is complete — but this does not mean all perturbation dimensions are complete, nor that direct transition to implementation is valid; next question — **what is the next step in `Stability margin`**: proceed to element selection within Contact-related, or close the classificatory phase?

- **2026-11-30 (v88)** — C.26 **Stage 3 — `Stability margin`, sufficiency test of the conceptual boundary; conceptual definition of `Contact-related perturbation` closed: option (a) — sufficiency of contact-state change — adopted.** **Question (adopted):** *Is contact-state change, by itself, sufficient to define the conceptual boundary of Contact-related perturbation?* **Options examined (binding record):** **(a) Sufficiency of contact-state change** — retain change in contact state as the **complete defining boundary** of the family; contact conditions or mechanical interactions do not enter the definition merely because they affect contact; the subject of the perturbation must be the contact state itself — **adopted**; **(b) Contact-state change as the primary criterion, with an open boundary** — retain contact state as the primary criterion, leaving open the possibility of later inclusion of other aspects if shown necessary; does not widen the definition now, but does not treat its boundaries as complete — **not adopted**; **(c) Insufficiency of contact-state change** — treat contact-state change as insufficient on its own, and open the definition now to include contact conditions or mechanical interaction — **not adopted**. **Binding rationale (adopted):** C.25 chose contact state as the defining criterion, and no conceptual justification has yet appeared requiring its widening; introducing conditions and interactions now would return us to a broader scope before the need is established; this preserves the sequence of C.23 (Definition → Scope → Element Selection → Representation) and prevents mixing the definition with element selection. **What remains fixed in the test (binding):** selection of specific contact states — **not made**; determination of transition types between states — **not made**; selection of contact points or surfaces — **not made**; addition of variables or mathematical conditions — **not made**; causal relation between the three families — **not assumed**; unilateral contact and geometric consistency — **preserved**. **Effect of the decision (binding):** conceptual definition of `Contact-related perturbation` — **closed** (option a; C.25–C.26); families conceptually closed — **three**: Kinematic (C.14–C.20), Dynamic (C.21–C.23), Contact-related (C.24–C.26); next step — **classificatory scope** of `Contact-related`, separate from the definition; variables, representation, mechanical model — **deferred**. **Status:** the conceptual definition of `Contact-related perturbation` is closed; the classificatory scope of the family remains open, not yet determined; next question — **what is the classificatory scope of `Contact-related` elements?**

- **2026-11-30 (v87)** — C.25 **Stage 3 — `Stability margin`, conceptual definition of `Contact-related perturbation` settled at its starting point: option (a) — Contact-state change — adopted.** **Central question (adopted):** *What is meant conceptually by Contact-related perturbation?* **Binding distinction (adopted):** before selecting a definition, one conceptual distinction is settled: is what is meant the **change in the contact state itself**, or **every geometric or mechanical change that could affect contact**? Option (a) preserves the boundary fixed in **C.24**. **Options examined (binding record):** **(a) Contact-state change** — perturbation related to a change in the contact state itself, without assuming the nature or mechanism of that change; the contact state is the defining criterion — **adopted as starting point**; **(b) Contact-condition change** — change in the conditions governing contact, whether or not leading to a change in contact state — **not adopted at this stage**; **(c) Contact-interaction change** — change in the mechanical interaction associated with contact, not necessarily in the contact state itself — **not adopted at this stage**; **(d) Combined conceptual scope** — umbrella covering three distinguishable aspects (contact-state, contact-condition, contact-interaction changes) without assuming physical independence, mutual exclusivity, or conjunction in every case — **not adopted at this stage**. **Binding rationale (adopted):** option (a) preserves the boundary fixed in C.24; options (b), (c), (d) widen the scope before the minimum boundary is settled, contrary to the sequence adopted in C.23 (Definition → Scope → Element Selection → Representation); it remains possible, after the definition is closed, to examine whether contact conditions and mechanical interaction fall within the classificatory scope. **Distinction from the two preceding families (binding, starting point only):** Kinematic — change in the kinematic state or in spatial geometric relations; Dynamic — change in the dynamic state of motion or in external mechanical influences; Contact-related — change related to the contact state itself, according to the boundaries this decision settles; the `Contact-related` row remains open; the table is a starting point, not a final definition. **Continuing methodological constraint (binding) — not determined now:** possible contact states or transition types — **not determined**; contact points, surfaces, or their structure — **not determined**; mathematical conditions or quantitative variables — **not determined**; mechanical model or causal relations — **not determined**; mandatory relation between Contact-related and Kinematic or Dynamic — **not assumed**; unilateral contact and geometric consistency (C.9, C.11) — **preserved**. **Status:** the conceptual definition of `Contact-related perturbation` is settled at its starting point (option a); the scope of contact conditions and mechanical interaction is deferred until after the definition is closed; next question — **does the definition remain restricted to contact-state change, or does it require widening after the definition is closed?**

- **2026-11-30 (v86)** — C.24 **Stage 3 — `Stability margin`, `Contact-related` family opened: option (a) adopted, with a binding conceptual constraint fixed before the first question.** **Binding rationale (adopted):** the initial classification (C.11) consists of three families; the first two are conceptually closed (Kinematic: C.14–C.20; Dynamic: C.21–C.23); the third remains open; moving to the mechanical model before completing the third family would let the model implicitly participate in defining the classificatory vocabulary. **Family status (binding):** Kinematic — **conceptually closed** (C.14–C.20); Dynamic — **conceptually closed** (C.21–C.23); Contact-related — **open; not yet detailed**. **Binding conceptual constraint (adopted):** a distinction is preserved between **Relative geometric configuration** — change in relative geometric relations within the existing support configuration (C.20) — and **Contact-related perturbation** — change related to the **contact state itself**; it is **not** assumed that a change in geometric relations necessarily implies a change in contact state, nor the reverse. **Inherited constraints (binding):** unilateral contact and geometric consistency (C.9, C.11) are preserved. **First question (adopted):** *What is meant conceptually by Contact-related perturbation?* — i.e. what makes a perturbation Contact-related, and what conceptual boundaries separate it from Kinematic and Dynamic perturbations; this question selects **no** specific contact cases, contact points, surfaces, or support structure. **Inherited constraints on the question (binding):** assumption of a specific rover structure — **not made**; selection of specific contact elements — **not made**; mathematical representation / mechanical model — **not made**; quantitative measure — **not made**; causal relation between the three families — **not assumed**; unilateral contact and geometric consistency — **preserved**; classificatory independence — **conceptual, not physical**. **Adopted decision (binding):** previous step (Dynamic) — **closed**; third family (Contact-related) — **opened**; first question — **conceptual definition of Contact-related perturbation**; contact cases and elements — **deferred until conceptual scope is settled**; mechanical model — **deferred**. **Methodological note (binding):** after the three families are closed, an **initial conceptual classification** will be complete — but this will **not** automatically mean that all perturbation dimensions are complete, nor that direct transition to implementation is valid. **Status:** the `Contact-related` family is **open**; the first question — **conceptual definition of Contact-related perturbation** — is **posed, not yet answered**.

- **2026-11-30 (v85)** — C.23 **Stage 3 — `Stability margin`, classificatory scope of `Dynamic perturbation` elements settled: option (d) adopted with a binding constraint preserving direct linkage to C.22.** **Binding rationale (adopted):** a distinction is preserved between **closing the conceptual scope** and **closing the list of elements**. **Adopted structure (binding):** **Level 1 — conceptual categories** tied to the two forms adopted in **C.22** — **closed**; **Level 2 — specific elements within each category** — **open**, without inventory or selection. **Adopted scope (binding):** **dynamic-state-related elements** — elements related to the **dynamic state of motion** of the system — **included, not inventoried**; **external-mechanical-influence-related elements** — elements related to **external mechanical influences** — **included, not inventoried**. **Binding constraint (adopted):** the two categories **organize the conceptual scope**; they do **not** represent a **closed list** or a **set of mandatory elements**; it is **not** assumed that every possible element must be represented, nor that the two categories **exhaust in advance** all possible forms of dynamic perturbation. **Binding qualification (adopted):** the separation between the two categories does **not** imply their **physical independence** or their **non-overlap**. **Adopted formulation (binding):** *"The conceptual scope of Dynamic perturbation is organized around two open, conceptually distinguishable categories: (1) dynamic-state-related elements — elements related to the system's dynamic state of motion; (2) external-mechanical-influence-related elements — elements related to external mechanical influences. These categories establish an open conceptual scope rather than a closed or exhaustive inventory of elements. No specific variables, physical quantities, or mathematical representations are selected at this stage. The categories do not impose mandatory elements for every case, nor do they imply physical independence, mutual exclusivity, or a predetermined causal relationship."* **Adopted decision (binding):** **general categories** — **two**; **elements within categories** — **open and not inventoried**; **list exhaustiveness** — **not presumed**; **element mandatory-ness** — **not presumed**; **physical relation between categories** — **not settled**; **variables and representation** — **deferred**. **What is closed and what remains open (binding):** **classificatory scope** of `Dynamic perturbation` elements — **closed**; **specific elements** within each category — **open**; **variable selection / mathematical formulation** — **not yet entered**. **Methodological sequence preserved (binding):** *Conceptual Definition → Conceptual Scope → Element Selection → Representation.* **Status:** the **classificatory scope** of `Dynamic perturbation` elements is **closed**; the **specific elements** remain **open**; next question — **what is the next step in `Stability margin`**: proceed within Dynamic, or move to the **Contact-related** family?

- **2026-11-30 (v84)** — C.22 **Stage 3 — `Stability margin`, conceptual definition of `Dynamic perturbation` settled: option (c) adopted with a binding conceptual constraint and a binding terminological refinement.** **Binding scope adopted:** **dynamic-state perturbation** — a change in the **dynamic state of motion** of the system — **included**; **external mechanical influence** — a change or perturbation in the **external mechanical influences** applied to the system — **included**. These are **two conceptually distinguishable forms included in the classification**; they are **not necessarily physically independent or mutually exclusive**. **Binding conceptual constraint (adopted):** adopting the two forms does **not** mean (1) every external influence **necessarily** produces a change in the dynamic state; (2) every change in the dynamic state **necessarily** results from an external influence; (3) the **presence of both forms together** is a **condition** for defining a dynamic perturbation; (4) the **causal relationship** between them has been **settled**. The classification identifies **two possible sources of perturbation at the conceptual level**; it does **not** build a **causal model** between them. **Binding terminological refinement (adopted):** the English formulation uses **`conceptually distinguishable forms`** rather than **`independent forms`**; the word *independent* may suggest a **physical independence** that is **not** being assumed. **Adopted formulation (binding):** *"Dynamic perturbation encompasses two conceptually distinguishable forms: (1) a dynamic-state perturbation — a change in the system's dynamic state of motion; (2) an external mechanical influence — a change or perturbation in the external mechanical influences applied to the system. These forms are included as conceptually distinguishable categories. They are neither assumed to be physically independent nor mutually exclusive. No causal relationship between them is presumed at this stage. Neither category requires the presence of the other. Their inclusion does not establish a mechanical model, specify dynamic variables, or determine how either form affects the system's stability."* **Adopted decision (binding):** **dynamic-state perturbation** — **included**; **external mechanical influence** — **included**; **causal relationship** — **not settled**; **physical independence** — **not presumed**; **mutual exclusivity** — **not presumed**; **model and variables** — **deferred**. **Status:** the **conceptual definition** of `Dynamic perturbation` is **closed**; its **scope of elements** and **representation** remain **open**; next question — **what falls within the scope of the elements of `Dynamic perturbation`**, before selecting any dynamic variable or representation.

- **2026-11-30 (v83)** — C.21 **Stage 3 — `Stability margin`, transition to the Dynamic family: option (a) adopted with a binding conceptual constraint.** **Binding rationale (adopted):** the work at this stage is on **building a classificatory vocabulary** of perturbations that may affect `Stability margin` — **not** on building the model that will compute their effect. **Current state of the classification:** **Kinematic** — **conceptually closed** (C.14–C.20); **Dynamic** — **open**, this stage; **Contact-related** — **deferred**. **Binding conceptual constraint (adopted):** it is **not** to be assumed in advance that velocity change, acceleration change, external force, and external moment are all at the **same conceptual level**; there is a **possible distinction** between a **change in the dynamic state of motion** and the **external mechanical influences** that may cause that change — this distinction is **not** to be settled now, it is to be **part of the definitional question itself**. **Adopted first question (binding):** **what is meant conceptually by `Dynamic perturbation`?** i.e., **what makes a perturbation Dynamic**, and **what are the limits of this concept compared to Kinematic perturbation**? This question **must be settled before** selecting the variables or influences that will enter the representation. **Governing constraints (inherited, binding):** (1) **no mechanical model chosen**; (2) **no variables or equations specified**; (3) **no causal relation between perturbations presumed in advance**; (4) **no quantitative measure**; (5) **no assumed rover structure**; (6) **classification independence is conceptual, not a presumption of physical independence**. **Adopted decision (binding):** previous step closed — **Kinematic**; next family opened — **Dynamic**; first question — **conceptual definition of `Dynamic perturbation`**; selection of dynamic elements — **deferred** until the conceptual scope is settled; **Contact-related** — **kept deferred**. **Status:** the **transition** is **closed** (to Dynamic); the **conceptual scope** is **open**; next question — **the conceptual definition of `Dynamic perturbation`** and its limits vis-à-vis Kinematic perturbation.

- **2026-11-30 (v82)** — C.20 **Stage 3 — `Stability margin`, conceptual scope of Relative geometric configuration settled: option (d) adopted with a binding conceptual constraint.** **Binding conceptual constraint (adopted):** *"all of the above"* does **not** mean combining three kinds of relations into **one assumed structure**; the accurate formulation is an **open scope** including **three possible levels** — (1) **relations among body components** (internal geometric relations, **without** assuming number or nature); (2) **relations among support locations** (**within the existing configuration**); (3) **relations between body components and support locations** (geometric relation between body configuration and its support locations). These are **included levels** within the concept; **not mandatory elements** that must all be present in every case. **Binding distinction (adopted):** **Rover-body pose** — the **spatial position and orientation of the body as a whole**; **Relative geometric configuration** — the **relative geometric relations within the configuration**, among its components, and between them and support locations. **Consequence (binding):** **whole-body motion without a change in relative relations** is **not** automatically a perturbation of the second kind; this preserves the **independence of the two representations** (C.13) **without** presuming mechanical coupling or mutual entailment. **Adopted formulation (binding):** *"Relative geometric configuration refers conceptually to the geometric relationships within the rover's configuration, including relationships among body components, among support locations, and between body components and support locations. These categories define an open conceptual scope; they do not require all such relationships to be present or represented in every rover configuration. No specific rover structure, component arrangement, support-point topology, reference frame, or mathematical representation is adopted at this stage. The examination concerns changes in geometric relationships within an existing support configuration and does not include changes to the support configuration itself."* **Status:** the **conceptual scope** of Relative geometric configuration is **closed**; the **geometric elements** to be represented remain **open**; both independent representations of kinematic perturbations are now **conceptually closed**; next question — **what is the next step in `Stability margin`?**

- **2026-11-30 (v81)** — C.19 **Stage 3 — `Stability margin`, Relative geometric configuration selected as the next step: option (a) adopted.** **Binding rationale (adopted):** the reason is **not** merely to complete the ordering of C.13, but to **preserve the separation** between the **definition of the kinematic perturbation** and the **model** that will compute its mechanical effect. **Binding limit adopted:** the specification of this representation **shall not** turn into an **assumption that the rover consists of wheels, legs, or support points in a specific arrangement**. **Adopted first question (binding):** the first question in this stage is — **what is meant conceptually by `Relative geometric configuration`?** i.e., do we mean the **geometric relations between parts of the rover body and the locations of support points**, or is the **scope of the concept wider than that**? This question **must be settled before** selecting the geometric elements that will enter the representation, **with the constraints of C.9 and C.11 remaining in force**. **Status:** the **next step** is **closed** (relative geometric configuration); the **conceptual scope** is **open**; next question — **the conceptual scope of `Relative geometric configuration`**.

- **2026-11-30 (v80)** — C.18 **Stage 3 — `Stability margin`, conceptual meaning of Orientation settled; representational choice deferred: option (a) adopted with a binding linguistic and conceptual refinement.** **Binding refinement (adopted):** Orientation is **not** to be defined as *"orientation with respect to a reference"* at this stage; that would **insert the reference frame into the definition before it is adopted**. The accurate separation is — **conceptual meaning** (the **manner in which** the rover body is **oriented in space**; **settled**) vs **representational meaning** (how this orientation is described or measured — reference frame, axes, angles, etc.; **deferred**). **Six binding limits adopted:** (1) **Orientation means the spatial orientation of the rover body** — conceptual meaning, settled; (2) **not reduced in advance to Roll/Pitch/Yaw**; (3) **no body axes or reference axes adopted**; (4) **no reference orientation from which rotational displacement is measured is assumed**; (5) **no mathematical representation or measure of change is settled** — deferred; (6) **Orientation is NOT assumed mechanically independent of Position**. **Adopted formulation (binding):** *"Orientation refers conceptually to the spatial orientation of the rover body. Its meaning is distinguished from its mathematical representation: no reference frame, body axes, reference orientation, angular parameterization, or quantitative measure of change is adopted at this stage. Orientation remains conceptually distinct from position without presuming their mechanical independence."* **Status:** the **conceptual meaning** of Orientation is **closed**; the **representational means** is **open**; next question — the **two dimensions are conceptually closed**; what is the next step in `Stability margin`?

- **2026-11-30 (v79)** — C.17 **Stage 3 — `Stability margin`, conceptual meaning of Position settled; representational choice deferred: option (d) adopted in a constrained form.** **Binding distinction (adopted):** a difference is made between two questions — the **conceptual question** (what do we mean by the position of the rover body? — **settled**: the body's **spatial location**, as a dimension of its overall pose) and the **representational question** (is this location represented by a reference point, a set of points, or the body's spatial extent? — **deferred**). **Binding rationale:** this leaves Position **not without content**, and **not** committed to a representation that might impose a structure not yet adopted. **Five binding limits adopted:** (1) **Position means the spatial location of the rover body** — conceptual meaning, settled; (2) **it is NOT reduced to the location of a single reference point**; (3) **no set of points or geometric extent adopted as the final representation** — deferred; (4) **no reference point or coordinate frame specified** — deferred; (5) **representation choice remains tied to what the mechanical formulation will require later**. **Adopted formulation (binding):** *"Position refers conceptually to the spatial location of the rover body as a dimension of its overall pose. It is not restricted to the location of a single reference point. Whether this spatial location is represented through a reference point, a set of points, or the body's spatial extent remains open pending mechanical formulation. No reference point, coordinate frame, or mathematical representation is adopted at this stage."* **Status:** the **conceptual meaning** of Position is **closed**; the **representational means** is **open**; next question — **the conceptual meaning of Orientation**, or another ordering the examination requires?

- **2026-11-30 (v78)** — C.16 **Stage 3 — `Stability margin`, Position specified first within Rover-body pose: option (a) adopted with a binding correction.** **Binding correction (adopted):** the statement *"orientation depends on position"* is **not mechanically accurate** — the orientation of the rover body **can** be described **without** knowing its position; both are **independent dimensions in description**, even though they are **related when the overall pose is represented**. **Binding rationale (adopted, corrected):** the strongest reason for starting with **position** is that its **conceptual limits are directly tied to geometric consistency and support-point locations**, two constraints **already settled in C.9 and C.11**. **Six binding limits adopted:** (1) **Position specified first**; (2) **Orientation kept open for the moment**; (3) **specifying position does NOT settle the reference frame**; (4) **no specific reference point for the rover body chosen**; (5) **Position is NOT assumed to mean the position of a single point only**; (6) **this ordering does NOT convert into a mechanical dependency between the two dimensions**. **Adopted formulation (binding):** *"Position shall be specified first within the conceptual examination of Rover-body pose. This ordering allows its geometric limits to be examined against the established support-consistency constraints before proceeding to orientation. It does not imply that orientation depends on position, nor does it establish a mechanical dependency between the two dimensions. The conceptual limits of orientation remain open."* **Status:** the **ordering** is **closed**; the **content of Position** remains **open**; next question (inside Position) — **what falls conceptually within the position of the rover body**, before any reference frame, reference point, or measure of change is chosen?

- **2026-11-30 (v77)** — C.15 **Stage 3 — `Stability margin`, conceptual decomposition of Rover-body pose into position and orientation: option (a) adopted.** **Binding rationale:** this is the most appropriate separation at this stage; it identifies the **two components of the pose description** **without** automatically converting them into **two separate test perturbations**. **Adopted dimensions (binding):** **position** — the position of the rover body; **orientation** — the orientation of the rover body. **Five binding constraints adopted:** (1) **each dimension examined conceptually on its own**; (2) **not yet adopted as an independent test perturbation** — deferred; (3) **mechanical independence is NOT presumed** — conceptual independence in description and examination is **not** physical independence; (4) **reference frame / mathematical representation not settled** — deferred; (5) **no quantitative measure of change adopted** — deferred. **Binding clarification (adopted):** no assumption is made that a change in **position** does **not** mechanically affect **orientation**, or vice versa; the independence here is **conceptual in description and examination**, **not** **physical independence**. **Adopted formulation (binding):** *"Rover-body pose shall be conceptually decomposed into two distinct dimensions: position and orientation. Each dimension shall be examined separately at the conceptual level, without presuming mechanical independence or requiring separate perturbation tests. Their combined representation and test implementation remain open."* **Status:** the **conceptual decomposition** is **closed**; the **limits of each dimension** remain **open**; next question — specify **the conceptual limits of `position` first**, keeping **`orientation` open** for the moment; or specify **the limits of both dimensions together** before detailing either?

- **2026-11-30 (v76)** — C.14 **Stage 3 — `Stability margin`, ordering: Rover-body pose specified first: option (a) adopted.** **Binding rationale (adopted):** the strongest reason is **not** merely that this representation is more abstract, but that it allows the **reference description of the body's state** to be established **before** moving to relative geometric relations; this reduces the risk of introducing **assumptions about the rover's structure** into the definition of the kinematic perturbation. **Five binding limits adopted:** (1) **Rover-body pose specified first**; (2) **Relative geometric configuration remains open** — not settled implicitly; (3) **no assumed rover structure** — no specific number of wheels/legs, no specific architecture; (4) **no decision yet** on reference frame, mathematical representation, or measure of change; (5) **independence in examination does not negate possible mechanical coupling** — preserved as open. **Adopted formulation (binding):** *"Rover-body pose perturbations shall be specified first, before relative geometric configuration perturbations. This ordering establishes the reference description of the rover body's overall state without presupposing a particular rover configuration or mechanical model. Relative geometric configuration perturbations remain independently open for subsequent specification."* **Status:** the **ordering** is **closed**; the **content of Rover-body pose** remains **open**; next question (inside Rover-body pose) — **the conceptual decomposition into independent dimensions** (position and orientation), examined dimension by dimension **without** necessarily adopting them as separate test perturbations; or **pose as one undivided concept** at this stage?

- **2026-11-30 (v75)** — C.13 **Stage 3 — `Stability margin`, two independent representations of kinematic perturbations adopted: option (c) adopted.** **Binding rationale:** this preserves an important **mechanical distinction** without imposing a **mathematical or causal relation** between the two representations **before** the model is specified. **Adopted representations (binding):** (1) **Rover-body pose perturbation** — the **overall pose** of the rover body; examined effect: a change in the body's **position** or **orientation** on stability; (2) **Relative geometric configuration perturbation** — the **relative geometric relations** between rover components and support points; examined effect: a change in the **internal configuration** on stability. **Four binding constraints adopted:** (1) **independent examination** — each representation is examined independently, neither presumed to entail the other; (2) **no premature coupling** — representation as a **unified state** is **not** imposed now; (3) **fixed support topology** — the second representation **does not permit** adding, removing, or substituting support points; it examines **geometric change within the permitted configuration**; (4) **no metric commitment** — no **measure of distance** between states and no **quantitative measure** of change is adopted yet. **Binding refinement (adopted):** the **independence of the two representations in the examination** does **not** mean their **mechanical independence in reality**; a change in the body pose **may** be linked to a change in the relative configuration; this relation **remains open** for the later model. **Adopted formulation (binding):** *"Kinematic perturbations shall be examined through two independent representations: (1) rover-body pose perturbations, and (2) relative geometric configuration perturbations. Each representation shall be examined independently, without presuming mechanical independence or imposing a unified state representation at this stage. Changes to the support configuration remain excluded from this examination."* **Status:** the two **representations** are **closed**; their **internal content** remains **open**; next question — **what falls specifically within `Rover-body pose`**, or first examine the **limits of `Relative geometric configuration`**?

- **2026-11-30 (v74)** — C.12 **Stage 3 — `Stability margin`, Kinematic perturbations selected for first specification: option (a) adopted.** **Binding rationale:** the **geometric change** in state can be defined **without** prior commitment to a force model or a friction model, preserving the **independence of the definition of the perturbation** from the **computational model** to be used later. **Binding safeguard (adopted):** Kinematic perturbation is **not** equated with an **imposed displacement at a specific point**; doing so would **fix in advance** the application location and the mode of imposition. **Adopted decision (binding):** (1) begin with the **Kinematic** family — **adopted**; (2) keep **Dynamic** and **Contact-related** families open — **adopted**; (3) **no** specific application point adopted — **adopted**; (4) **no** assumption that the perturbation is restricted to the center of mass or to a contact point — **adopted**; (5) **no** decision yet on whether the change concerns **orientation only**, **position only**, or **both** — **adopted**. **Adopted formulation (binding):** *"Kinematic perturbations shall be examined first as geometric or positional changes relative to an existing equilibrium state. Their specific representation, application location, and affected state variables remain open for independent examination. No particular perturbation mechanism or mechanical model is adopted at this stage."* **Status:** the **first-specification family** is **closed** (Kinematic); its **content** remains **open**; next question (inside Kinematic) — **the nature of the change itself**: the **overall rover-body pose**, the **relative geometric configuration** of rover components and support points, or **both as independent images**?

- **2026-11-30 (v73)** — C.11 **Stage 3 — `Stability margin`, ordering of the physical-nature examination settled; preliminary open classification adopted: option (a) adopted.** The **physical nature** of admissible perturbations is examined **first**; the physical nature is **not** restricted in advance to displacement/velocity/force/moment as **mutually exclusive** options — a perturbation may be an **imposed displacement**, a **change in the state of motion**, or an **external influence**, and some forms may be **mechanically interrelated**. **Adopted decision (binding):** ordering (a) adopted, with the list treated as a **preliminary, open, non-exhaustive** classification — **not** a final list. **Adopted preliminary classification (binding, open):** **kinematic perturbations** (displacement, small positional change — change in the geometric/kinematic state); **dynamic perturbations** (velocity change, external force or moment — change in the state of motion or applied influences); **contact-related perturbations** (change in contact state **within the existing configuration** — change in the interaction state at support points). **Binding qualifications:** (1) **no mechanical model is presupposed** — the classification does not adopt any specific mechanical model; (2) **non-exhaustive** — it does not mean every family will be used in the test; (3) **no family is adopted for testing at this stage** — the classification is a **vocabulary**, not a test plan. **Governing constraints (inherited from C.9/C.10, binding):** (1) **admissible perturbations only**; (2) **no violation of unilateral contact** — no perturbation may assume a tensile force across a contact point; (3) **no violation of geometric consistency** — no virtual contact points or change in support configuration; (4) **no pre-set numerical magnitude**; (5) **no premature mathematical commitment** — the nature of the perturbation (bounded, infinitesimal, random, …) is **not** adopted now. **Three qualifications adopted (binding):** (1) **no change to the support configuration** — the perturbation does **not permit** adding or removing support points **during** this examination; (2) **not every dynamic perturbation requires a change in contact force** — it may be a perturbation **in the state itself**; (3) **magnitude, duration, and application conditions** — remain **deferred**. **Adopted formulation (binding):** *"The physical nature of admissible perturbations shall be examined first. Candidate perturbations may include kinematic, dynamic, and contact-related disturbances. This classification is preliminary and non-exhaustive; no perturbation family is adopted for testing at this stage."* **Status:** the **ordering** of the examination is **closed**; the **final list of perturbations** is **not**; next step — selecting which family (or families) to specify first for test-condition definition, still **without** selecting a stability theory.

- **2026-11-30 (v72)** — C.10 **Stage 3 — `Stability margin`, definition of stability under small perturbations settled (conceptual level): option (a) adopted.** English formulation and the three binding constraints adopted **as-is**; no substantive amendment required. **Candidate separation (binding):** **Candidate A — equilibrium existence** (does a physically possible equilibrium state exist? — closed in C.8/C.9) vs **Candidate B — equilibrium stability** (does an existing equilibrium state retain its stability properties under small admissible perturbations? — this examination). **Two refinements adopted (binding):** (1) **return to the original state is NOT part of the general definition** — return is a **stronger** condition (closer to Lyapunov); inserting it now would **narrow** the definition **before** the mathematical framework is chosen; (2) **no pre-set numerical perturbation size** — `sufficiently small admissible perturbations` does **NOT** fix a numerical magnitude in advance; the magnitude is settled when the model and test conditions are specified. **Adopted formulation (binding, unchanged):** *"Equilibrium stability under small perturbations concerns whether a mechanically existing equilibrium state retains its stability properties when subjected to sufficiently small admissible perturbations, under the declared mechanical model and its applicable constraints."* **Three binding constraints (unchanged):** (1) **existing equilibrium** — equilibrium existence is **not** re-examined here, settled as independent Candidate A; (2) **admissible perturbations** — perturbations violating adopted physical constraints (unilateral contact, geometric consistency) are **not** tested; (3) **no premature mathematical commitment** — linear, Lyapunov, and practical stability are **not adopted now**, and their equivalence is **not assumed**. **Adopted decision (binding):** option (a) — **adopted**; English formulation — **adopted as-is**; three constraints — **adopted**; return to the original state — **not imposed**; numerical perturbation magnitude — **deferred**; choice among linear/Lyapunov/practical stability — **deferred**; equating instability with actual tipping — **rejected**. **Methodological reservation (binding):** instability of equilibrium under a small perturbation **does not equal** actual tipping, and does **not** by itself prove the rover exceeded the tipping threshold under all possible models. **Status of Candidate B:** general definition **closed at the conceptual level**; mathematical specification and test criteria **remain open**; next step — **what counts as an admissible mechanical perturbation in this test**, without yet selecting a stability theory.

- **2026-11-30 (v71)** — C.9 **Stage 3 — `Stability margin`, physically admissible constraints on contact forces settled: option (b) adopted with terminological unification.** Constraints (a) and (g) are **not independent** — non-negativity of the normal force is the **mathematical expression** of the physical condition that a contact surface cannot exert a tensile force; adopted as **one rule with two levels** (physical principle + mathematical formulation). **Rule 1 — Unilateral contact (binding):** a contact surface can **push** but **cannot pull** the rover toward it; at each contact point $i$, $f_{n,i} \geq 0$. **Rule 2 — Geometric admissibility (binding):** (1) contact forces applied **only** at actual support points of the **current** configuration; (2) **no** addition of hypothetical contact points; (3) **no** change to the support configuration **during** the equilibrium-existence test (consistent with C.8); (4) contact-point positions **tied** to rover geometry and terrain surface. **Deferred (binding):** friction and its limits — **deferred** to contact-model selection; compression/material deformation limits — **deferred** to model specification; friction coefficients — **not adopted**; Coulomb model — **not adopted**. **Adopted formulation (binding):** *"Physical admissibility of contact forces requires unilateral contact (non-negative normal force, with no tensile contact force) and geometric consistency with the existing support configuration. Tangential friction constraints and material/contact deformation limits remain open until the contact model is specified."* **Methodological reservation (binding):** $f_{n,i} = 0$ at a contact point means **loss of normal force at that point**; it does **not** by itself mean the rover has tipped over or that the support configuration has actually changed — those cases require **independent examination** under **Candidate 2**. **Status:** basic constraints on contact forces **closed** without adopting any friction model; next step — definition of stability under small perturbations.

- **2026-11-30 (v70)** — C.8 **Stage 3 — `Stability margin`, scope of `Equilibrium existence` settled: equilibrium existence assessed over physically admissible contact-force distributions within the current support configuration; at least one admissible distribution satisfying force/moment equilibrium suffices; changes to support configuration excluded.** Option (b) adopted. The scope separates three things: (i) whether equilibrium **can be achieved in the current support configuration**; (ii) **redistribution of contact forces within that configuration**; (iii) **changing the support configuration itself** — which is the subject of **Candidate 2**, **not** this examination. **Why (b) (binding):** the existence of a **single** contact-force distribution that fails to achieve equilibrium **does not prove** that equilibrium is impossible; what is required is to examine whether **at least one physically admissible distribution** satisfies the equilibrium conditions **within the current support configuration**; allowing the support points to change would **alter the mechanical problem** being examined. **Adopted formulation (binding):** *"Equilibrium existence is assessed over the set of physically admissible contact-force distributions within the current support configuration. Equilibrium exists if at least one admissible distribution satisfies the required force and moment equilibrium conditions. Changes to the support configuration are excluded from this assessment."* **Three binding constraints:** (1) **existence, not uniqueness** — **uniqueness** of the contact-force distribution is **not required**, **one** admissible distribution is **sufficient**; (2) **physical admissibility** — a **mathematical** solution is **not accepted** if it requires **physically impossible** contact forces; (3) **fixed support configuration** — this examination **does not permit** gaining a new support point or losing an existing one. **Adopted decision (binding):** scope of equilibrium — **current support configuration**; redistribution of contact forces — **permitted**; multiple solutions — **permitted**, uniqueness **not required**; detailed physical constraints — **deferred** to the next step; changing support configuration — **excluded** from this examination. **Methodological reservation (binding):** the **existence** of a possible equilibrium solution **does not prove** that the state is **stable under perturbation** — that is **Candidate B**, examined **independently**. **Status:** scope of `Equilibrium existence` **closed**; next question — **the physically admissible constraints on contact forces** — what constraints must a contact-force distribution satisfy to count as physically admissible?

- **2026-11-30 (v69)** — C.8 **Stage 3 — `Stability margin`, candidate 1 (loss of equilibrium) split into two independent candidates; option (d) adopted.** **Equilibrium existence** and **equilibrium stability** are examined as **two independent candidates**, **not merged** — merging them now would turn a **genuine mechanical difference** into a composite condition **before the need is established**. **Two independent candidates (binding):** (A) **equilibrium existence** — does a possible mechanical equilibrium state about the axis **exist**? (possibility of achieving equilibrium); (B) **equilibrium stability** — is the existing equilibrium state **stable under small perturbation**? (capacity to resist perturbation). **Two binding qualifications:** (1) **absence of an equilibrium solution is not necessarily equivalent to the tipping boundary** — it may result from **model assumptions or contact constraints**; the **validity and scope of the model must be examined before** interpreting the absence of a solution as exceeding the stability boundary; (2) **loss of stability under small perturbation does not necessarily mean the rover has actually begun to tip** — it is a **stability judgment under the adopted model**. **Adopted decision (binding):** option (d) — **adopted**; equilibrium existence — **independent candidate**; equilibrium stability — **independent candidate**; merging the two — **not at this stage**; which is a standalone condition / composite component / insufficient — **not yet settled**. **Status:** candidate 1 split into two independent candidates; examination proceeds with **Candidate A (equilibrium existence)** first. Next question: **what is the scope of equilibrium under examination** — equilibrium of forces/moments **in the current contact configuration only**, or also allowing **redistribution of contact forces within the physical constraints of the same contact configuration**?

- **2026-11-30 (v68)** — C.8 **Stage 3 — `Stability margin`, order of candidate-condition examination settled: candidate conditions are examined independently, one at a time, without pre-selection.** Examination is **not** choosing the first candidate; it is assessing whether a candidate is **valid as a standalone boundary condition**, **valid as a possible component in a composite condition**, or **insufficient**. **Adopted examination order (binding):** (1) **loss of equilibrium about the tipping axis** — first; (2) **change in support/contact state** — second; (3) **slip** — third, under the adopted separation constraint. **Methodological clarification (binding):** the three candidates are **not** examined together, to avoid **false coherence** between distinct phenomena and to preserve **one question at a time**. **Conceptual clarification (binding) — not all "loss of equilibrium" is the same:** the following must be **distinguished**, and **not merged** before deciding whether **both** are needed to define the tipping boundary: (1) **existence of a mechanical equilibrium** — whether an equilibrium state about the tipping axis is **possible** in the first place; (2) **stability of that equilibrium under small perturbation** — whether an existing equilibrium state **survives a small perturbation**; (3) **capacity to maintain posture without incipient tipping motion about the axis** — whether the rover can hold its configuration **without initiating tipping motion** about the axis. **Binding consequence:** an **instantaneous equilibrium may exist while being unstable**; **proving force/moment balance alone is not sufficient to judge stability**. **Status:** examination order fixed; candidate 1 (loss of equilibrium) is the first subject of examination. Next: **what exactly is meant by "loss of equilibrium"** — is it loss of the **existence of a possible equilibrium** about the tipping axis, or loss of **stability of an existing equilibrium state under perturbation**? These are **not** to be conflated before deciding whether both are needed to define the tipping boundary.

- **2026-11-30 (v67)** — C.8 **Stage 3 — `Stability margin`, structure of the tipping-boundary condition settled: composite boundary permitted, not presumed.** Option (c) adopted with a **controlling qualification**: the tipping boundary is **not** adopted as **necessarily** consisting of several conditions; what is adopted is that its definition **permits a composite conditional structure if mechanical analysis proves it necessary** — preserving openness **without** turning "composite condition" into an **a priori mechanical assumption**. **Evaluation of options (binding):** (a) loss of stable equilibrium — **too narrow** at this stage, may not capture stability limits tied to a change in support or contact state; (b) broader mechanical condition — acceptable in direction, but "any unsafe state" is **not an operational definition** before its conditions are specified; (c) declared composite condition — **best**, if formulated as a **permitted structure**, **not** a **pre-assumed set of conditions**. **Adopted formulation (binding):** *"The mechanical tipping boundary is defined through an **explicitly specified mechanical boundary condition** for each actual tipping axis. This condition **may be represented by a single mechanical criterion or by a composite set of mechanically justified conditions**. **No specific constituent condition is adopted at this stage.**"* **Four constraints (binding):** (1) **each actual tipping axis has a specified boundary condition**; (2) the condition **may be single or composite**; (3) **no condition is included** without a **clear mechanical justification** and a **declared relation to reaching the stability boundary** about the axis; (4) it is **not assumed** that **every** change in support or contact means the tipping boundary has been reached. **Separation constraint (binding):** the tipping boundary must be kept **separate from other hazards such as slip** — slip may affect the stability state or change contact conditions, but it is **not automatically synonymous with tip-over**; including it within a **composite boundary condition** requires a **separate mechanical justification**. **Adopted decision (binding):** structure of the boundary condition — **composite permitted, not presumed**; constituent conditions — **not adopted** at this stage; relation to slip — **separate**, inclusion requires independent mechanical justification. **Status:** structure of the tipping-boundary condition **closed**; **constituent mechanical conditions not yet adopted**. Next — examination of **loss of equilibrium about the tipping axis** as the **first candidate** condition, then **change in support/contact state** as **independent candidates**.

- **2026-11-30 (v66)** — C.8 **Stage 3 — `Stability margin`, order fixed: mechanical definition of the tipping boundary first.** The next step is the **mechanical definition of the tipping boundary** — fixing the **mechanical condition at which the rover is deemed to have reached the tipping boundary** about a given actual axis; **not** the equation of the boundary in isolation from forces and support geometry. **Conceptual correction (binding):** the phrase "forces and geometry are inputs to determining the boundary" must **not** be read as if they come **after** the boundary is fully defined — the mechanical boundary **cannot be defined in isolation** from support geometry and the acting-force state; the correct order is **fix the condition for reaching the boundary first**, then **fix the variables needed to represent it**. **Three concepts distinguished (binding):** (1) **support configuration** — the contact/support point configuration from which the **actual tipping axes** arise; (2) **mechanical equilibrium** — force/moment equilibrium in the current state, per the quasi-static model or its dynamic extension; (3) **tipping boundary** — the boundary at which the state **loses the capacity to maintain stability** about a given tipping axis, per the adopted model. **Non-equivalences (binding):** (1) **loss of a single contact point is not automatically equivalent to actual tip-over** — the support configuration may change **without** tip-over occurring; (2) the condition for reaching the boundary is **not assumed** to be **always** "zero resistance moment" — this is **not fixed before** the contact model and forces are determined. **Required outputs of this step (binding):** (1) a **clear mechanical definition** of reaching the tipping boundary; (2) the **relation between the boundary and the actual tipping axis**; (3) a decision on whether the boundary is tied to **loss of equilibrium**, to a **change in support state**, or to a **composite mechanical condition**; (4) keeping the **computational formula of $M_i$ open**; (5) **not adopting** the friction model or moment equations **before** the requirements are known. **Adopted decision (binding):** order of work — **mechanical boundary first**; subject of settlement — **the condition for reaching the tipping boundary**; support geometry — its requirements **derived from the boundary definition**; forces and moments — their requirements **derived from the boundary definition**; final equation — **deferred**. **Status:** order fixed — **mechanical tipping-boundary condition first**; the computational formula remains **open**. Next question: **is reaching the tipping boundary defined as loss of a stable equilibrium about the tipping axis, or is a broader mechanical condition permitted — one that may include stability limits reached before loss of equilibrium?**

- **2026-11-30 (v65)** — C.8 **Stage 3 — `Stability margin`, computational formula deferred; seven acceptance conditions adopted.** Option (b) adopted: **defer the choice** of a computational formula and **fix the conditions any future formula must satisfy**. **Not an arbitrary deferral** — a **methodological decision** preventing a stable conceptual definition from being converted into a **mechanically unjustified equation**. **Mechanical reason (binding) — why no base formula is adopted now:** `Stability margin` is tied to the tipping boundary, but **how that boundary is represented mechanically is not yet settled**; a **moment difference** assumes resistance and tip-over moments about the axis can be determined; a **moment ratio** adds a dependence on a denominator that must be defined and valid; a **state-space distance** requires defining the state space and a mechanically meaningful metric; choosing any now would **precede** the requirements the formula must satisfy. **Seven acceptance conditions (binding):** (1) **boundary correspondence** — the formula represents the relation between the current mechanical state and the **actual tipping boundary of the axis**; (2) **sign consistency** — satisfies the adopted convention ($M_i>0$ safe side; $M_i=0$ critical boundary; $M_i<0$ boundary crossed); (3) **mechanical validity** — based on a **justified mechanical model**, **not** a formal mathematical transformation; (4) **axis-specific validity** — valid for the **specific axis** and preserves **differences of boundaries across axes** where they exist; (5) **critical-violation preservation** — the formula and any later aggregation **must not hide** a critical violation; (6) **computability** — computable from **operational inputs or declared estimates**, with **documented sources and validity limits**; (7) **independent empirical evaluation** — **does not conflate** crossing the calculated boundary with the rover's **actual tip-over**. **Adopted decision (binding):** base formula — **not adopted** at this stage; moment difference — **candidate, not adopted**; moment ratio — **candidate, not adopted**; state-space distance — **candidate, not adopted**; formula acceptance conditions — **adopted now**; formula choice — **deferred** until the mechanical requirements are complete. **Nature of this decision (binding):** deferring the formula is **not arbitrary** — it is a methodological decision preventing a stable conceptual definition from being converted into a mechanically unjustified equation. **Status:** computational formula **deferred by design** with binding acceptance conditions; next — **mechanical requirements** — how the tipping boundary is represented mechanically, and the forces/moments/support geometry that must be characterized before a formula can be chosen.

- **2026-11-30 (v64)** — C.8 **Stage 3 — `Stability margin`, two foundational questions settled (per-axis formula variation; sign convention). Neither decision adopts a computational formula; they constrain the choice of formula.** **Foundational Q1 (settled, binding):** the computational formula **may differ across tipping axes** if the **mechanical nature requires it**, **provided the justification is documented**; binding constraint — *"Differences in computational formulation across tipping axes **must preserve the same conceptual meaning of `Stability margin`** and the **same safety interpretation of its sign**."* **Consequences (binding):** differing equations **do not permit** the margin to represent a **mechanical resistance** on one axis and a **non-equivalent geometric distance** on another **without proving consistency of meaning**; **independent verifiability per axis** is preserved, and a **critical violation must not be hidden**. **Foundational Q2 (settled, binding):** $M_i > 0$ — the state lies on the **safe side** of the tipping boundary; $M_i = 0$ — the state is **at** the critical tipping boundary; $M_i < 0$ — the state has **crossed the calculated stability boundary** under the adopted mechanical model. **Meaning constraint (binding):** a **negative** value does **not** mean the rover has **actually tipped over** — it means the state has **crossed the calculated stability boundary**; **actual tip-over remains an independent empirical outcome**. **Additional constraint (binding):** every **axis-specific** model **must preserve this convention**, **even if** its computational formula differs. **Adopted decision (binding):** formula across axes — **may differ** with mechanical justification; consistency of meaning — **mandatory** across all axes; positive — safe side; zero — at the boundary; negative — crossed the calculated stability boundary; actual tip-over — **independent empirical evaluation**. **Nature of this decision (binding):** these two decisions **do not adopt** a computational formula — they **set the conditions for choosing** one. **Status:** foundational questions **closed**; next — examination of the candidate computational formulas themselves.

- **2026-11-30 (v63)** — C.8 **Stage 3 — `Stability margin`, conceptual definition of $M_i$ settled at the conceptual level: `boundary-referenced mechanical margin`.** No **mathematical form** imposed — $M_i$ is **not** a moment difference, a moment ratio, or a geometric distance at this stage. **Conceptual correction (binding):** a distinction must be drawn between two things — (a) $M_i$ being **tied to the tipping boundary** (required for the definition of the margin); (b) $M_i$ being **necessarily a relative quantity** (a **mathematical choice not yet settled**). The claim that an absolute quantity makes inter-axis comparison impossible is **not accurate** — it is possible to have independent moment margins per axis, each with its own critical boundary, and to evaluate each margin **against its own boundary** **without** converting the original quantity into a ratio; the **difference of critical boundaries** across axes **does not force** a relative formula — it forces the **acceptance criterion of each axis to be tied to that axis's own boundary**. **Adopted concept (binding):** *boundary-referenced mechanical margin* — $M_i$ is the **amount by which the current mechanical state departs from the actual tipping boundary of axis $i$**, while **preserving its tie to that axis's own boundary**. Conceptually: $M_i$ = margin of the current mechanical state relative to the critical tipping boundary of axis $i$. This is **not a computational equation** and **does not** fix whether the margin is a moment difference, a ratio, or a geometric distance. **Consequences (binding):** (1) the margin has **no meaning without a specified reference tipping boundary**; (2) **each axis has its own reference boundary**; (3) the **sign** must express the **side of the boundary** on which the state lies, according to a **unified convention**; (4) margins are **not required to be numerically directly comparable across axes** before an appropriate computational formula is adopted; (5) **aggregation must not hide** a critical violation on any single axis. **Adopted decision (binding):** option A (absolute quantity independent of the boundary) — **conceptually rejected** as a definition of the margin; option B (quantity tied to the tipping boundary) — **accepted after modification** (boundary-referenced mechanical margin); option C (dual quantity) — **not necessary** at this stage. **Nature of this decision (binding):** it settles the **physical meaning** of $M_i$ **without** imposing a mathematical form; whether the computational formula is a difference, a ratio, or a distance remains **deferred**. **Status:** conceptual definition of $M_i$ **closed**; next — the **computational form** of $M_i$ and its **sign convention**.

- **2026-11-30 (v62)** — C.8 **Stage 3 — `Stability margin` detailed mechanical formulation — Question A (order of construction) settled and Question B (quantitative representation structure) settled; representation is a set of independent margins per relevant tipping axis, adopted as a *structural* decision, not a decision about the mathematical formula of the margin.** **Question A (settled, binding):** the general formulation precedes the contact-model choice, **not only** to avoid imposing a mathematical form in advance, but to **preserve the independence of the measure's definition from the model used to compute it**. **Adopted order:** (1) define the **mechanical quantity** that `Stability margin` represents; (2) fix its **relation to the actual tipping boundaries**; (3) fix **how the margin is represented per axis**; (4) fix the **role of forces, moments, and support geometry**; (5) choose the **contact and friction model** that supplies the required inputs; (6) fix the **computation and verification method**. **Consequence (binding):** `Coulomb friction` or `friction cone` is **not chosen before** the requirements the contact model must serve are known. **Question B (settled, binding):** representation is a **set of independent margins per relevant tipping axis** — $\mathbf{M}_{stab} = [M_1, M_2, \dots, M_n]^T$ — where $M_i$ is the **stability margin associated with actual tipping axis $i$**, and $n$ is the **number of mechanically relevant axes in the current support configuration**; **each axis has its own critical boundary**, which may differ from other axes' boundaries. **Explicit non-definition (binding):** $M_i$ is **not** defined at this stage as a **moment difference**, a **moment ratio**, or a **geometric distance** — these are **possible formulations**, **not necessarily equivalent**; the choice is **deferred**. **Sign and meaning constraint (binding):** it is **not sufficient** to name the output a "vector" — the **sign and mechanical meaning of each component must be consistent** with the earlier stability decision, **while the computation method remains open**. **Adopted decision (binding):** order — **general formulation first**, then contact model; representation — **a set of independent margins per axis**; definition of $M_i$ — **deferred**; moment ratio — **not adopted**; distance in state space — **not adopted**; aggregation — **must not hide** a critical violation on any single axis. **Nature of this decision (binding):** a decision about the **structure of representation**, **not** about the **mathematical formula of the margin**. **Status:** A, B closed; next — **definition of $M_i$**.

- **2026-11-30 (v61)** — C.8 **Stage 3 — `Stability margin`, Question C settled at the level of structural principles; #3 and #6 settled at that level; the numerical model deferred to the detailed mechanical formulation.** **#3 Rover speed — settled (binding):** *"Rover speed **may contribute** to the quasi-static formulation through **explicitly justified** contact, friction, or slip-related models. In the dynamic extension, **acceleration and other relevant inertial effects** determine the dynamic contributions. **Speed and acceleration must not be treated as interchangeable inputs.**"* **Roles distinguished (binding):** quasi-static — speed may enter through the **contact/friction/slip model**, **if justified**; dynamic — speed enters as part of the kinematic state, but **inertial forces are tied to acceleration**; general constraint — speed alone **must not** substitute for acceleration. **Residual openness (binding):** whether speed is **necessary or optional** in the quasi-static formulation is **not yet settled** — it depends on the **contact model** to be adopted. **#6 Contact conditions — settled (binding) — four principles:** (1) **friction** — **must not be reduced** to a constant value **without physical or empirical justification**; a constant coefficient **may** be used if the **model scope and conditions justify it**; (2) **slip state** — an **independent element** of the contact model, **not** a mere dynamic correction; (3) **contact points** — determined by **rover configuration, support geometry, and current contact conditions**; they **may change** during motion or configuration change; (4) **contact-state validity** — the validity of a **previous contact-point set must not be assumed** after the support configuration changes, **without re-evaluation**. **Limits of this settlement (binding):** what is settled now is the **structural requirements of the inputs**; **not** adopted at this stage — a friction equation, a slip model, or a contact-point computation method, **all deferred** to the detailed mechanical formulation. **Status of the three `Stability margin` framework questions (A, B, C): closed.** #3 and #6 **settled at the level of structural principles**. Next: detailed mechanical formulation of `Stability margin`.

- **2026-11-30 (v60)** — C.8 **Stage 3 — `Stability margin`, Question B settled: tipping axes handled via body-fixed reference axes (description/comparison) plus configuration-dependent tipping axes (actual, derived from support/contact geometry); reference axes do not substitute for actual axes.** **Mechanical distinction (binding):** **body-fixed reference axes** are geometric axes attached to the rover body, used for **description and comparison**; **configuration-dependent tipping axes** are the **actual tipping axes**, derived from the **support-point and contact geometry at the current configuration**. **Consequences (binding):** (1) reference axes **do not replace** actual tipping axes; (2) use of reference axes **must not** hide a possible tip-over about an axis **not represented** among them; (3) the handling of multiple tipping axes must remain **consistent with the no-merge decision** — aggregation **must not** hide a critical boundary violation **on any single axis**. **Question B.1 — critical boundary per axis (settled):** *"The critical stability boundary **may differ** across tipping axes, depending on support geometry, contact configuration, and applicable mechanical conditions. **Equality of critical boundaries across axes must not be assumed without justification.**"* **Consequences:** differing boundaries **are permitted**; they are **not assumed** to differ necessarily; a **uniform boundary is not adopted without mechanical justification**; **numerical values and the method of computing boundaries are deferred** to the detailed mechanical formulation. **Question B.2 — multi-axis verification (settled):** *"Stability assessment **must account for all mechanically relevant tipping axes** arising from the current support configuration. Any aggregation across axes **must preserve critical boundary violations**, and a **safe result on one axis must not compensate for a critical violation on another**."* **Consequences:** multi-axis verification is **mandatory**; actual axes are determined **by support and contact configuration**; **no compensation** between axes when a critical violation exists. **Adopted decision (binding):** difference of critical boundaries **permitted**, equality **not assumed** without justification; number of axes = **all mechanically relevant axes**; verification = **multi-axis**; aggregation **must not hide** a critical violation on any single axis; numerical values and computation method **deferred** to the detailed mechanical formulation. **Status of `Stability margin` questions: A, B closed; C open.** Next: Question C (#3 and #6).

- **2026-11-30 (v59)** — C.8 **Stage 3 — `Stability margin`, Question A settled: quasi-static formulation as initial basis, with a conditional dynamic extension; slip treated within the contact/friction model, not as a dynamic correction.** **Mechanical correction (binding):** the statement that a quasi-static model "fails at slip" is **incorrect** — slip is **not necessarily a dynamic phenomenon** (it may occur in a quasi-static state), and a dynamic correction **does not automatically address slip**. **Three distinct matters separated (binding):** (1) **quasi-static stability** — evaluation of the stability margin under the assumption of force/moment equilibrium or neglect of inertial effects; (2) **dynamic stability** — evaluation of the effect of acceleration and dynamic forces/moments; (3) **contact/slip state** — the contact and friction state, **independent** of the choice between quasi-static and dynamic model. **Adopted formulation (binding):** adopt a **quasi-static formulation** as the initial basis, with a **dynamic extension** kept as a **declared option conditional on representing acceleration and dynamic forces**; **slip is not treated as a mere dynamic correction** — it is handled **within the contact and friction model**. **Consequences (binding):** (1) the quasi-static formulation is the **initial basis** and does **not** claim completeness; (2) the dynamic extension is **declared and conditional** — it requires a **representation of acceleration and dynamic forces** before adoption; (3) **slip** is a **contact/friction matter** and is **not** resolved by the quasi-static/dynamic distinction; (4) adopting the quasi-static basis now **does not** mean the hybrid formulation is complete, and does **not** settle #6. **Status of `Stability margin` questions: A closed; B and C open.** Next: Question B (tipping axes).

- **2026-11-30 (v58)** — C.8 **Stage 3 — `Slope angle`, Question C settled: declared usage relation with explicit limits — not a derivation relation, not an exclusive dependency.** **Terminological correction (binding):** `Slope angle` is **not** to be described as an absolutely "necessary" input — mechanical formulations of stability margin **may** use surface geometry **directly** without invoking an independent slope-angle variable. **Adopted formulation:** *"`Slope angle` is an explicitly identified terrain-related input to the `Stability margin` formulation, but it is neither sufficient on its own nor assumed to be the only representation of terrain effects."* **Consequences (binding):** (1) slope angle is a **declared input** in the relation between the two measures; (2) it is **not sufficient alone** to derive `Stability margin`; (3) it is **not assumed to be the only input** representing terrain effects; (4) a mechanical formulation using **surface geometry directly** is **not prohibited**, provided it is **justified** when `Stability margin` is formulated; (5) the directional relation `Slope angle → Stability margin` is **a usage relation, not an exclusive mathematical dependency**. **Deferred to the `Stability margin` step (binding return obligation, not an open-ended deferral):** mechanism of insertion (linear/non-linear, threshold/distributional); mechanical formulation and its detailed inputs; **support geometry**; **contact conditions**; **mass distribution / center of gravity**; any additional input the mechanical formulation reveals as necessary. **Non-finality of the listed inputs (binding):** the list is **not** declared final, and the three named inputs are **not** declared sufficient. **Status of the three `Slope angle` framework questions (A, B, C): closed.** Next per the adopted work order: `Stability margin` formulation, including the settlement of #3 and #6.

- **2026-11-30 (v57)** — C.8 **Stage 3 — `Slope angle`, Question B settled: measurement reference = point-local gravity vector; display/aggregation reference = patch-level reference.** **Methodological correction (binding):** the measurement reference and the display/aggregation reference are **not to be conflated** — point-local gravity is the **physical reference for computing surface slope at each measurement position**; the patch-level reference is a **unified reference for display, comparison, and aggregation**, derived from the **declared gravity model** of the patch; the patch reference is **not a substitute** for local measurements, and aggregation **must not** hide changes in gravity direction within the patch. **Adopted decision (binding):** measurement reference — point-local gravity vector; display/aggregation reference — patch-level reference; relation — the aggregation reference **does not replace** local measurements; gravity variation within the patch — **retained** if it is **significant** relative to the required measurement accuracy; definition of local horizontal — the plane **perpendicular to the local gravity vector**; gravity-model update — changes the **accuracy of the vector estimate**, **not** the geometric definition. **Additional binding constraint:** if the change in gravity direction within the patch is **non-negligible** relative to the required measurement accuracy, a **single representative vector must not be assumed sufficient** — the **spatial variation must be retained**, or the **patch must be divided** into suitable sub-scopes. **Local horizontal — binding definition:** *"The local horizontal plane is the plane perpendicular to the local gravity vector."* The **geometric definition is fixed**; the **gravity model used to estimate the vector is updatable**; updating the model changes the **accuracy of the direction estimate**, **not** the meaning of the local horizontal plane. A uniform gravity direction over the lunar surface is a **model assumption**, **not** part of the definition. **Status of Questions A and B: closed.** Next: Question C (relation to `Stability margin`).

- **2026-11-30 (v56)** — C.8 **Stage 3 — `Slope angle`, Question A settled: representation level = numerical + spatial distribution + critical local condition; no temporal dimension at this stage.** **Methodological correction (binding):** the spatial distribution is **not** tied exclusively to the rover's actual footprint — tying the definition to rover size or wheel geometry **before those are settled** would make it **dependent on an undecided parameter**; the footprint may serve as **one experimental evaluation scope later**, but is **not a definitional condition**. **Adopted representation (binding):** (1) **numerical** — a local slope value, or a value representative of a **declared evaluation patch**; (2) **spatial distribution** — the slope distribution **within the declared evaluation patch**; (3) **critical local condition** — retention of **critical-slope regions**, which must **not** be hidden by an averaged patch value. **Rejected at this stage:** adding a **temporal dimension** — not because it is invalid, but because it would introduce a **dependence on a motion model not yet settled**, violating per-measure formulation independence (Decision 1). **Consequence (binding):** an averaged slope value **alone is not a sufficient output**; the critical local condition must be reported alongside it. Next: Question B (measurement reference).

- **2026-11-30 (v55)** — C.8 **Stage 3 — Decision 1 adopted and closed: per-measure formulation independence, with a declared-sharing clause.** Each measure has its **own independent quantitative formulation**; model type, representation level, and time horizon are chosen **according to its operational nature**. **No unified framework is imposed**, and **no categorical prohibition of sharing** is imposed either — sharing is **declared and justified, never assumed**. **Adopted rule (binding):** each measure has its independent quantitative formulation, and model type, representation level, and time horizon are chosen according to its operational nature; two or more measures **may** share a specific model or mathematical component, **provided** the sharing is **declared**, **scientifically justified**, and **scoped**, while preserving the **independence of each measure's definition, function, and outputs**. **Four conditions for sharing (binding):** (1) **scientific justification** — similarity in the nature of the problem or a mathematical necessity, **not** merely that the measures share inputs; (2) **defined scope** — sharing is in a **sub-model, a computation mechanism, or a mathematical representation**; sharing of the **entire framework is not assumed**; (3) **output independence** — sharing does **not** permit merging measures or treating one as a substitute for another; (4) **reviewability** — the reason for sharing, its scope, and its effects are **documented before** it is adopted in the formulation. **Worked example (binding illustration):** `Slope angle` and `Stability margin` sharing terrain data (#1) does **not** justify sharing a single computational model — the first derives **surface slope**, the second evaluates **torque margin**; any mathematical sharing between them requires an **independent justification**. **Status of Decision 1: closed.** Next: `Slope angle` formulation.

- **2026-11-30 (v54)** — C.8 **Stage 3 (Quantitative formulation) — general principles adopted.** Per-measure formulation follows; **no unified mathematical framework is imposed** across the five measures. **Methodological correction (binding):** a dynamic or quasi-static model choice is **not** a single decision for all five measures — `Slope angle` is a geometric quantity, `Stability margin` is a mechanical evaluation, `LRI` is an operational-evidence evaluation; imposing one model type would create **formal uniformity with no scientific necessity**. **Three principles adopted (binding):** (1) **definitional independence ≠ physical independence** — rover pose may affect more than one measure and terrain conditions may affect several assessments, but sharing an input or a causal relation does **not** permit merging measures into one; (2) **no unified mathematical form is imposed** — one measure may be numerical, another multi-dimensional, a third evidence-based; the **mathematical form must follow the operational meaning**, not the reverse; (3) **`Open by Design` is not an open-ended deferral** — every deferred item carries a **specific question**, a **defined settlement stage**, and a **condition preventing bypass without a documented decision**. **What can be fixed now vs. deferred (per measure):** model type — formulation chosen according to each measure's physical/operational nature now, dynamic/quasi-static for `Stability margin` deferred; representation level — no unified representation imposed now, numerical/qualitative/hybrid per measure deferred; predictive horizon — no unified horizon assumed now, `Collision Avoidance Capability` horizon deferred; inter-measure relation — measures **definitionally independent** with **declared interactions permitted** now, nature of interactions and representation deferred; `Open by Design` — each open item carries a return obligation and justification now, inclusion/exclusion decisions per measure deferred; relation to ground truth — **evaluation only, per Review B** now, verification/evaluation tooling details deferred. **Adopted work order (binding):** (1) fix the general principles of quantitative formulation; (2) formulate `Slope angle`; (3) formulate `Stability margin`, settling #3 and #6; (4) formulate `Collision Avoidance Capability`, settling #8, #16, #14; (5) formulate `LRI`, settling #9–#12; (6) formulate `Mission resource margin`, settling #19–#21, resources, and limits; (7) consistency check across measures **without merging them**. **First decision — per-measure formulation independence:** each measure has its **own quantitative formulation**, and the choice of model type, representation level, and time horizon is made **at the level of that measure**, **not** by imposing a unified mathematical framework on the five measures. This decision fixes the limits of the general framework **before** entering any equation. Next: adopt per-measure formulation independence, then begin `Slope angle` formulation.

- **2026-11-30 (v53)** — C.8 **Stage 2 — `Mission resource margin` inputs classified; stage closed provisionally and conditionally. Stage 2 complete for all five measures.** **Not** a final adoption of its resources. `Thermal` (#19), `communications` (#20), `computation/memory` (#21) recorded as **Open by Design**. **Sub-question settled — time is not a stock resource:** `energy` is a **stock resource** measurable as available inventory; `time` is **not a material stock**; they must **not** be placed under one concept without distinction. **Candidate core input set (adopted, not finally):** #17 energy — available resource from which mission and return consumption can be estimated; #18 time — **independent temporal dimension**, determines available time window and time needed for mission completion or return; #22 mission requirements — **source for requirement estimation, not a resource**; #23 safe-return path — **planning output (P)**, determines the return path from which requirements are derived; #24 return requirement — **estimate (R)**, estimated resources needed for return; #25 resource available for return — **O/E**, available resource state at return assessment. **Open by Design:** #19 thermal — included if insufficient thermal capability threatens a vital function or the safe state; #20 communications — included if loss of communication threatens the ability to return or reach a safe state; #21 computation/memory — included if their deficit disables a function necessary for safety. **Time classification (binding) — three distinct concepts:** **available time** = the time window available under declared mission conditions and time constraints; **required time** = the estimated time to complete the mission or execute safe return; **time margin** = the relation (difference, per a later quantitative formulation) between the available window and the required time. This does **not** mean time is treated as an energy stock or that it has a **shared aggregation unit** with energy. Further distinction required: **remaining clock time** vs. **time actually available to the mission** — the first may be large while mission conditions or constraints impose a **shorter window**. **Non-compensation constraint (binding):** an energy surplus **must not** compensate for a time deficit, nor the reverse; distinct resources **must not** be reduced to a single number that hides a **critical deficit** in any one of them. **Conditional-closure constraints (binding):** (i) closing Stage 2 does **not** mean the candidate core set is **finally adopted**; (ii) closing Stage 2 does **not** mean #19–#21 are **unnecessary** — their inclusion is governed by the **functional scope rule** (v43), **not categorically**; (iii) Stage 3 **must return explicitly** to — (a) actual resource set, (b) per-resource limits, (c) requirement estimation, (d) inter-resource relations, (e) the inclusion/exclusion decision for #19–#21 with justification, (f) the quantitative relation to `R_mission`/`R_safe_path` — and must document each; (iv) if the quantitative formulation reveals that **another resource is necessary**, the "candidate core" label **does not prevent its addition**, provided the **reason is documented**. **Nature of closure:** provisional and conditional, not final for `Mission resource margin` inputs. **Stage 2 status — complete for all five measures:** `Slope angle` — closed (settled); `Stability margin` — closed provisionally and conditionally; `Collision Avoidance Capability` — closed provisionally and conditionally; `LRI` — closed provisionally and conditionally; `Mission resource margin` — closed provisionally and conditionally. **Next:** Stage 3 (Quantitative formulation), carrying forward all **Open-by-Design** obligations and all **conditional-closure** constraints.

- **2026-11-30 (v52)** — C.8 **Stage 2 — `LRI` inputs classified; stage closed provisionally and conditionally.** **Not** a final adoption of its evidence types; evidence measurement, sources, and dependencies deferred to Stage 3. **Sub-question settled — `#7` is not a direct input to `LRI`:** `LRI` does **not** measure position itself; it assesses the **reliability of the position-estimation process** through operational evidence; entering the position value as evidence of its own reliability would **conflate the output of the estimation process with the evidence that permits assessing the reliability of that process**. **Input classification (adopted):** #7 rover position — **not a direct input** (estimation output, not evidence of its reliability); #9 internal consistency — candidate core (potential operational evidence); #10 map/landmark agreement — candidate core; #11 signal/observation quality — candidate core; #12 temporal estimation stability — candidate core; #8 `Sigma_hat_loc` — **outside the candidate set** (not adopted as evidence within `LRI` per prior decisions). **Three binding constraints preserved:** (i) adopting #9–#12 does **not** mean adopting four independent sources — several evidence items may arise from the **same source**; the source and dependencies of each evidence item must be documented; (ii) **no compensatory aggregation** — identifying evidence items does not grant permission to aggregate them in a way that lets the strength of one evidence item **hide a critical weakness in another**; (iii) **no evaluation-data leakage** — `e(t)` and `s_GT(t)` **must not** be used in `LRI`'s operational computation; they remain in the **evaluation layer** per Review B. **Status of #8 (preserved, not expanded):** `Sigma_hat_loc` remains **Potential related input — not adopted as LRI evidence**; **not** converted at this stage into a new open obligation, preserving the prior decision **without expanding the review's scope**. **Conditional-closure constraints (binding):** (i) closing Stage 2 does **not** mean #9–#12 are **finally adopted** as evidence types; (ii) closing Stage 2 does **not** mean the evidence set is **complete**; (iii) Stage 3 **must return explicitly** to — (a) the **measurement** of each evidence item; (b) the **source** of each evidence item; (c) the **dependencies** among evidence items; (d) the **judgment/aggregation logic** — and must document each with justification; (iv) if the quantitative formulation reveals that **another evidence type is necessary**, the "candidate core" label **does not prevent its addition**, provided the **reason is documented**. **Nature of closure:** provisional and conditional, not final for `LRI` inputs; the judgment logic is **not** fixed. **Next:** `Mission resource margin` inputs — the last measure in Stage 2.

- **2026-11-30 (v51)** — C.8 **Stage 2 — `Collision Avoidance Capability` closed provisionally and conditionally.** **Not** a final adoption of its inputs. `Sigma_hat_loc` (#8) and `predictive horizon` (#16) recorded as **Open by Design** and carried forward as **Stage-3 obligations**. **Candidate core input set (identified, not finally adopted):** #7 rover position — determines spatial relation between rover and obstacles; #13 known obstacles — determines the bodies against which avoidance is assessed; #14 stopping distance — **derived**, estimates distance required to halt motion; #15 maneuvering capability — **derived**, determines whether an avoidance maneuver is feasible within motion and environmental constraints. **Open by Design:** #8 `Sigma_hat_loc` — how position uncertainty enters avoidance-margin assessment is settled in Stage 3; #16 predictive horizon — temporal scope of assessment settled in Stage 3. **Reservation on #14 (binding):** `Stopping distance` is **not** to be read as an input independent of motion conditions; it is a **derived value** depending on velocity, deceleration, and **motion-response assumptions**; Stage 3 **must record the sources of these assumptions and their validity limits**; the presence of velocity here does **not** automatically settle its status in `Stability margin` — necessity of an input is settled **per measure** according to that measure's physical model. **Two additional binding constraints:** (i) **#8 is not excluded** — deferring it does **not** mean position uncertainty is irrelevant to avoidance; it must **not** be assumed that `Sigma_hat_loc` alone is sufficient to represent uncertainty in the **spatial relation with the obstacle**; (ii) **#13 means obstacles known to the system within the declared coverage scope**, and does **not** establish that the space is free of undetected obstacles (consistent with v40). **Conditional-closure constraints (binding):** (i) closing Stage 2 does **not** mean the candidate core set is **finally adopted**; (ii) closing Stage 2 does **not** mean #8 and #16 are **unnecessary**; (iii) Stage 3 **must return to them explicitly** and must **document the decision to include or exclude each**, with justification; (iv) if the quantitative formulation reveals that **another input is necessary**, the label "core" on the current set **does not prevent its addition**, provided the **reason is documented**. **Nature of closure:** provisional and conditional, not final for `Collision Avoidance Capability` inputs; the avoidance equation is **not** fixed. **Distinction preserved (v40):** no merging with `Stability margin`. **Next:** `LRI` inputs, carrying #8 and #16 forward as **Stage-3 obligations**.

- **2026-11-30 (v50)** — C.8 **Stage 2 — `Stability margin` closed provisionally and conditionally.** **Not** a final closure of its inputs. `Velocity` (#3) and `contact conditions` (#6) recorded as **Open by Design** and carried forward as **Stage-3 obligations**. **Why valid:** Stage 2 determines candidate inputs, sources, and derivation relations; it does **not** require settling every candidate before the quantitative model is known. Necessity of #3 depends on **quasi-static vs. dynamic** formulation; necessity of #6 depends on **physical-model assumptions** (friction/contact representation, validity limits of the stability model); both are recorded **explicitly as open issues**, not omitted/forgotten. **Settled input status:** #1 terrain data — candidate core, **intermediate input**, does **not** enter the torque computation directly; #2 estimated rover pose — candidate core; #4 mass distribution / CoG — candidate core; #5 support geometry — candidate core, derived; #3 velocity — **Open by Design**, settled in Stage 3; #6 contact conditions — **Open by Design**, settled in Stage 3. **Conditional-closure constraints (binding):** (i) closing Stage 2 does **not** mean the candidate core set is **finally adopted**; (ii) closing Stage 2 does **not** mean #3 and #6 are **unnecessary**; (iii) Stage 3 **must return to them explicitly** and must **document the decision to include or exclude each**, with **physical justification**; (iv) if the quantitative formulation reveals that **another input is necessary**, the label "core" on the current set **does not prevent its addition**, provided the **reason for the addition is documented**. **Nature of closure:** provisional and conditional, not final. **Next:** `Collision Avoidance Capability` inputs, carrying #3 and #6 forward as **Stage-3 obligations**.

- **2026-11-30 (v49)** — C.8 **Stage 2 — `Stability margin` candidate core inputs identified (not adopted).** No torque equation fixed. `Velocity` (#3) and `contact conditions` (#6) left **open** pending physical-necessity examination. **Relation to `Slope angle` — explicit sharing of terrain data (#1), without assuming that all of #1–#6 are final inputs:** #1 — `Slope angle`: derivation of surface slope relative to horizontal; `Stability margin`: determination of surface geometry and support conditions needed for torque evaluation. #2 — `Slope angle`: not necessary; `Stability margin`: **candidate** for current pose relative to tipping limits. #3 — `Slope angle`: not an input; `Stability margin`: **candidate** for dynamic effects — **open**. #4 — `Slope angle`: not used; `Stability margin`: **core element** in physical torque evaluation. #5 — `Slope angle`: not used; `Stability margin`: determines support points and possible tipping limits. #6 — `Slope angle`: not used; `Stability margin`: may affect validity of the stability model — **open**. **Binding methodological point — `#1` is an intermediate input in `Stability margin`, not a direct torque input:** in `Slope angle`, #1 yields a geometric slope; in `Stability margin`, #1 is used to determine **surface geometry and support conditions** — i.e., an **intermediate input from which #5 (support geometry) is derived**, not a direct input into the torque computation itself; recorded so that #1 is **not** later misread as entering the torque equation directly. **Candidate core input set for `Stability margin` (identified, not adopted):** terrain data (#1) as intermediate input leading to #5; estimated rover pose (#2); mass distribution / CoG (#4); support geometry (#5). **Left open pending physical-necessity examination:** rover velocity (#3) — open, depends on whether the quantitative formulation accounts for dynamic effects or is limited to a quasi-static evaluation; contact conditions (#6) — open, physical necessity not yet settled. **What this does not establish:** the candidate core set is **not** a final adoption; the torque equation is **not** fixed; the role of #3 and #6 is **not** decided. **Physical relation still to be settled (later stage):** restoring torque, tipping torque, support-point geometry, mass distribution / CoG, terrain contact state — per the adopted `Torque margin` definition relative to the tipping limits appropriate to the current state. Next: settle the open status of #3 (velocity) and #6 (contact conditions), or proceed to the next measure.

- **2026-11-30 (v48)** — C.8 **Stage 2 — `Slope angle` inputs and provenance settled.** **Binding methodological correction:** the closed operational definition of `Slope angle` is the **absolute inclination of the terrain surface relative to the horizontal reference plane** — **not** the inclination relative to the rover body or to the direction of motion; introducing rover pose or motion direction into its definition would **reopen the closed definition** and is **rejected methodologically**. **Three distinctions fixed:** (i) **absolute terrain slope** = the adopted `Slope angle`; (ii) **directional slope** = potential derived quantity, **not adopted**; (iii) **rover-relative inclination** = **not `Slope angle`**. Directional slope may be useful for motion-risk assessment but **must not replace `Slope angle` or alter its closed definition**. **Settled inputs and provenance:** primary input = **terrain data (#1)**; derived value = `Slope angle`; geometric reference = horizontal reference plane per the C.8 definition; rover pose (#2) = **not a necessary input**; rover velocity (#3) = **not an input**; motion direction = **not required** for the basic value; `Directional slope` = **not added** to the measure now; relation to `Stability margin` — both may share terrain data but each has a **different derivation and use**. **Provenance (binding):** terrain data may come from **sensor measurements**, a **prior terrain map**, or a **combination of both**; **no specific sensor (camera, LiDAR) or map adopted now**; **no numerical accuracy or resolution fixed**; **source accuracy and coverage limits must be recorded when the experimental setup is defined**. **Not opened:** directional slope, motion-risk assessment inputs, stability-margin input derivation — deferred to their respective examinations. Next: proceed to the next measure's inputs (`Stability margin`) **or** settle a remaining `Slope angle` point.

- **2026-11-30 (v47)** — C.8 **Stage 2 — preliminary input table structurally and provenance-audited.** Audit is **structural and provenance-based**, **not** final adoption of the list; **no new inputs added** at this stage. **Four corrections adopted (binding):** (1) **raw input vs. derived estimate — explicit separation** — terrain data is an operational input; `Slope angle` is a **derived estimated value**; rover pose may be an **estimated state** (not necessarily direct IMU); contact geometry is **derived** from pose + terrain; stopping distance and maneuvering capability are **derived model outputs**; (2) **`Sigma_hat_loc` inside `LRI` — not yet adopted as evidence** — v42 defines them as distinct measures and permits joint use in a later assessment, but does **not** adopt `Sigma_hat_loc` as evidence within LRI; recorded as **potential related input — not yet adopted as LRI evidence**; (3) **mission requirements vs. resources — explicit separation** — `Mission requirements` is **not** an available/consumed resource but a **source for requirement estimation**; the safe-return path is a **planning output**; the requirement is a **resource estimate derived** from path and conditions; the available is the **actual or estimated state** of the resource — these must appear **separately**; (4) **ground truth / reference — explicit separate layer** — absence of GT from the operational input list is correct; provenance column must state that reference data exist **for evaluation only, outside operational computation paths** — `s_GT(t)`, `e(t)`, `T_GT(i,j)`, any independent reference used to verify actual collision/overturn/failure; **not** added as operational inputs; recorded in a **separate evaluation layer**. **Audit decision recorded:** raw vs. derived — explicit separation; operational vs. estimated — recorded independently of source type; `Sigma_hat_loc` within LRI — **not adopted as evidence yet**; mission requirements vs. resources — requirements separated from available and derived; ground truth — separate evaluation layer; shared inputs — per-measure usage documented. Next: begin per-measure examination with `Slope angle`, settling its inputs and sources **without reopening its operational definition**.

- **2026-11-30 (v46)** — C.8 **Stage 2 (Required inputs and provenance) — method adopted.** **Method:** unified **preliminary** input table for the five measures first (candidate inputs, **not** final adoption), then individual examination per measure. **Steps:** (1) unified preliminary table of candidate inputs; (2) record each candidate input's source **without assuming** a source dependency; (3) identify which measures **may** use the same input; (4) examine each measure individually; (5) update the unified table after each examination, preserving the distinction between a **shared input** and **how it is used** in each measure. **Binding constraint — shared input ≠ shared meaning:** two measures sharing an input does **not** imply shared meaning/computation/data path (e.g., `Slope angle` and `Stability margin` may share terrain data, but the first measures surface inclination and the second requires torque evaluation against tipping limits; a shared data source is not evidence that derived inputs are identical). **Binding constraint — provenance field for GT separation:** the table must distinguish **operational input** (available to the system) / **estimated input** (estimated value) / **ground-truth or reference input** (for evaluation only), preserving the **ground-truth non-leakage constraints** adopted in Review B. Next: prepare the preliminary candidate-input table, with **no input adopted finally** at this stage.

- **2026-11-30 (v45)** — C.12 **Comprehensive review of the five operational definitions: structural and boundary consistency — closed.** Scope: **structural and boundary consistency review** — not a reopening of the closed operational definitions, **not** an experimental sufficiency review. **Results:** risk coverage ✅ no gaps **at the risk-map / primary-measure level**; inter-measure overlap ✅ no unintended overlap (every overlap has an explicit fixed boundary); measurement-rule consistency ✅ consistent across the five measures; claim-limit clarity ✅ clear and consistent. **Methodological reservation (binding):** "no gaps in risk coverage" means **completeness of coverage at the level of the risk map and primary measures** — **not** completeness of risk **measurement**, and **does not establish experimental sufficiency**. In particular: `LRI` provides partial coverage of localization reliability and does not establish position correctness; `Collision Avoidance Capability` is bounded by known obstacles within the assessment scope; `Stability margin` does not establish that an overturn has/has not occurred; `Slope angle` alone is insufficient to establish terrain safety; `Mission resource margin` has not yet specified its actual resources or their limits. **Decision recorded:** risk coverage structurally — closed; measure consistency and claim-limits — closed; **experimental sufficiency — not established**; **reopening operational definitions — not required at this stage**; **transition to C.8 — adopted**; **implementation and simulation — not authorized**. **C.8 work order (adopted, seven stages):** (1) Operational definition — closed for the five measures; (2) required inputs and provenance; (3) quantitative formulation; (4) acceptance conditions and thresholds; (5) Hard/Soft classification; (6) aggregation and non-compensation; (7) consistency and validation requirements. **Ordering constraint (binding):** do **not** proceed directly to the equations before **inputs and their provenance are settled** — an equation is not evaluable without specifying what it receives and from where. Next: C.8, starting with required inputs and provenance.

- **2026-11-30 (v44)** — C.11 **Mission resource margin operationally closed.** Closed: operational-definition level; non-compensatory multi-dimensional nature; three distinct elements (availability / requirement / margin); five binding constraints; functional (not categorical) scope rule. **Boundary fixed at closure — relation to `R_mission` / `R_safe_path`:** `R_mission` — the measure enters the assessment of the mission's ability to continue and complete within available resources; `R_safe_path` — enters when resources needed for **safe return or reaching a safe state** are part of the assessment; **the measure is not identical to either level**; **no unified aggregation equation across the two levels** adopted at this stage; **mission success in resource terms must not hide a deficit in safe-return resources** (binding). The measure may serve **both levels according to the function being assessed**, without assuming a **quantitative relation or priority** before the next stage. **Open:** actual resource set, per-resource limits, requirement estimation, inter-resource relations, acceptance conditions, Hard/Soft, quantitative formulation and detailed relation to `R_mission`/`R_safe_path`. **Not authorized:** experimental adoption; implementation. Next: **comprehensive review of the five operational definitions** — a **structural and boundary consistency review**, **not** a reopening of the closed operational definitions.

- **2026-11-30 (v43)** — C.11 **Mission resource margin: operational principle adopted — non-compensatory multi-dimensional measure.** Defined as a **non-compensatory, multi-dimensional measure** of the **relation between available and required resources** for mission completion or preservation of **safe return / safe-state** capability under declared mission conditions — **not** a single aggregated scalar, **not** a flat equal-weight vector, **not** automatically-independent acceptance conditions. **Three elements kept distinct:** resource availability; resource requirement; mission resource margin. **Binding constraints:** (i) **no cross-resource compensation** — surplus in one resource must not compensate for a critical deficit in another; (ii) **not all resources assumed to enter** — inclusion not automatic; (iii) **resources not assumed equal in weight/importance**; (iv) **resource consumption ≠ hazard** — a deficit becomes a safety matter only when it threatens safe return / rover recovery / reaching a safe state; (v) **no reduction of distinct resources to a single number** if that would hide a critical deficit. **Scope rule (binding):** restricted to resources whose deficit can directly affect mission completion or safe-return / safe-state capability; supporting operational resources (computation, communications, thermal) are **included only when their deficit becomes relevant to that capability — not categorically**; rule of inclusion is **functional, not categorical**; concrete resource set deferred to equations. **Open:** which resources enter, per-resource limits, requirement-estimation method, inter-resource relations, acceptance conditions, Hard/Soft. Next: remaining operational-definition questions for Mission resource margin.

- **2026-11-30 (v42)** — C.10 **LRI operationally closed.** Closed: operational-definition level; hybrid multi-evidence nature; three binding constraints (internal consistency ≠ correctness; evidence independence not assumed; no compensatory masking); Review B constraint in force (no `e(t)`/`s_GT(t)`; no proof of correctness; no exclusion of overconfidence). **Boundary fixed at closure — relation to `Sigma_hat_loc`:** `Sigma_hat_loc` = uncertainty estimated by the localization system; `LRI` = operational evidence about reliability of the localization process; **joint use in a later assessment permitted**; **no priority or merging rule adopted at this stage**; **conflict between them (e.g., high LRI with excessively low estimated uncertainty) must not be hidden or resolved automatically in favor of either**. **Remaining open:** evidence types and measurement, dependencies among evidence, judgment/aggregation logic, representation, quantitative relation to `Sigma_hat_loc`, acceptance conditions, Hard/Soft. **Not authorized:** experimental adoption; implementation. Next: `Mission resource margin` — last of the five operational definitions before comprehensive review.

- **2026-11-30 (v41)** — C.10 **LRI: operational principle adopted — hybrid multi-evidence indicator.** Defined as a **hybrid, multi-evidence indicator** of the **operational reliability of the localization process** — not internal consistency alone, not map/landmark agreement alone, not signal quality alone, not a merged multi-source indicator; **general principle fixed now**, detailed evidence set deferred to the equations. **Adopted principle (binding):** multiple forms of operational evidence, **without assuming a compensatory aggregation model or a probabilistic interpretation**. **Fixed now:** nature = hybrid multi-evidence; object = operational reliability of localization process; evidence = multiple, to be specified; **compensatory aggregation not adopted**; **probabilistic model not assumed**; LRI and `Sigma_hat_loc` are **distinct measures, neither substituting for the other**; **establishing actual position correctness is outside LRI's capability**. **Three binding constraints:** (i) **internal consistency ≠ correctness**; (ii) **evidence independence must not be assumed** — source and dependencies of each evidence item must be documented; multiple indicators do not establish independence, and multiple evidence items may originate from a single source; (iii) **no compensatory masking** — strength of one evidence item must not hide a critical weakness in another merely through aggregation. **Review B constraint still in force:** LRI cannot establish actual localization correctness and must not use `e(t)` or `s_GT(t)` in operational computation; low LRI does not by itself establish a specific error; high LRI does not rule out **overconfidence**. **Open:** evidence types, measurement per evidence, mutual dependencies, aggregation/judgment logic, representation, acceptance conditions, Hard/Soft. Next: remaining operational-definition questions for LRI.

- **2026-11-30 (v40)** — C.9 **Collision Avoidance Capability operationally closed.** Closed: operational-definition level; `Avoidance margin` principle; three primary dimensions (distance, time, maneuvering); rejection of direct arithmetic difference between available and required resources. **Two boundary constraints fixed at closure:** (i) **no merging with `Stability margin`** — each measure retains its own function (collision vs rollover); quantitative relation deferred to equations/evaluation; (ii) **no fixed scope for `known obstacles` now** — scope set per experimental setup with detection/coverage limits documented; **absence of a known obstacle ≠ evidence the environment is obstacle-free**. **Remaining open:** quantitative interaction between dimensions, predictive horizon, stopping-distance computation, maneuvering measurement, probabilistic model, acceptance conditions, Hard/Soft. **Not authorized:** experimental adoption; implementation. Next: `LRI` operational definition, preserving the constraint that the indicator measures **operational evidence about localization reliability** and does **not** establish actual position correctness and does **not** rule out overconfidence.

- **2026-11-30 (v39)** — C.9 **Collision Avoidance Capability: operational principle adopted — Avoidance margin.** Defined as an **Avoidance margin** (not current capability, not probability of success, not hybrid); **general principle fixed now**, dimensional specification deferred to the equations. **Adopted principle (binding):** available margin for avoiding collision with **known obstacles**, considering (i) spatial clearance, (ii) time before potential collision, (iii) maneuvering capability under current motion and environmental constraints. **Fixed now:** nature = avoidance margin; evaluation object = avoidance against potential collision; obstacles = known within assessment scope; **distance, time, maneuvering = primary dimensions**. **Rejected formulation (binding):** margin is **not** a general arithmetic difference between available and required resources — distance, time, and maneuvering are physically distinct and cannot be subtracted or aggregated directly without a declared transformation or model. **Two binding constraints:** (i) **no guarantee from instantaneous assessment alone** — must reflect avoidance against developing motion, not merely current distance; (ii) **limits of knowledge** — `known obstacles` ≠ all obstacles present; undetected obstacles remain within coverage limits the experimental evaluation must address. **Open:** predictive horizon (fixed/variable), stopping-distance computation, maneuvering-capability measurement, probabilistic model (yes/no), inter-dimension interaction without compensatory aggregation, acceptance conditions, Hard/Soft. Next: remaining operational-definition questions for Collision Avoidance Capability.

- **2026-11-30 (v38)** — C.8 **Stability margin operationally closed.** Closed: `Stability margin` at the operational-definition level; `Torque margin` as the primary quantity; `Signed` representation; tipping axis state-dependent; negative sign = computed-boundary exceedance, **not** proof of actual overturn. **Remaining open:** equations, mathematical sign convention, multi-boundary handling, numerical representation, thresholds, acceptance conditions, Hard/Soft classification. **Not authorized:** experimental adoption of the measure; implementation. **Distinction preserved for the next measure:** `Collision Avoidance Capability` has **Collision** as primary risk and **Rollover** as secondary, limited (per the C.1 mapping v22). Next: `Collision Avoidance Capability` operational definition.

- **2026-11-30 (v37)** — C.8 **Stability margin signed representation decided.** Positive margin = stable side of the tipping boundary; negative = exceeding the stability boundary; zero = boundary state at the tipping limit. **Precise sign convention deferred to the equations.** **Separate stability indicator: not required at this stage.** **Reasoning (binding):** the sign is part of the margin's meaning, not a display convention — absolute value could hide the difference between having a restoring margin and exceeding the stability limit. **Two binding constraints:** (i) **negative-sign interpretation** — a negative value does **not** establish that an actual overturn has occurred; it means the **computed margin** exceeded the stability boundary under the adopted model; whether an overturn actually occurs is a **separate empirical evaluation matter**; (ii) **consistency under multiple boundaries** — equations must later preserve sign consistency when multiple tipping axes or boundaries are possible, and **aggregating margins must not conceal a critical exceedance at any one of them**. **Remaining open:** mathematical sign definition; multi-boundary handling. Next: remaining operational-definition questions for Stability margin.

- **2026-11-30 (v36)** — C.8 **Stability margin operational principle adopted: Torque margin** — the physical margin between the rover's **restoring moment** and **overturning moment**, evaluated with respect to the **applicable tipping boundary** under the rover's current pose, mass distribution, center of gravity, support geometry, and terrain-contact conditions. **Binding constraint on the tipping axis:** stability is **not** defined as a comparison between two moments around a **single fixed overturning axis**; the applicable tipping axis depends on support-point geometry and contact state, and may change with rover pose and terrain. **Adopted now:** torque margin as primary quantity; restoring moment, overturning moment, rover pose and heading, center of mass and mass distribution, support geometry, contact and surface conditions as influencing factors; state-dependent tipping axis. **Deferred to the equation stage:** tipping axes/boundaries specification, moment computation method, handling of multiple/varying support points, numerical representation/sign/units, acceptance conditions and thresholds, Hard/Soft classification. **Binding methodological clarification:** the angular margin is **not rejected outright** — it may be a valid approximation within a specific model and conditions, but it is **not** the general basic definition. Next: remaining operational-definition questions for Stability margin.

- **2026-11-30 (v35)** — C.8 **Slope angle operationally closed** at the operational-definition level; examination proceeds to the operational definitions of the other measures before returning to the quantitative formulation stage. **Reasoning (binding):** measures depend on one another; completing operational definitions first fixes mutual-use requirements before quantitative forms, reducing the risk of redesigning a measure after discovering another measure's needs. **Closed:** `Slope angle` at the operational-definition level. **Open:** quantitative representation and equations; mechanism for detecting locally critical conditions (**binding constraint at the equation stage**); thresholds; acceptance conditions; Hard/Soft classification. **Not authorized:** experimental adoption of the measure; implementation. Next: `Stability margin` operational definition.

- **2026-11-30 (v34)** — C.8 **Slope angle single-value vs distribution deferred to the equation stage**, with a **binding preservation constraint** fixed: any quantitative formulation of per-cell `Slope angle` must **not** allow the fitted-plane representation or an aggregation operation to **conceal a locally critical slope condition**. If a single representative value is used, an **explicit mechanism for detecting or preserving safety-relevant local extremes** must be included; alternatively, a distributional or other representation may be adopted if it satisfies the same constraint. **Binding methodological clarification:** this does **not** mean every cell must use a distribution, nor that the maximum value must always be used; the chosen representation must demonstrate it does **not** conceal a safety-relevant local condition. Adoption of min, max, or a specific distribution is **not decided**. Next: remaining operational-definition questions and transition to quantitative formulation.

- **2026-11-30 (v33)** — C.8 **Slope angle signed/unsigned decided: Unsigned.** Meaning: magnitude of terrain surface inclination. Conceptual domain \([0,\ \pi/2]\). Ascending/descending sign is **not part of the measure**; the ascending/descending distinction is **not needed inside `Slope angle`** at this stage. **Binding two-way distinction:** **slope magnitude** (what the measure captures) vs **slope direction** (an independent geometric datum that may be preserved in the terrain representation if other measures need it). **Binding constraint on interpretation:** adopting Unsigned does **not** mean slope direction is unimportant in safety evaluation; direction is not part of `Slope angle`. **Not adopted by this decision:** a second directional measure; a requirement to store slope direction as a new mandatory datum. Direction remains available within the terrain data without being conflated with `Slope angle`; the need for directional data remains **open for the measures that justify its use**. Next: remaining operational-definition questions for Slope angle, then move toward the quantitative formulation stage.

- **2026-11-30 (v32)** — C.8 **Slope angle data source decided:** geometric data source **open**; elevation samples accepted but not the sole source; mesh / heightmap / point cloud accepted subject to the **compatibility condition**; compatibility principle **fixed now**, detailed compatibility conditions deferred to the equation stage. **Compatibility principle (binding):** any terrain representation used must produce an estimate of terrain surface inclination relative to the horizontal reference plane, within **explicitly declared accuracy and resolution limits**. **Two binding constraints:** (i) representation compatibility — different data structures must not change the physical meaning of the estimated quantity; (ii) resolution limitation — spatial accuracy limits must be explicitly declared; low-resolution representations may fail to detect a **locally critical slope**. **Binding clarification:** compatibility with the physical definition does **not** by itself establish **sufficiency of the representation for safety evaluation**; the possibility of concealing critical local detail remains linked to the **fitted-plane constraint** (v31). No specific sources, algorithm, numerical bounds, or equation are adopted. Next: signed vs unsigned slope angle.

- **2026-11-30 (v31)** — C.8 **Slope angle spatial meaning decided:** slope of a **fitted plane** over the cell's data; **per-cell**; non-flat-cell quantitative handling deferred to the equation stage; single-value vs distribution **not yet decided**; loss of local detail recorded as a representational constraint. **Binding constraint on the fitted plane:** adoption does **not** establish that the cell's surface is flat; the fitted plane may **conceal a locally critical slope**; `Slope angle` is an **engineering estimate** of the cell, does **not** guarantee description of all local surface properties, and the averaged representation must **not** be allowed to conceal a critical local condition without an appropriate handling mechanism. Next: data-source definition.

- **2026-11-30 (v30)** — C.8 **Slope angle operational definition decided:** absolute **terrain** angle relative to the **horizontal reference plane**; **not** relative to rover axis or direction of motion. Independent rover-relative angle measure **not adopted at this stage**; rover pose consideration belongs to **`Stability margin`**; spatial estimation method and equations/thresholds remain open. **Three-way distinction fixed (binding):** `Slope angle` (terrain geometry relative to horizontal) / **rover-relative orientation** (pose–terrain relation) / **`Stability margin`** (physical stability evaluation). Rover heading does not change `Slope angle`; its implications for dealing with the slope belong to stability or motion-risk evaluation, not to the slope measure's definition. **Constraint on the deferral:** not adopting a rover-relative angle does **not** mean heading is unimportant for risk evaluation — only that it is not part of `Slope angle`'s definition. Next: spatial meaning of the angle within the cell.

- **2026-11-30 (v29)** — C.8 first measure selected: **Slope angle**, associated with **Excessive slope only**, initial scope **per-cell**; per-segment deferred without assumed derivation; equations and thresholds not adopted. **Constraint:** per-cell does not imply a constant or representation-independent value; how the angle is estimated from cell surface data and what it represents spatially must be specified in the operational definition. **Open operational-definition question:** local terrain surface angle relative to the horizontal reference plane (working preference — describes terrain property, does not vary with rover heading) **vs** terrain surface angle relative to rover axis and direction of motion.

- **2026-11-30 (v28)** — **C.8 opened** with scope and internal ordering fixed. **Scope:** operational definitions, quantitative formulations, acceptance conditions, thresholds, Hard/Soft classification, aggregation with non-compensation, and `Sigma_trv` modifier. **Anti-leakage and validation boundaries remain in C.9.** **Binding constraint:** gathering these areas in one item does **not** authorize adopting them in one pass; each layer remains independently examinable and approvable. **Binding internal ordering (seven steps):** operational definition → required inputs and provenance → quantitative formulation → acceptance conditions and thresholds → Hard/Soft classification → aggregation and non-compensation → consistency and validation requirements. No assumption that all measures require the same form or mathematical complexity. **Working protocol:** one question at a time, starting with which measure is operationally defined first.

- **2026-11-30 (v27)** — **C.1 structurally closed.** Risk–Measure Mapping complete: Collision Avoidance Capability → Collision (Rollover limited secondary); Slope angle → Excessive slope; Stability margin → Rollover; LRI → Localization-loss; Mission resource margin → Mission-related safety failure. `Sigma_trv` remains outside the mapping as a potential modifier. **Binding terminology:** coverage is **Preliminary Measure Coverage** — each risk has a measure serving its evaluation, but the measures do **not** capture all dimensions and do **not** establish safety-condition satisfaction. Partial-coverage cases explicitly recorded: LRI partial by nature; Mission resource margin requires more precise quantitative definition; Collision Avoidance Capability does not cover all rollover mechanisms. **No formal 15-pair examination required**; direct relations already recorded are preserved; any additional relation emerging in C.8 requires specific physical justification, not automatic reopening of C.1. **Open after closure:** operational and quantitative definitions, Hard/Soft classification, equations and thresholds, aggregation and non-compensation mechanisms, `Sigma_trv` modifier entry, coverage-sufficiency verification at quantitative evaluation. Structural closure is **not** an implementation or simulation authorization.

- **2026-11-30 (v26)** — C.1 measure–risk mapping for **Mission resource margin** recorded: **Mission-related safety failure primary only**; Collision, Rollover, Excessive slope, Localization-loss — not included. **Binding refinement of the definition:** the current formulation ("difference between available resources and required resources for safe return") is a **preliminary conceptual formulation**, not a complete general definition. **Nature:** operational, not a direct physical measure — this does not diminish its legitimacy within `R_safe`. **Three-way distinction fixed:** Resource availability / Resource requirement / Mission resource margin. A single aggregate margin is not assumed to represent all resources without loss of information. **Resources scope deferred to C.8 with binding constraint:** Energy is a **direct candidate**; Time enters **only if** depletion threatens safe return or a necessary recovery function; Communication is **not automatically included** (loss must be shown to actually threaten safety); Thermal is **not automatically included** (must be tied to threatening a vital function or ability to reach a safe state). Relations recorded as **contextual, not measurement relations** with LRI and Collision Avoidance Capability. Operational definitions, full resource list, quantitative formulation, and Hard/Soft classification remain open.

- **2026-11-30 (v25)** — C.1 measure–risk mapping for **LRI** recorded: **Localization-loss primary** (serving its evaluation through operational indicators); **Collision, Rollover, Excessive slope, Mission-related — not included**. **General principle fixed (binding):** indirect causal contribution is not a measurement relation; three levels preserved — **risk causation** (Localization-loss may contribute to other risks), **risk measurement** (LRI measures operational evidence about localization reliability), **risk evaluation** (evaluation determines whether degradation led to another risk). **Clarification on LRI:** the statement "primary measure for Localization-loss" is **not** a claim of reliable detection; LRI serves the evaluation through available operational indicators, coverage is **partial**, it does **not** establish actual position correctness, does **not** prevent Overconfidence, and does **not** become a measure of other risks through causal relation. **Additional constraint:** reduced indicator reliability may be a warning signal calling for more conservative evaluation, but does not by itself establish Collision or Rollover risk; consumption of such signals in safety decisions remains for later stages. The operational definition of Localization-loss, its acceptance conditions, and LRI's Hard/Soft classification remain open.

- **2026-11-30 (v24)** — C.1 measure–risk mapping for **Stability margin** recorded: **Rollover primary only**; Excessive slope, Collision, Localization-loss, Mission-related — not included. **Binding refinement of the definition:** the current definition ("difference between current tilt angle and critical overturning angle") is treated as a **preliminary conceptual definition**, **not** a general definition of stability margin — so treated, it would be an over-simplification. Stability margin represents the rover's physical stability margin relative to loss-of-stability/overturning thresholds, accounting for pose and heading, center of mass and mass distribution, support-point and contact geometry, and terrain surface and contact conditions. **Slope angle is a potential input, not a complete definition.** The critical overturning angle is **not assumed fixed or independent** of rover state and terrain conditions. No calculation equation or mechanical model is fixed now; deferred to the quantitative-definition stage. Recorded relations: with `Slope angle` — potential one-way physical dependency; with `Collision Avoidance Capability` — different aspects of Rollover, no known derivation, no substitution. Next measure in the mapping sequence.

- **2026-11-30 (v23)** — C.1 measure–risk mapping for **Slope angle** recorded: **Excessive slope primary only**; **Rollover not included** (the causal relation between slope and rollover does not make the measure a rollover measure); **Collision, Localization-loss, Mission-related — no relation**. Two binding clarifications: (i) with **`Stability margin`**, slope angle is a **potential physical input** to its computation, not derived from it, not a substitute, and does not by itself establish stability — a **one-way physical dependency in potential computation**, not a derivation relation; (ii) with **`T_hat`**, a **shared data source** does not make slope angle derived from `T_hat` — the distinction between shared data source and mathematical relation is preserved. **Recorded gaps:** slip (friction/surface properties) and getting stuck (rover geometry/adaptation) remain unresolved, no new measure added, neither assumed to become an independent measure. Next measure in the mapping sequence.

- **2026-11-30 (v22)** — C.1 measure–risk mapping for **Collision Avoidance Capability** recorded. **Binding distinction applied:** collision avoidance (avoiding collision with an obstacle) is distinct from hazard avoidance (choosing a path that avoids a hazard area); the two are not the same function. Mapping result: **Collision primary**; **Rollover secondary, limited** (only where edge/obstacle collision is a physically plausible mechanism); **Excessive slope not included at this stage** — avoiding a steep slope is a path choice, not collision-avoidance capability per se; **Localization-loss no relation**; **Mission-related safety failure no direct relation** (indirect relation to mission completion is not converted into a measurement relation). Relation to **Stability margin** recorded without asserting absolute physical independence: only the absence of a known direct derivation relation in the current definitions. The question of whether a separate **Hazard avoidance** measure is needed remains open and is not resolved here. Next measure in the mapping sequence.

- **2026-11-30 (v21)** — C.1 procedural decision: measure–risk mapping adopted (option ب), with a **binding constraint** separating **Risk–Measure Mapping** (which measure serves which risk; coverage of the risk's necessary aspects) from **Measure–Measure Relationship** (independence, interrelation, derivation) — the second recorded when it emerges, without formal 15-pair comparisons. **Six examination fields** fixed per measure: primary risk, secondary risks, coverage, gaps, relationship, independence. Two binding constraints recorded: (i) two measures serving the same risk does **not** imply overlap or substitutability — `Slope angle` and `Stability margin` illustrate the case; each must be examined for whether it captures a physically different aspect; (ii) secondary-risk inclusion requires **physical justification**, not merely statistical or spatial correlation. Examination begins with **Collision Avoidance Capability**.

- **2026-11-30 (v20)** — C.1 Candidate 7 resolved: `Sigma_trv` adopted **conceptually as a potential Uncertainty Modifier** of other safety measures — **not** as an independent measure in `R_safe`, not as an independent risk. Review B separation preserved (`T_hat` / `Sigma_trv` / physical risk remain distinct). Illustrative relations recorded as examination candidates, not blanket adoption. Influence mechanism (discounting / uncertainty propagation / weighting) **none adopted now**; **weighting rejected at this stage** due to conflict with س١ non-compensation. Seven binding constraints recorded, including: no assumption that `Sigma_trv` affects all measures; every relation must be physically justified; no compensatory influence concealing a critical violation; `T_GT` confined to evaluation. Mechanism details deferred to C.8. C.1 candidate screening is now complete: six conceptual measures plus `Sigma_trv` as potential modifier. Next: inter-measure relation examination.

- **2026-11-30 (v19)** — C.1 Candidate 4 resolved: **Localization Reliability Indicators (LRI)** adopted as a multi-component operational measure, functionally combining (ج) multi-component measure with (د) independent verification mechanism. Naming is binding: LRI describes available operational evidence about localization reliability; it does **not** assert actual position correctness and does **not** by itself establish Localization-loss. Five conceptual components adopted — `Sigma_hat_loc`, observation consistency, observation quality, matching quality (conditional on availability), update continuity — as **functional indicators realizable by different means**, not sensor requirements. Separation fixed: operational path (LRI) vs verification/evaluation path (`e(t)`); no flow from `e(t)` into LRI or operational decisions; **Overconfidence must remain detectable** and must not be "corrected" by injecting `e(t)`. Conceptual-level adoption only; numerical definitions, data sources, normalization, aggregation, absence-handling, acceptance conditions, thresholds, and Overconfidence tests deferred to C.8. Definition of Localization-loss, its acceptance conditions, LRI's level assignment (`R_safe_motion` / `R_safe_path` / both), and Hard/Soft classification remain open. Next pending candidate: Traversability uncertainty.

- **2026-11-30 (v18)** — C.1 Candidate 1 resolved: **Collision Avoidance Capability** (renamed from "Safe distance") adopted as a measure concept — the rover's ability to avoid collision in its current motion and environmental state, not geometric distance alone. Four components adopted as **examination elements, not independent measures**: obstacle distance, current velocity, stopping distance, maneuverability. **Component dependence is recorded** (stopping distance derived from velocity/braking; maneuverability depends on constraints and environment) rather than treated as four independent measures. **Compensatory aggregation rejected** (weighted sum would let distance compensate for inability to stop); **AND logic not fixed now** pending determination of independent vs derived inputs. **Four-way distinction fixed**: Inputs / Derived quantities / Safety assessment / Acceptance conditions. Measure associated primarily with `R_safe_motion`; path-level inclusion not automatic. **Hard/Soft classification remains open**. Braking model, stopping-distance computation, maneuver set, unobserved/moving obstacle handling, thresholds, equations, and final form (single composite vs several independent conditions) are deferred to C.8. Next pending candidate: Localization uncertainty.

- **2026-11-30 (v17)** — C.1 candidate screening (preliminary). **Adopted provisionally:** Slope angle (for Excessive slope only, not automatically for Rollover), Stability margin (independent Rollover measure, precise definition pending), Mission resource margin (for inability to return safely, resource estimation pending). **Rejected:** Localization error `e(t)` as an operational measure (Review B separation). **Additional examination required:** Safe distance (geometric vs stopping distance vs avoidance capability), Localization uncertainty (`Sigma_hat_loc` does not by itself establish Localization-loss; believed-covariance status does not imply Soft-penalty classification; separation of operational measure vs verification mechanism required), Traversability uncertainty (`Sigma_trv` is estimation-quality information; inclusion not automatic, exclusion not automatic). Three binding clarifications recorded on Safe distance, Localization uncertainty, and `Sigma_trv`. Next: focused examination of Safe distance as the first pending candidate.

- **2026-11-30 (v16)** — C.1 procedural decision recorded: the `R_safe` family is built according to three patterns — risk-specific measures, multiple measures per risk, and shared measures — with the **binding constraint that shared measures are not presupposed**; sharing is permitted only when a clear physical justification is established, and risk-specific measures are preserved where the nature of the risk requires it. A **six-field classification record** is required for every proposed measure (identity, risk association, safety level, classification, physical justification, relationships). Hard/Soft classification follows the nature of the risk (per س٣), not computational ease or result improvement. A shared measure does **not** imply merging the two risks nor that satisfying one risk's acceptance condition establishes the other. This decision adopts (د) as the **rule for building** the list; it does **not** adopt any specific measure. Thresholds, equations, and aggregation remain for C.8.

- **2026-11-30 (v15)** — C.7 **structurally closed**. Boundary examination of the five fundamental risks is complete; the five risks remain distinct with the causal relations from v13–v14; no further pairwise examinations at this stage. The deferral of acceptance conditions is recorded as a **methodological ordering**, not a claim that they cannot be defined conceptually before C.1 — the ordering prevents fixing conditions that are not measurable or not consistent with final measures. **Five binding constraints transferred to C.1:** (i) not one measure per risk — the family structure permits multiple measures per risk and shared measures across risks where physically justified; (ii) the four-way distinction (risk / source or mechanism / consequence / measure) must be preserved; (iii) classification by risk nature (per س٣); (iv) no premature thresholds (C.8); (v) no reopening of C.7 risk definitions — derivation only, with unresolvable dependencies recorded as deferred. C.1 is now the next open item.

- **2026-11-30 (v14)** — C.7 boundary examination (Localization-loss ↔ other risks) resolved: Localization-loss is an **independent risk category**, a **potential causal contributor** to Collision / Rollover / Excessive slope / Mission-related safety failure, and **not a necessary precondition** for any of them. Four causal relations recorded as possible and non-necessary, revisable in C.8 without silent change to the adopted definitions. **Review B constraint fixed (binding):** the distinction between `e(t)` (evaluation only) and `Sigma_hat_loc(t)` (operational) is preserved; elevated `Sigma_hat_loc` does not by itself establish actual Localization-loss; low `Sigma_hat_loc` does not by itself establish sound localization; the definition and testing must allow Overconfidence cases to be detected. The precise operational definition, acceptance conditions, Overconfidence detection, equations, thresholds, and empirical verification remain open. Boundary examination of the five fundamental risks is now complete except for confirming the Collision / Rollover / Excessive slope / Mission-related set retains distinct definitions, which the prior resolutions already establish.

- **2026-11-30 (v13)** — C.7 boundary examination (Excessive slope ↔ Rollover) resolved: the two are **distinct categories** with a **possible but non-deterministic** causal relation. Excessive slope may contribute to rollover under specific conditions but does not necessarily cause it; rollover may occur without excessive slope. The relation is neither equivalence nor one-way dependence. Reference formulation recorded; six binding constraints fixed, including: no merger of the two; Excessive slope is not a mere mechanism for Rollover; neither risk is assumed to require the other; acceptance conditions and metrics are not merged automatically. The Localization-loss ↔ other-risks overlap remains as the next open boundary examination within C.7.

- **2026-11-30 (v12)** — C.7 initial fundamental-risk list recorded: five categories included — Collision, Rollover, Excessive slope, Localization-loss, Mission-related safety failure. Mission-related safety failure is **restricted** to cases actually threatening safety (resource depletion preventing safe return, loss of recovery capability, vital-function failure leading to an unsafe state); non-achievement of scientific objectives and mission delay are **not** safety-related failures by themselves. Four candidates deferred — Thermal, Power-loss, Communication-loss, Dust/contamination — explicitly **not excluded** due to measurement difficulty, but recorded as candidates whose status as direct risk vs source/mechanism remains to be examined. A **three-way distinction** is fixed (risk category / risk source or mechanism / consequence), with power loss as the illustrative case whose classification is not pre-fixed. Independence of the five risks is not assumed; no mapping to S0–S5. Boundary examination of the five risks, especially the Excessive slope ↔ Rollover overlap and the Localization-loss ↔ other-risks overlap, is recorded as the next open work within C.7.

- **2026-11-30 (v11)** — C.7 procedural decision recorded: the risk-category list is built **from fundamental risks** (basic threats to safe autonomous navigation of a lunar surface rover), independent of which experimental scenario reveals them. "Fundamental" is explicitly **not** defined by scenario coverage or current measurability. Five-step reasoning order fixed, including two binding prohibitions: do not add a risk merely because an S0–S5 scenario can generate it; do not exclude a risk merely because measurement or modeling is currently difficult (record measurement difficulty separately). No final list, acceptance conditions, Hard/Soft classification, scenario mapping, metrics, equations, or thresholds are fixed here.

- **2026-11-30 (v10)** — C.7 structural form decided: safety is defined through **explicit in-scope risk categories + corresponding safety acceptance conditions + an explicit risk-to-condition mapping**. Seven binding constraints recorded, including: every acceptance condition must be traceably justified by the risk(s) it controls; every in-scope risk must have declared treatment; existence of a risk does not imply hard-constraint status (per س٣); independence of risk categories is not assumed; no final risk list, acceptance conditions, thresholds, equations, aggregation, or L3 operational use is fixed at this stage. Example risk categories recorded as illustrative only. The substantive content of C.7 — the actual risk list, the actual acceptance conditions, and the detailed mapping — remains open work within C.7.

- **2026-11-30 (v9)** — Ordering decision recorded: **C.7 precedes C.1**. No definitive `R_safe` measure list shall be established before C.7 defines safety concepts and risk categories; C.1 then derives and classifies measures by the nature of the risks. Five-step reasoning order fixed. Four scope constraints recorded: no merger of C.1 and C.7; no bypass of C.1 (deferral only); no authorization for C.7 to fix equations, thresholds, or aggregation; no reopening of س١–س٥. C.1 and C.7 dependencies in the Open Items table updated accordingly.

- **2026-11-30 (v8)** — Consistency-review corrections applied as **interpretive clarifications**, not new design decisions. Three clarifications added: (1) س١ and س٣ are **complementary, not redundant** — س١ governs aggregation (no concealment of critical violations), س٣ governs the relation between risk classification and acceptability (no conversion of critical violations into acceptable outcomes). (2) Safe-region definition is **not** assigned to C.7 alone: components and conditions are defined across C.1–C.7, C.7 clarifies the safety definition and risk types within the overall picture, and C.8 fixes empirical verification. (3) **Aggregation** (summarizing `R_safe` measures within `R_safe`) and **penalty-use** (how a soft risk measure affects scientific evaluation of alternatives) are distinct operations; adopting one does not implicitly resolve the other. No classification, equation, threshold, or L3 decision is changed. With these clarifications, س١–س٥ are structurally closed; transition to C.1 is justified.

- **2026-11-30 (v7)** — س٥ resolved: `R_safe` is a **safety constraint**; scientific optimization occurs **only within the safe region**. Outside the safe region, selection is rejected regardless of `J_sci`. Hard constraints and soft penalties may not be merged into a single compensating weight. **Refinement (binding):** it is not assumed that all soft penalties are directly subtracted from `J_sci`; the mode of influence of each penalty requires explicit definition in Review C, and some measures may serve as selection-evaluation information without direct arithmetic deduction. Safe-region definition is assigned to C.7; empirical verification to C.8. The scientific-utility review does not redefine the safe region. All five boundary questions (س١–س٥) are now resolved at the structural level. Transition to a full consistency review of س١–س٥ precedes C.1.

- **2026-11-30 (v6)** — س٤ resolved: `R_safe` is **independent in definition, dependent in use**. Measure types, structure, thresholds, violation conditions, and the aggregation function are defined without assuming L3 implementation details; consumption of `R_safe` in decisions depends on L3 interfaces and responsibilities. Boundary refined to distinguish **defining** a safety condition from **applying** it: a threshold can be defined without knowledge of the planning algorithm, while check timing and violation behavior belong to use. Five binding constraints recorded: no ground-truth access in definition; validity independent of any particular planning algorithm; independence of definition does not imply independence of use or check timing; no L3 design authorization; unresolved dependencies recorded as deferred, not silently resolved. Transition to س٥ has not occurred.

- **2026-11-30 (v5)** — س٣ resolved: `R_safe` combines **hard constraints and soft penalties**, classified per measure by the **nature of the risk** each represents. Classification of individual measures is resolved in C.1–C.9, not deferred to a later review. Four binding constraints recorded: (i) soft penalties may not convert critical violations into acceptable outcomes; (ii) aggregation may not conceal hard-constraint violations (per س١); (iii) classification is **not** determined by level — motion measures are not assumed all hard, path measures not assumed all soft; (iv) no specific measure, threshold, or violation condition is fixed now. An additional binding constraint requires classification to be **justified by the nature of the risk**, not by computational convenience or result-suitability. Transition to س٤ has not occurred.

- **2026-11-30 (v4)** — س٢ resolved: `R_safe` is defined at **both levels, explicitly separated** — `R_safe_motion` and `R_safe_path`, each following the family-of-measures structure from س١. The relationship between the two levels is deferred to Review C; separation does **not** imply independence, derivation, or constraint. Energy and compute are explicitly excluded from `R_safe_path` scope (they belong to Review D). Path length and mission cost are not conflated with safety risk. Transition to س٣ has not occurred.

- **2026-11-30 (v3)** — س١ resolved: `R_safe` is a **family of measures**, not a single scalar. The definition of individual measures, the number of measures, their equations, thresholds, and empirical computation remain deferred to C.1–C.9. The aggregation function is to be resolved within Review C (including C.8), with a **binding non-compensation constraint**: a critical safety violation may not be offset by a lower risk on another dimension. Three-way distinction fixed — independent risk measures / non-compensable safety conditions / aggregation function. Transition to س٢ has not occurred.

- **2026-11-30 (v2)** — Documentation corrections applied after scope review: (i) A.2/A.6 inherited constraint clarified — the obligation is that `R_safe` exists as a constraint in H1 and H2, not that the form of the constraint is resolved; the form is resolved in Review C. (ii) C.4 rephrased to distinguish **path evaluation** (scoring a given path) from **path selection** (choosing among alternatives), with the B.6.5 deferral explicitly attached to selection. (iii) C.9 clarified to prohibit ground-truth use **in the operational risk-estimation path only**, with post-hoc Safety evaluation explicitly permitted to use ground truth. No decisions resolved; no re-opening of Review B; no L3 design; no implementation authorization.

- **2026-11-30 (v1)** — Review C opened. Scope defined. Boundary questions س١–س٥ recorded as required before C.1–C.9. Substantive questions C.1–C.9 recorded as pending. Inherited constraints from Review A and Review B recorded. Binding relationship to Review B closure recorded: Review C may use but may not reopen Review B decisions; any incompatibility is recorded as a dependency issue, not as grounds for silent reopening. Three-way distinction (Safety estimation / Safety constraint / Safety evaluation) fixed as a binding constraint. س٤ explicitly included among boundary questions with the note that answering it does not entail L3 design. The two Review B deferrals (B.3.5, B.6.5) explicitly assigned to C.3 and C.4 respectively. No decisions resolved; no implementation authorization issued.

---

## FORMAL CLOSURE RECORD

**Review C — Risk and Safety** is formally **CLOSED**.

- **Closure date:** 2026-11-30
- **Final recorded version:** v107
- **Total recorded versions:** 114
- **Closure authority:** Project Owner
- **Scope of closure:** Risk and Safety (`R_safe`) — definition, inputs,
  relation to `J_sci`, role in H1 and H2, and deferred items from Review B
  (B.3.5, B.6.5).

### Final disposition of items

**Accepted (final):**
- Items recorded as accepted in v1–v107 are preserved as accepted.
- No accepted item is reopened by this closure.

**Provisionally accepted:**
- Items marked as provisionally accepted remain provisional.
- Closure does not convert provisional acceptance into final adoption.

**Rejected:**
- Items recorded as rejected in v1–v107 remain rejected.

**Unsettled:**
- Any item explicitly marked as unsettled remains unsettled.
- Closure does not resolve open questions silently.

**Suspended / deferred:**
- Suspended questions and deferred decisions remain suspended/deferred.
- Their disposition is unchanged by this closure.

### Non-implications of closure

This closure:

- does **not** mean that every conceptual question in Review C has been
  resolved;
- does **not** authorize new experiments or implementation;
- does **not** authorize transition to Representation or Measurement;
- does **not** change the status of Reviews A, B, D, E, or F;
- does **not** fabricate any version beyond v107.

### Preservation

All historical entries, versions v1–v107, all change log records, all
accepted/rejected/provisional/suspended items, and all classificatory
categories defined within Review C are preserved unchanged.

This closure record is an addition to the existing document. No
historical content has been deleted or rewritten.
