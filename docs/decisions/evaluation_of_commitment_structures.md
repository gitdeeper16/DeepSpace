# Evaluation of Commitment Structures (B1)–(B4): Structural Analysis

**Date:** 2026-12-01
**Context:** D-1.6.7 discussions (Operational Meaning of Execution Resource)
**Status:** Preliminary analytical record. This document evaluates *structural compatibility* and *structural capacity*. It does **not** issue final judgments on *evidential sufficiency* because specific protection objectives and the required protection scope have not yet been selected. No design adoption, no implementation, no change to Review D or D-1.6.7.

## 1. Adopted Reference Framework

*   **Research Need:** Derived from RQ2 and H2.
*   **Design Commitment:** D-1.6 (Execution Resource Constraint).
*   **Potential Engineering Justification:** D-1.6.6 (protection of priority functions).
*   **Selection Criterion:** MSC (Minimum Sufficient Commitment).
*   **Tiered Justification Rule:** Functional (mandatory), Causal (claim-dependent), Experimental (when necessary).
*   **Structural Distinction Rules:**
    *   *Composite Objective (B1) vs. Supporting Condition (B3):* The dividing line is the independence of the verification criterion and the nature of the commitment, not the number of phrases in the definition. In (B1), failure of a component means failure of the whole objective. In (B3), the primary objective can be met while the structure still fails due to a failed supporting condition.
    *   *Causality Constraint:* A supporting condition in (B3) is a "required operational condition for fulfilling the commitment," not a guaranteed causal mechanism. Its necessity and relationship to the objective remain subject to justification.

## 2. Structural Evaluation of B1, B2, and B3

### (B1) Single Primary Objective
*   **Structural Capacity:** Allows a single coherent objective (which may be composite). Excludes multiple independent commitments. Verification criterion is singular (success/failure of the whole objective).
*   **Structural Burden:** Lowest (no conditions, no multiplicity).
*   **MSC Adequacy:** *Partially Supported*. Excellent in economy, but structurally risks insufficiency if the required protection scope inherently demands multiple independent commitments.

### (B2) Multiple Primary Objectives
*   **Structural Capacity:** Allows parallel, independent commitments. Excludes forcing equal objectives into a single composite objective. Verification criteria are independent for each objective.
*   **Structural Burden:** Highest (multiple burdens of proof).
*   **MSC Adequacy:** *Partially Supported*. May meet sufficiency but risks over-commitment if the required protection scope can be expressed via a single composite objective or a primary objective with conditions.
*   *Note:* Multiplicity of objectives does not automatically imply multiplicity of enforcement authorities. This is a separate issue; D-1.6 is not reopened unless multiplicity of constraints or enforcement authorities is proven.

### (B3) Primary Objective with Supporting Conditions
*   **Structural Capacity:** Allows a primary objective with operational conditions. Excludes parallel, equal primary objectives. Verification includes the objective and the fulfilment of conditions.
*   **Structural Burden:** Intermediate (requires justification of the condition-objective relationship).
*   **MSC Adequacy:** *Partially Supported*. Balances sufficiency and economy, but risks introducing unnecessary conditions if not strictly justified by the objective.

### (B4) Other Structure
*   **Decomposition:** Undefined.
*   **Assessment:** *Undetermined* across all levels.

---

## 3. Work Status
*   **No structure adopted.**
*   **No evidential sufficiency judgments issued.**
*   **Conclusion:** No structure is "better" in isolation. The choice depends entirely on the nature of the protection objective(s) and the required protection scope (to be discussed next via H1-H5).
*   **No change to Review D or D-1.6.7.**

---

## 4. Evaluation of Protection Objectives (H1)–(H5) under Tiered Justification

**Note:** This section evaluates the candidate objectives against the mandatory functional requirement and the claim-dependent causal/experimental requirements. It does not adopt any objective. Sufficiency of evidence remains subject to the required protection scope.

### (H1) Preventing CPU Monopolization
*   **Functional Justification:** *Supported*. Function: protect the CPU as a shared resource. Relationship: limit planning consumption. Relevance: prevents planning from starving other processes.
*   **Causal Justification:** *Partially Supported*. The engineering logic is sound, but no quantitative evidence in the documents proves the magnitude of the delay caused by monopolization.
*   **Experimental Justification:** *Undetermined*. Depends on whether monopolization actually occurs in the test scenarios (S0-S5).
*   **Relation to RQ2/H2:** Indirect.

