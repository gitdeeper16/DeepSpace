Write the complete original research paper for the DeepSpace project in English only.

Working title:

DeepSpace: A Resource-Aware Framework for Coupled Visual Navigation and Autonomous Replanning in GPS-Denied Environments

1. Primary Objective

Produce a complete, coherent, academically structured research paper based on the original DeepSpace research concept and the methodological decisions established throughout the project.

This must be a full research manuscript, not an outline, summary, proposal sketch, or revised experimental protocol.

Write in formal academic English throughout. Do not include Arabic text.

2. Research Identity and Scope

- Research type: Experimental research.
- Application domain: Lunar Surface Rover.
- Operational context: GPS-denied lunar environments.
- Core research problem: Coupling visual localization uncertainty with scientific target selection and autonomous replanning under explicit energy and computational resource constraints.
- The paper must present the research as an experimentally testable framework.
- Do not claim that experiments, simulations, or empirical validations have already been conducted.
- Do not invent experimental results or claim demonstrated improvements.

3. Methodological Architecture

Preserve the four established baselines:

- B0: Static mission plan without autonomous replanning.
- B1: Interactive replanning without explicit use of estimated localization uncertainty in scientific objective evaluation.
- B2: Interactive replanning explicitly incorporating estimated localization uncertainty, without resource-budget gating or scheduling.
- B3: The same underlying planner, utility function, and risk evaluation mechanisms as B2, with resource-aware gating and scheduling.

The distinction between B2 and B3 must remain strictly controlled:

- Same underlying planning engine.
- Same scientific utility function.
- Same risk evaluation mechanism.
- Same localization uncertainty information.
- B2 does not impose budget-based restrictions on replanning; it records actual resource consumption and overruns.
- B3 uses energy and computational budgets to govern the timing of replanning through gating and scheduling.
- Do not introduce B2′, B1′, or B4.
- Do not silently change the architecture or introduce additional baselines.

4. Localization Uncertainty and Information Separation

Maintain the strict separation between:

- "s_GT(t)": Ground-truth state, accessible only to the evaluator.
- "s_hat(t)": Estimated state available to the operational system.
- "e(t)": Actual localization error, for evaluation and diagnosis only.
- "Sigma_hat_loc(t)": Estimated localization uncertainty.
- "Sigma_trv(t)": Terrain traversability uncertainty.

Do not merge localization uncertainty and terrain uncertainty.

Ground truth must never leak into operational planning decisions.

Preserve the established degradation dimensions, including uncertainty magnitude, degradation rate, temporal persistence, and temporal change characteristics.

Discuss calibration states, including calibrated, overconfident, and underconfident estimation.

5. Scientific Utility and Safety

Preserve the separation between scientific utility and safety.

Scientific objectives must be evaluated through actual mission achievement, including geographic access, safe access, execution of the scientific activity, and acquisition of valid scientific data.

Retain the outcome categories:

- Completed
- Partially Completed
- Failed
- Inaccessible

Partial credit must correspond to an objectively completed component of the scientific activity, not mere proximity to a target.

Do not allow scientific utility to compensate for safety violations.

6. Resource Accounting

Maintain two independent resource budgets:

- "B_pwr_rem(t)": Remaining energy budget.
- "B_cmp_rem(t)": Remaining computational budget.

Account for the six established resource-consumption sources:

1. Rover mobility.
2. Sensing.
3. Localization and uncertainty estimation.
4. Risk evaluation.
5. Planning and replanning.
6. Communication and data transmission.

Every resource expenditure must remain observable, attributable, and auditable.

Do not invent a final "J_norm" formula. Mark it "[TBD]" if it is discussed.

7. Hypotheses and Statistical Methodology

Preserve the established primary comparisons:

- H1: B2 versus B1.
- H0: The statistical null hypothesis associated with the B2–B1 comparison.
- H2: B3 versus B2.
- Secondary end-to-end comparison: B3 versus B0.

