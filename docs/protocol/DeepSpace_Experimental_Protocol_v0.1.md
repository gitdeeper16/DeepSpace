Prepare the complete research protocol document:

"DeepSpace_Experimental_Protocol_v0.1.md"

Follow the approved research decisions strictly.

1. Research identity

- Project: DeepSpace.
- Experimental domain: Lunar Surface Rover.
- Core contribution: Resource-Aware Mission Replanning incorporating Visual Localization Uncertainty.

2. Uncertainty strategy

- v0.1: Controlled, parameterized probabilistic uncertainty injection.
- v0.2: Integration of real Visual-Inertial Odometry.
- Do not implement SLAM or VIO in v0.1.
- Explicitly distinguish localization uncertainty from terrain traversability uncertainty.

3. Document sections

Include all ten sections:

1. Experimental Environment Specification.
2. Rover and Sensor Configuration.
3. Localization Uncertainty Model.
4. Scientific Objective Model.
5. Resource Budget Model.
6. Fault and Environmental Scenario Matrix.
7. Baseline Implementations (B0–B3).
8. Performance Metrics.
9. Statistical Analysis Plan.
10. Reproducibility and Falsification Criteria.

4. Additional methodological requirements

- Define mathematical variables and objective functions.
- Specify uncertainty calibration and consistency checks.
- Prevent Ground Truth leakage into the planner.
- Define fair and identical resource budgets across baselines.
- Define experimental controls and ablation conditions.
- Distinguish primary and secondary outcome measures.
- Specify statistical tests, effect sizes, confidence intervals, and multiple-comparison correction.
- Resolve the statistical treatment of paired seeds and repeated trials.
- Define falsification criteria before experimentation.

5. Strict boundaries

- Documentation only.
- No source-code implementation.
- No simulation execution.
- No Git commits or pushes.
- No claims that the research gap is conclusively established.
- Mark unresolved design decisions explicitly rather than silently assuming values.

Deliver the complete Markdown document and report its status as DRAFT v0.1, pending independent methodological review.