### (H2) Guaranteeing Minimum Capacity for Specific Functions
*   **Functional Justification:** *Partially Supported*. Function is clear, but *which* functions and *what* minimum threshold are not defined in the documents.
*   **Causal Justification:** *Unsupported*. No documentary or engineering evidence proves that other functions require a specific minimum quota.
*   **Experimental Justification:** *Unsupported*. H2 tests computational/energy efficiency and does not inherently require hard quotas.
*   **Relation to RQ2/H2:** Indirect; requires strong definitional commitments not present in the documents.

### (H3) Guaranteeing System Response Time (Latency)
*   **Functional Justification:** *Partially Supported*. "Response" is an outcome, not an execution resource. The constraint measures execution resources.
*   **Causal Justification:** *Supported*. The causal link between CPU consumption and delayed response is known.
*   **Experimental Justification:** *Undetermined*. Depends on whether latency bounds are part of safety criteria in the experiments.
*   **Relation to RQ2/H2:** Indirect; closer to a secondary effect of (H1) than an independent objective.

### (H4) Protecting the Overall Mission Capability
*   **Functional Justification:** *Partially Supported*. Requires defining "overall mission" and "required capability."
*   **Causal Justification:** *Partially Supported*. Logical, but not empirically proven.
*   **Experimental Justification:** *Undetermined*. H2 focuses on efficiency, not mission endurance.
*   **Relation to RQ2/H2:** Indirect; requires strong commitments.

### (H5) Other Objective
*   **Assessment:** *Undetermined* until defined.

### Summary of Objective Evaluation
1. No objective is fully "Supported" across all levels.
2. **(H1)** is the closest to being supported functionally and causally, but requires experimental justification.
3. **(H2)** and **(H4)** demand strong definitional commitments not present in the documents.
4. **(H3)** conflates the resource (CPU) with the outcome (latency).

**Status:** No objective adopted. No structure chosen. No change to Review D or D-1.6.7.

---

## 5. Synthesis: Mapping (H1) to Structures (B1)-(B3)

**Context:** (H1) is the closest candidate to full functional and causal support. This section analyzes which structure (B1, B2, or B3) can best accommodate (H1) to meet the experimental requirements of H2, without adopting the objective or the structure.

### 1. (H1) with (B1) - Single Primary Objective
*   **Compatibility:** High. (H1) can be formulated as a single coherent objective: "Prevent CPU monopolization to ensure other functions are not starved."
*   **Structural Burden:** Lowest. Requires no additional conditions.
*   **Limitation:** (H1) as a single objective may not be sufficient to test H2 (comparing B3 vs B2). If the experimental difference relies solely on "preventing monopolization," the effect on computational efficiency may not be pronounced enough.

### 2. (H1) with (B3) - Primary Objective with Supporting Conditions
*   **Compatibility:** Medium to High. (H1) serves as the primary objective, with supporting conditions like: "Planning must remain capable of operating in critical scenarios (S4, S5)."
*   **Structural Burden:** Medium. Requires proving the relationship between the condition (critical scenarios) and the objective (preventing monopolization).
*   **Limitation:** May be excessive if the supporting conditions are not strictly necessary for testing H2.

### 3. (H1) with (B2) - Multiple Primary Objectives
*   **Compatibility:** Low. To make (H1) a parallel objective, a second justified objective (like H3 or H4) is required. However, prior analysis showed H3 and H4 suffer from a lack of functional or causal justification.
*   **Structural Burden:** Highest. Requires justifying two independent objectives.
*   **Limitation:** (B2) is not justified unless there are two equally important objectives, which has not been established.

### Synthesis Conclusion
1.  **(H1) is the strongest candidate for adoption.**
2.  **(B1)** is the most structurally economical fit, but may fail experimentally if it lacks supporting conditions.
3.  **(B3)** may become necessary if experimental justification reveals that (H1) alone is insufficient for H2 and requires supporting conditions.
4.  **(B2)** is currently unjustified due to the absence of a second, equally strong objective.