H1 must examine whether explicit incorporation of localization uncertainty improves scientific utility without violating safety constraints.

H2 must examine whether resource-aware gating and scheduling improve energy and computational efficiency while maintaining scientific utility and safety within pre-specified non-degradation margins.

Do not redefine H2 as a simple utility-per-resource ratio. Do not introduce an unapproved normalized utility metric.

Preserve the distinction between:

- Failure to reject a null hypothesis.
- Evidence of practical equivalence.
- Falsification under pre-specified experimental conditions.
- Inconclusive findings.

Include the established paired-comparison statistical framework, confidence intervals, effect sizes, multiple-comparison control, and falsification criteria.

Any unresolved statistical parameters must be explicitly marked "[TBD]".

8. Experimental Scenarios

Include the six established scenarios:

- S0-Nominal
- S1-GradualDrift
- S2-StepSpike
- S3-Miscalibrated
- S4-TightBudget
- S5-SevereStress

Do not invent numerical scenario parameters.

For S5, preserve explicit attribution of failures and performance degradation to localization, calibration, terrain, resources, or identifiable interactions between them.

9. Explicit TBD Policy

All unresolved design decisions must be visibly marked "[TBD]".

This includes, where applicable:

- Simulation engine and software versions.
- Terrain dataset and spatial resolution.
- Rover kinematic and dynamic parameters.
- Localization error distributions and numerical parameters.
- Scientific objective count, values, and mission horizon.
- Final utility and risk functions.
- Resource units and consumption coefficients.
- B3 gating and scheduling parameters.
- Numerical scenario configurations.
- Number of seeds and repetitions.
- Power analysis and minimum practically important effects.
- Statistical thresholds and detailed test settings.
- Reproducibility and configuration details.

Do not convert an unresolved parameter into an apparently finalized design decision.

10. Document Status

The output must be identified as:

DeepSpace — Complete Research Manuscript — Working Draft v0.1

It is not an officially frozen manuscript and does not authorize implementation or simulation.

Clearly distinguish established methodological decisions from unresolved experimental specifications.

11. Required Paper Structure

Write the complete paper using a conventional academic structure:

1. Title
2. Abstract
3. Keywords
4. Introduction
5. Background and Related Work
6. Research Problem and Formal Definitions
7. Proposed DeepSpace Architecture
8. Baseline Systems and Controlled Comparisons
9. Scientific Utility and Safety Constraints
10. Resource Accounting and Resource-Aware Replanning
11. Experimental Design and Scenarios
12. Hypotheses and Statistical Analysis
13. Ablation Studies
14. Falsification Conditions and Interpretation Framework
15. Reproducibility and Experimental Traceability
16. Limitations
17. Discussion
18. Conclusion
19. References

You may refine section titles and organization when academically necessary, but do not omit any substantive methodological element.

12. References

Use real, verifiable academic and institutional references relevant to:

- Visual localization and visual odometry.
- Visual-inertial estimation and uncertainty calibration.
- Autonomous rover navigation.
- Risk-aware planning.
- Resource-constrained autonomous systems.
- Scientific target selection.
- Experimental design and statistical inference.
- NASA systems engineering and autonomous mission assurance.

Never invent authors, titles, publication venues, DOIs, or bibliographic details.

If a reference cannot be verified, do not present it as a verified citation.

13. Writing Requirements

- Write the entire manuscript in English only.
- Use consistent scientific terminology and mathematical notation.
- Define every symbol at first use.
- Ensure that equations, hypotheses, baselines, and experimental comparisons are mutually consistent.
- Avoid promotional language and unsupported novelty claims.
- Do not present expected outcomes as actual findings.
- Do not add implementation instructions or code.
- Do not modify previously accepted methodological decisions without explicitly identifying a contradiction.

Final instruction: Deliver the complete research paper as one continuous, publication-style Markdown document. Do not stop at an outline, and do not ask for additional authorization before writing. Where information is unresolved, preserve it explicitly as "[TBD]" rather than filling the gap with invented assumptions.