**Status:** No objective adopted. No structure chosen. No change to Review D or D-1.6.7.

---

## 6. Operational Mechanism Analysis for (H1)

**Context:** With (H1) identified as the strongest candidate, this section evaluates how to translate "preventing CPU monopolization" into an operational decision (execute / defer / reject) within B3. No mechanism is chosen; the analysis is preliminary.

### Candidate Mechanisms

1.  **Rate-Limiting / Throttling:**
    *   *How it works:* B3 sets a maximum ceiling for planning consumption (e.g., no single planning operation can exceed X% of the CPU in a given time window).
    *   *Relation to (H1):* Directly prevents monopolization.
    *   *Potential Measure:* CPU Share/Capacity (consumption ratio over a time window).
    *   *Challenge:* Requires defining the time window and the maximum ceiling.

2.  **Priority-Based Scheduling:**
    *   *How it works:* B3 prioritizes other operations (navigation, sensing) over planning. If the CPU is busy, planning is deferred until capacity is available.
    *   *Relation to (H1):* Indirectly prevents monopolization (planning does not run when other functions need the CPU).
    *   *Potential Measure:* Queue state or CPU utilization ratio.
    *   *Challenge:* Requires defining "other functions" and "busy state." May bleed into (H2) territory.

3.  **Proactive Deferral:**
    *   *How it works:* B3 defers planning preemptively (before it starts) if the budget (`B_cmp_rem`) is low, based on predicted cost.
    *   *Relation to (H1):* Preemptively prevents monopolization.
    *   *Potential Measure:* Predicted cost vs. remaining budget.
    *   *Challenge:* Requires a predictive model for planning cost (currently non-existent).

### Preliminary Assessment (MSC & Justification)
*   **Rate-Limiting:** Closest to direct implementation of (H1), but requires defining a ceiling and time window (operational commitments needing engineering and experimental justification).
*   **Priority-Based:** Most complex; requires scheduling infrastructure and priorities, potentially exceeding (H1) scope into (H2).
*   **Proactive Deferral:** Closest to the "remaining budget" concept, but requires a predictive model not currently available.

### Conclusion
No mechanism can be chosen until:
1.  The type of measure (CPU Share vs. Time) is resolved (each mechanism favors a different measure).
2.  The final nature of (H1) is settled (is it a single objective in B1, or a primary objective with supporting conditions in B3?).

**Status:** No mechanism adopted. No structure or objective chosen. No change to Review D or D-1.6.7.

---

## 7. Compatibility Analysis: Measure (Share vs. Time) & Rate-Limiting Mechanism

**Context:** Given that (H1) and Rate-Limiting are the strongest candidates, this section evaluates which measure (CPU Share or CPU Time) best supports this mechanism without introducing unjustified commitments.

### 1. CPU Share/Capacity with Rate-Limiting
*   **How it works:** B3 restricts planning from consuming more than X% of available CPU capacity within a specific time window (T).
*   **Compatibility:**
    *   *Excellent.* The concept of "Share" naturally maps to "preventing monopolization" (if planning consumes 100%, it monopolizes).
    *   *Aligns with D-1.6.6:* Describes protection as "preserving processing availability to other functions." Share is the direct measure of processor availability.
    *   *Aligns with D-1.6.7:* Preferred candidate.
*   **Challenges:** Requires defining "Reference Capacity" and "Interval."

### 2. CPU Time with Rate-Limiting
*   **How it works:** B3 restricts planning from consuming more than X seconds of CPU time within a time window (T).
*   **Compatibility:**
    *   *Partial.* Time measures "absolute quantity," not "proportion." A slow or fast processor changes the meaning of "X seconds."
    *   *Partially misaligned with D-1.6.6:* Time does not directly express "availability to other functions," but rather "time consumed by planning."
*   **Challenges:** Requires knowing processor speed (which may vary or be unknown in a simulation environment).

### Conclusion
1.  **CPU Share/Capacity is structurally more compatible with Rate-Limiting and (H1)**, as it directly measures monopolization (proportion).
2.  **CPU Time measures "quantity" not "monopolization,"** making it less compatible with (H1)'s goal of preventing boundary crossing.
3.  **This does not constitute a final adoption of CPU Share**, but indicates it is the most aligned option if (H1) and Rate-Limiting are adopted.

**Status:** No measure adopted. No mechanism, structure, or objective chosen. No change to Review D or D-1.6.7.

---

## 8. Experimental Feasibility: Rate-Limiting + CPU Share

**Context:** This section evaluates whether the combination of Rate-Limiting and CPU Share can be rigorously tested within the current experimental design (Figure 10, Review E). No mechanism or measure is adopted.

### 1. Experimental Design Requirements
*   **Seed as Unit of Comparison:** The measure must be recordable at the seed level.
*   **Pairing:** The measure must be consistent across systems (B0-B3) for the same seed.
*   **Isolation:** The measure must isolate the effect of B3 (L4 Gating) from B2.

### 2. Evaluation of CPU Share in Simulation
*   **Recordability:** Depends on the simulation environment (A3 TBD). If the simulation supports multiprocessing or CPU time simulation, recording Share is feasible. If single-threaded, it may be difficult.
*   **Seed-level Aggregation:** Share (e.g., average over measurement windows, or max) can be aggregated per run and compared across seeds.
*   **Isolation B2 vs. B3:** If B2 records Share (without gating) and B3 records Share (with gating), the difference is attributable to gating.

### 3. Evaluation of Rate-Limiting in Simulation
*   **Executability:** Requires defining a ceiling (X%) and window (T). If the simulation supports real-time resource monitoring, Rate-Limiting is executable. If batch mode, it may be difficult.
*   **Impact on H2:** Rate-Limiting may alter the mission trajectory and affect Scientific Utility. This must be part of H2 testing (efficiency without degradation).

### 4. Potential Obstacles
*   **Lack of Processor Model:** If A3 does not define processor speed or cores, Share may be relative and non-comparable across environments.
*   **Instantaneous Recording:** Share is an instantaneous (or windowed) measure. If simulation only records end-of-run results, Share cannot be accurately calculated.
*   **Interaction with B_pwr_rem:** Figure 8 shows B3 evaluates B_pwr and B_cmp together. If Rate-Limiting affects energy consumption, the measure must be separable.

### Conclusion
1.  **CPU Share + Rate-Limiting is experimentally feasible in principle**, but depends critically on the simulation environment (A3 TBD).
2.  **The main obstacle is the absence of simulation specifications** (processor speed, multi-threading support, resource recording mechanism).
3.  **If A3 does not support CPU Share recording**, CPU Time may be a more feasible alternative (though less aligned with (H1)).
4.  **Before adopting Rate-Limiting + CPU Share**, it must be confirmed that A3 supports this level of monitoring, or the mechanism must be adapted to A3 capabilities.

**Status:** No mechanism or measure adopted. No structure or objective chosen. No change to Review D or D-1.6.7.

---

## 9. Experimental Environment Constraint (A3 TBD)

**Context:** Verification of the simulation environment specifications (A1, A2, A3) in `docs/experimental_design/Group_A/`.

### Findings
*   **A1_Environment_Requirements.md:** [TBD]
*   **A2_Rover_State_Model.md:** [TBD]
*   **A3_Simulation_Engine_Selection.md:** [TBD — Review E]
*   **Content:** No technical specifications, processor models, threading capabilities, or resource recording mechanisms are defined.

### Implication for the Analysis
1.  The experimental feasibility of **CPU Share** (Section 8) cannot be confirmed until A3 is resolved.
2.  The alternative of **CPU Time** cannot be definitively adopted either, as it also depends on the simulation engine's capabilities (e.g., clock resolution, batch vs. real-time).
3.  **The choice between mechanisms (Rate-Limiting vs. Others) and measures (Share vs. Time) is structurally constrained by Review E (A3).**

### Conclusion
*   The structural analysis (Sections 2-7) remains valid as it relied on documentary and logical constraints.
*   The experimental analysis (Section 8) cannot proceed to adoption until A3 is defined.
*   **No measure or mechanism adopted.**
*   **No structure or objective chosen.**
*   **No change to Review D or D-1.6.7.**

**Next Step Dependency:** Resolution of A3 (Simulation Engine Selection) in Review E is a prerequisite for finalizing the operational measure in D-1.6.7.
