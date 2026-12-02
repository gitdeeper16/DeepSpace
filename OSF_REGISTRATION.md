# DeepSpace v0.2.0: A Resource-Aware Framework for Coupled Visual Navigation and Autonomous Replanning in GPS-Denied Environments

---

**Registration DOI:** [10.17605/OSF.IO/6WAQK](https://doi.org/10.17605/OSF.IO/6WAQK)
**Registration Type:** OSF Preregistration
**Registry:** OSF Registries
**Date Created:** Dec 2, 2026, 12:28 AM
**Date Registered:** Dec 2, 2026, 12:28 AM
**License:** CC-By Attribution 4.0 International
**Contributor:** Samir Baladi

---

## Data / Analytic Code / Materials / Papers / Supplements

The following files were attached to this registration:

- `K3_Experimental_Record.md`
- `README.md`
- `DeepSpace_Research_Paper_WorkingDraft_v0.1.pdf`
- `PROJECT_STATUS.md`
- `INVENTORY.md`

---

## Overview

### Research questions or hypotheses

This registration (v0.2.0) specifies the research questions and hypotheses for the integrated framework that will be evaluated once Protocol v0.2 is published and the experimental phase is authorized. The K-3.x geometric record (43 experiments) is a separate descriptive record and does not itself test these hypotheses.

**Research Question (RQ):**
How can visual navigation and autonomous replanning be coupled within a resource-aware framework for lunar surface rover operation in GPS-denied environments?

The question decomposes into four interacting parts:
- Visual navigation supplies information about relative position and surroundings.
- Autonomous replanning uses available information to revise navigation decisions.
- Resource constraints limit the feasibility and timing of both processes.
- Interaction: a change in one process can alter the operating conditions of the other.

**Hypotheses (to be tested in the integrated experimental phase, not in v0.2.0):**

**H1 (B2 vs B1):** An uncertainty-aware baseline (B2) will outperform a reactive baseline blind to localization uncertainty (B1) on scientific utility, without increasing safety violations beyond a pre-specified threshold. Falsification: the observed effect does not exceed the Minimum Practically Important Effect (MPIE).

**H2 (B3 vs B2):** A baseline that is both uncertainty-aware and resource-aware (B3) will achieve a more favorable trade-off between scientific utility and resource consumption than B2 (uncertainty-aware only). B3 differs from B2 only in L4 resource gating. Falsification: the observed trade-off does not exceed the MPIE.

**End-to-end comparison (B3 vs B0):** The fully resource-aware baseline (B3) will outperform the static baseline (B0) on the combined utility–safety–resource outcome, with explicit falsification outcomes.

All numerical thresholds, the MPIE, and gating equations are marked **[TBD]** in v0.2.0 and will be fixed before execution in Protocol v0.2.

### Foreknowledge of data or evidence

**Data does not yet exist.** No part of the data that will be used for this analysis plan exists, and no part will be generated until after this plan is registered.

### Explanation of foreknowledge and managing unintended influences

Although no integrated experimental data exist yet for this analysis plan, the project does have a separate geometric experimental record (K-3.x, 43 experiments) with code and result files present in the repository. This record is explicitly not used as input to the hypotheses stated above. The following measures are taken to manage unintended influences:

1. **Separation of records:** The K-3.x geometric record is documented in `K3_Experimental_Record.md` as a descriptive record, not as evidence for H1/H2. The README and `PROJECT_STATUS.md` state explicitly that the existence of K-3.x does not authorize new work and does not constitute implementation of Review C, Section C.8 (Torque Margin).

2. **Metric distinction:** K-3.x uses Static Stability Margin, while Review C, Section C.8 specifies Torque Margin. These are documented as physically distinct quantities. Confusing them is explicitly prohibited.

3. **Anti-leakage boundary:** The framework design (Figure 2) isolates ground truth and realized error from the planner. They are available to the evaluator only.

4. **Review-driven authorization:** New implementation and simulation remain unauthorized until all six reviews (A–F) are closed, Protocol v0.2 is published, and explicit project-level authorization is issued. This prevents data-dependent decisions from being made prematurely.

5. **Pre-specified falsification:** Hypotheses H1 and H2 include explicit falsification outcomes. The Minimum Practically Important Effect (MPIE) is fixed before execution and is [TBD] in v0.2.0.

6. **Paired design:** The random seed is the primary unit of comparison. Repeated time steps within a run are not treated as independent samples. This reduces the risk of inflated effect sizes.

7. **Statistical framework:** Seed-level aggregation, paired bootstrap, permutation tests, and Holm–Bonferroni correction are pre-specified in the design (Figures 10–11), separating confirmatory from exploratory analysis.

8. **No numerical thresholds assigned in v0.2.0:** All thresholds, gating equations, and the MPIE are marked [TBD], preventing premature commitment to values that could be influenced by partial results.

The K-3.x record is treated as a separate geometric research record. Its outputs are not used to inform the hypotheses, thresholds, or analysis plan of the integrated framework.

---

## Research Design

### Study type

**Simulation study:** Using existing or synthetic data to assess performance of a model, mimic operation of an existing or proposed system, or predict possible outcomes in a controlled context. This may include demonstration of methods, many varieties of modeling, prediction of policy impacts, simulating behavior or outcomes in a population, and other designs.

### Intention for causal interpretation

**Indirect inference on causal relationship(s):** This study is intended to examine a potential causal relationship, but is not designed to isolate the specific causal effect. This work may inform causal inference indirectly or advance insight toward future estimation of a causal relationship.

### Blinding of experimental treatments

**No blinding is involved.**

### Additional blinding during research or analysis

The framework design enforces a structural separation between the evaluator and the planner (Figure 2: Anti-leakage boundary). Ground truth and realized error are available to the evaluator only and are never available to the planner. This is a structural analogue of blinding: the planner cannot access information that would allow it to "see" the true state or the realized error during operation.

Additionally, the paired comparison design (Figure 10) ensures that the random seed is the primary unit of comparison, and repeated time steps within a run are not treated as independent samples. This prevents inflation of effect sizes and reduces unintended influences from within-run correlations.

The statistical framework (Figure 11) separates confirmatory from exploratory analysis, and the Minimum Practically Important Effect (MPIE) is fixed before execution ([TBD] in v0.2.0). This prevents data-dependent adjustment of thresholds after observing results.

The K-3.x geometric record is documented as a separate descriptive record and is not used as input to the hypotheses or analysis plan of the integrated framework. This prevents unintended influence from the existing geometric experiments on the integrated analysis decisions.

### Study design

This is a simulation study evaluating a resource-aware integrated framework for coupled visual navigation and autonomous replanning in GPS-denied lunar rover operation. The design is a paired comparison across four baselines and six scenarios, with the random seed as the primary unit of comparison.

**Factors and levels:**

- **Factor 1: Baseline architecture (4 levels: B0, B1, B2, B3)**
  - B0: Static (no replanning)
  - B1: Reactive, blind to localization uncertainty (Sigma_hat_loc)
  - B2: Uncertainty-aware
  - B3: Uncertainty- and resource-aware (B2 + L4 resource gating)

- **Factor 2: Experimental scenario (6 levels: S0–S5)**
  - S0: Nominal
  - S1: Gradual drift
  - S2: Step spike
  - S3: Miscalibrated
  - S4: Tight budget
  - S5: Severe stress

- **Factor 3: Localization uncertainty degradation profile (4 dimensions)**
  - Magnitude
  - Degradation rate
  - Temporal change rate
  - Persistence duration

**Design structure:**

- **Between-condition (unpaired):** The four baselines are compared across independent simulation runs.
- **Within-seed (paired):** Each random seed produces one observation per baseline per scenario. The seed is the primary unit of comparison. Repeated time steps within a run are NOT treated as independent samples.
- **Mixed:** The scenario is a between-condition factor (each scenario is a separate experimental context), while the seed is a within-condition pairing variable.

**Counterbalancing:** The order of baseline execution within each (seed, scenario) cell is randomized to prevent order effects. The anti-leakage boundary (Figure 2) ensures that the planner cannot access ground truth or realized error, which would otherwise confound the comparison between B2 and B3.

B2 and B3 share the same planner, utility function, and risk evaluation. They differ ONLY in L4 resource gating. This is an intentional design choice to isolate the effect of resource awareness (H2) from the effect of uncertainty awareness (H1).

**Measures and outcomes:**

- Scientific utility (primary)
- Safety violations (primary, non-compensable by scientific utility — Figure 6)
- Resource consumption: energy and compute, tracked separately (Figure 7)
- Replanning frequency and timing
- Localization error metrics (evaluator-only)

All numerical thresholds, gating equations, and the MPIE are marked [TBD] in v0.2.0 and will be fixed before execution in Protocol v0.2.

The complete design is documented in the 12 conceptual figures (Figure 1–12) and will be fully specified in Protocol v0.2, which has not yet been published.

**Attached:** `K3_Experimental_Record.md`, `README.md`, `DeepSpace_Research_Paper_WorkingDraft_v0.1.pdf`, `PROJECT_STATUS.md`, `INVENTORY.md`

### Randomization

Randomization is applied at the seed level. For each (baseline × scenario) cell, a set of random seeds is generated. The number of seeds per cell is marked [TBD] in v0.2.0 and will be fixed in Protocol v0.2. The seeds are used to initialize the simulation environment, sensor noise, and uncertainty degradation profiles. The same set of seeds is used across baselines within each scenario to enable paired comparison. The order of baseline execution within each (seed, scenario) cell is randomized to prevent order effects.

No randomization of subjects is involved, as this is a simulation study. The randomization is at the level of simulation seeds, not at the level of human or biological subjects.

---

## Sampling

### Data collection procedures

This is a simulation study. No human participants, biological samples, or field data are collected. "Data collection" here refers to the generation of simulation runs.

**Population and sampling frame:**

The population is the set of all possible simulation runs of the integrated framework under the defined scenarios. The sampling frame is the set of random seeds used to initialize the simulation environment, sensor noise, and localization uncertainty degradation profiles.

**Data generation process:**

For each (baseline × scenario) cell, a set of random seeds is generated. Each seed initializes:
- The rover's initial state and operational state
- Visual sensor noise
- Localization uncertainty degradation profile (magnitude, degradation rate, temporal change rate, persistence duration)
- Environmental conditions specific to the scenario (S0–S5)

The simulation is executed for each (baseline, scenario, seed) combination. The same set of seeds is used across baselines within each scenario to enable paired comparison (within-seed pairing).

**Source and location:**

Simulation environment (to be specified in Protocol v0.2). The repository is https://github.com/gitdeeper16/DeepSpace. At v0.2.0, the `simulation/` directory is reserved and implementation is not authorized.

**Inclusion criteria:**
- GPS-denied lunar surface rover scenarios
- Visual sensing available
- Localization uncertainty present and degradable
- Resource constraints (energy, compute) enforced
- Anti-leakage boundary enforceable (ground truth isolated from planner)

**Exclusion criteria:**
- Scenarios with satellite positioning (GPS available)
- Non-lunar environments
- Scenarios where the anti-leakage boundary cannot be enforced
- Scenarios where B2 and B3 cannot share the same planner, utility function, and risk evaluation (they must differ only in L4 resource gating)

**Expected duration of data collection:**

[TBD] — To be specified in Protocol v0.2. The duration depends on the number of seeds per cell and the computational cost of each simulation run. Both are marked [TBD] in v0.2.0.

**Important note:**

At v0.2.0, no integrated simulation data exist. The simulation is not authorized until all six reviews (A–F) are closed, Protocol v0.2 is published, and explicit project-level authorization is issued. The K-3.x geometric record (43 experiments) is a separate descriptive record and is NOT used as input to this analysis plan.

### Data collection procedures — File upload

No files selected.

### Sample size

The sample size is defined at two levels:

**Level 1 (primary unit of analysis):** The random seed. Each seed produces one paired observation per baseline per scenario. The number of seeds per (baseline × scenario) cell is marked [TBD] in v0.2.0 and will be fixed in Protocol v0.2.

**Level 2 (nesting):** Time steps within a run. Repeated time steps within a run are NOT treated as independent samples. They are nested within the seed and do not contribute to the effective sample size for between-baseline comparisons.

**Planned sample sizes:**
- Number of baselines: 4 (B0, B1, B2, B3)
- Number of scenarios: 6 (S0–S5)
- Number of seeds per (baseline × scenario) cell: [TBD]
- Total number of simulation runs: 4 × 6 × [TBD] = 24 × [TBD]

**Expected same across conditions:** Yes. The same number of seeds is planned for each (baseline × scenario) cell. The same set of seeds is used across baselines within each scenario to enable paired comparison.

**Multi-level structure:** The design is mixed: scenario is a between-condition factor, while seed is a within-condition pairing variable. The effective sample size for paired comparisons is the number of seeds, not the number of time steps.

### Sample size rationale

The sample size will be determined by a power analysis to be conducted before execution and reported in Protocol v0.2. The power analysis will target the Minimum Practically Important Effect (MPIE), which is marked [TBD] in v0.2.0.

**Key considerations for the power analysis:**

1. **Paired design:** Because the same seeds are used across baselines within each scenario, the paired difference is the unit of analysis. This increases power relative to an unpaired design.

2. **Multiple comparisons:** Holm–Bonferroni correction will be applied for the confirmatory hypotheses (H1, H2, B3 vs B0). The power analysis must account for this correction.

3. **Effect size uncertainty:** The expected effect size is not yet known. Protocol v0.2 will specify a conservative estimate based on the conceptual framework and any pilot data (if available).

4. **Computational constraints:** The number of seeds is also constrained by the computational cost of each simulation run. This cost is marked [TBD] in v0.2.0.

No arbitrary constraint (time, money) is currently specified as the primary basis for sample size. The intention is to use a power analysis targeting the MPIE.

At v0.2.0, no numerical sample size is assigned. This is intentional: assigning a sample size before Protocol v0.2 would risk data-dependent decisions.

### Starting and stopping rules

**Starting rule (pilot testing vs. data collection):**

Pilot testing will be conducted after Protocol v0.2 is published and before the confirmatory experimental phase begins. The pilot phase will:
- Verify that the simulation environment is stable and reproducible
- Verify that the anti-leakage boundary is enforceable
- Verify that B2 and B3 share the same planner, utility function, and risk evaluation
- Estimate the computational cost per simulation run
- Estimate the variance of the primary outcomes to inform the power analysis

Data collection for the confirmatory phase will begin only after:
1. All six reviews (A–F) are closed
2. Protocol v0.2 is published
3. Explicit project-level authorization is issued
4. The pilot phase is completed and its results are documented
5. The final sample size is fixed based on the power analysis

**Stopping rule (termination of data collection):**

Data collection will terminate when the pre-specified number of seeds per (baseline × scenario) cell has been completed. No optional stopping is planned. If a simulation run fails (e.g., due to a runtime error), it will be re-run with the same seed, and the failure will be documented. Failures will not be used to adjust the sample size or the analysis plan.

If a pre-specified decision rule for early termination is adopted, it will be documented in Protocol v0.2. At v0.2.0, no early termination rule is specified.

**Important note:**

At v0.2.0, neither pilot testing nor data collection has begun. The simulation is not authorized. The starting and stopping rules described here are planned rules, not executed rules.

---

## Variables

### Manipulated variables

This is a simulation study with a factorial design. The manipulated variables are:

**1. Baseline architecture (4 levels, between-condition):**
- B0: Static (no replanning)
- B1: Reactive, blind to localization uncertainty (Sigma_hat_loc)
- B2: Uncertainty-aware
- B3: Uncertainty- and resource-aware (B2 + L4 resource gating)

*Note:* B2 and B3 share the same planner, utility function, and risk evaluation. They differ ONLY in L4 resource gating. This is an intentional design choice to isolate the effect of resource awareness (H2) from the effect of uncertainty awareness (H1).

**2. Experimental scenario (6 levels, between-condition):**
- S0: Nominal
- S1: Gradual drift
- S2: Step spike
- S3: Miscalibrated
- S4: Tight budget
- S5: Severe stress

*Note:* Scenarios S0–S5 are defined in the conceptual framework (Figure 9). No numerical parameters are assigned in v0.2.0; the parameters will be fixed in Protocol v0.2.

**3. Localization uncertainty degradation profile (4 dimensions, within-condition):**
- Magnitude
- Degradation rate
- Temporal change rate
- Persistence duration

*Note:* These four dimensions are treated as non-interchangeable. They differ from i.i.d. white noise (Figure 3). The specific values for each dimension are marked [TBD] and will be fixed in Protocol v0.2.

**4. Resource budget (2 levels, within-condition):**
- Energy budget
- Compute budget

*Note:* Energy and compute are tracked separately and are not assumed to decrease proportionally (Figure 7). The specific budget values are marked [TBD] and will be fixed in Protocol v0.2.

**Randomization:**

Randomization is applied at the seed level. For each (baseline × scenario) cell, a set of random seeds is generated. The same set of seeds is used across baselines within each scenario to enable paired comparison. The order of baseline execution within each (seed, scenario) cell is randomized to prevent order effects.

No randomization of human or biological subjects is involved.

### Manipulated variables — File upload

No files selected.

### Measured variables

**Primary outcome measures:**

**1. Scientific utility:**
- Definition: Defined in terms of scientific completion, not geographic proximity alone (Figure 5).
- Measurement: [TBD] — The precise operationalization will be specified in Protocol v0.2.
- Role: Primary outcome for H1 and H2.

**2. Safety violations:**
- Definition: Any violation of safety constraints. Scientific utility cannot compensate for safety violations (Figure 6: non-compensation principle).
- Measurement: [TBD] — The precise operationalization will be specified in Protocol v0.2.
- Role: Primary outcome for H1 and H2.

**3. Resource consumption — Energy:**
- Definition: Energy consumed by navigation and replanning processes.
- Measurement: Tracked separately from compute (Figure 7). The precise unit and measurement procedure will be specified in Protocol v0.2.
- Role: Primary outcome for H2 (B3 vs B2).

**4. Resource consumption — Compute:**
- Definition: Computational resources consumed by navigation and replanning processes.
- Measurement: Tracked separately from energy (Figure 7). The precise unit and measurement procedure will be specified in Protocol v0.2.
- Role: Primary outcome for H2 (B3 vs B2).

**Secondary outcome measures:**

**5. Replanning frequency:**
- Definition: Number of replanning events per run.
- Measurement: Counted during simulation.
- Role: Secondary outcome, exploratory.

**6. Replanning timing:**
- Definition: Timing of replanning events relative to changes in estimated state or environment.
- Measurement: Timestamped during simulation.
- Role: Secondary outcome, exploratory.

**7. Localization error metrics:**
- Definition: Error between estimated state and true state.
- Measurement: Available to the evaluator only (anti-leakage boundary, Figure 2). Never available to the planner.
- Role: Secondary outcome, evaluator-only.

**8. Static Stability Margin (K-3.x context):**
- Definition: Signed distance from the center-of-mass projection to the support-polygon boundary.
- Measurement: Used in the K-3.x geometric record (43 experiments).
- Role: NOT a primary outcome for H1/H2. Documented as a separate geometric record. Distinct from Torque Margin (Review C, Section C.8).

**Covariates and variables for subsetting/exclusion:**

**9. Random seed:**
- Role: Primary unit of comparison. Used for paired analysis.

**10. Scenario identifier (S0–S5):**
- Role: Between-condition factor. Used for subsetting.

**11. Baseline identifier (B0–B3):**
- Role: Between-condition factor. Used for subsetting.

**12. Run status (completed, failed, terminated):**
- Role: Used for exclusion. Failed runs are re-run with the same seed and documented. Failures are not used to adjust sample size or analysis plan.

### Measured variables — File upload

No files selected.

### Indices

Derived variables and indices:

**1. Paired difference (primary index):**
- Definition: For each seed and each scenario, the difference between two baselines on a given outcome.
- Formula: Δ_{B_i, B_j}(s, k) = Y_{B_i}(s, k) − Y_{B_j}(s, k), where Y_{B_i}(s, k) is the outcome for baseline B_i, scenario s, seed k.
- Role: Primary unit of analysis for H1 (B2 vs B1), H2 (B3 vs B2), and B3 vs B0.

**2. Seed-level aggregate:**
- Definition: The mean or median of an outcome across seeds within a (baseline × scenario) cell.
- Formula: Ȳ_{B_i}(s) = (1/K) Σ_{k=1}^{K} Y_{B_i}(s, k), where K is the number of seeds.
- Role: Descriptive summary. Not used as the primary unit of inference.

**3. Effect size:**
- Definition: Standardized mean difference of the paired differences.
- Formula: d = mean(Δ) / sd(Δ)
- Role: Reported alongside confidence intervals.

**4. Confidence interval:**
- Definition: Interval estimate of the paired difference.
- Method: Paired bootstrap (Figure 11). The number of bootstrap resamples is marked [TBD] and will be fixed in Protocol v0.2.
- Role: Inference.

**5. p-value:**
- Definition: Probability of observing the paired difference (or more extreme) under the null hypothesis.
- Method: Paired permutation test (Figure 11). The number of permutations is marked [TBD] and will be fixed in Protocol v0.2.
- Role: Inference, with Holm–Bonferroni correction for multiple comparisons.

**6. Utility–safety–resource composite (exploratory):**
- Definition: A composite index combining scientific utility, safety violations, and resource consumption.
- Formula: [TBD] — The precise formula will be specified in Protocol v0.2. The non-compensation principle (Figure 6) constrains the form of this index: safety violations cannot be compensated by scientific utility.
- Role: Exploratory. Not a confirmatory outcome.

**7. Resource trade-off index (for H2):**
- Definition: The trade-off between scientific utility and resource consumption.
- Formula: [TBD] — The precise formula will be specified in Protocol v0.2.
- Role: Primary index for H2 (B3 vs B2).

**Important note:**

All numerical thresholds, gating equations, the Minimum Practically Important Effect (MPIE), and the precise formulas for indices 6 and 7 are marked [TBD] in v0.2.0. They will be fixed before execution in Protocol v0.2. No numerical values are assigned in this registration.

### Indices — File upload

No files selected.

---

## Analysis Plan

### Statistical models

This is a simulation study with a paired comparison design. The random seed is the primary unit of comparison. Repeated time steps within a run are NOT treated as independent samples.

**Confirmatory analyses (pre-specified, subject to Holm–Bonferroni correction):**

**Model 1 — H1: B2 vs B1 (uncertainty awareness effect)**
- Type: Paired t-test (or Wilcoxon signed-rank test if normality is violated) on seed-level paired differences.
- Dependent variable: Scientific utility (primary), safety violations (primary).
- Independent variable: Baseline (B2 vs B1), within-seed.
- Paired difference: Δ_k = Y_{B2}(s, k) − Y_{B1}(s, k) for each scenario s and seed k.
- Model specification: Δ_k ~ μ + ε_k, where μ is the mean paired difference and ε_k is the seed-level error.
- Subgroup analysis: By scenario (S0–S5), exploratory.
- Model assumptions: Normality of paired differences (Shapiro–Wilk test), homogeneity of variance (if applicable). If normality is violated, Wilcoxon signed-rank test is used instead.
- Manipulation check: Verify that B1 is indeed blind to Sigma_hat_loc (by design). Verify that B2 uses Sigma_hat_loc.
- Convergence criteria: Not applicable (no iterative model fitting).
- Positive/negative controls: Not applicable.

**Model 2 — H2: B3 vs B2 (resource awareness effect)**
- Type: Paired t-test (or Wilcoxon signed-rank test) on seed-level paired differences.
- Dependent variables: Resource trade-off index (primary), scientific utility (primary), safety violations (primary), energy consumption (primary), compute consumption (primary).
- Independent variable: Baseline (B3 vs B2), within-seed.
- Paired difference: Δ_k = Y_{B3}(s, k) − Y_{B2}(s, k) for each scenario s and seed k.
- Model specification: Δ_k ~ μ + ε_k.
- Subgroup analysis: By scenario (S0–S5), exploratory.
- Model assumptions: Same as Model 1.
- Manipulation check: Verify that B3 is resource-aware (L4 gating active) and B2 is not. Verify that B2 and B3 share the same planner, utility function, and risk evaluation.
- Convergence criteria: Not applicable.
- Positive/negative controls: Not applicable.

**Model 3 — B3 vs B0 (end-to-end comparison)**
- Type: Paired t-test (or Wilcoxon signed-rank test) on seed-level paired differences.
- Dependent variables: Composite utility–safety–resource outcome (primary), scientific utility (primary), safety violations (primary), resource consumption (primary).
- Independent variable: Baseline (B3 vs B0), within-seed.
- Paired difference: Δ_k = Y_{B3}(s, k) − Y_{B0}(s, k) for each scenario s and seed k.
- Model specification: Δ_k ~ μ + ε_k.
- Subgroup analysis: By scenario (S0–S5), exploratory.
- Model assumptions: Same as Model 1.
- Manipulation check: Verify that B0 is static (no replanning) and B3 is fully resource-aware.
- Convergence criteria: Not applicable.
- Positive/negative controls: Not applicable.

**Multiple comparisons correction:**

Holm–Bonferroni correction is applied across the three confirmatory hypotheses (H1, H2, B3 vs B0). The family-wise error rate is controlled at α = 0.05.

**Exploratory analyses (not subject to Holm–Bonferroni correction, reported separately):**
- Scenario-specific analyses (S0–S5)
- Secondary outcome analyses (replanning frequency, replanning timing)
- Localization error metrics (evaluator-only)
- Utility–safety–resource composite (exploratory)
- Resource trade-off index (exploratory)

All numerical thresholds, the Minimum Practically Important Effect (MPIE), the exact form of the composite index, and the exact form of the resource trade-off index are marked [TBD] in v0.2.0. They will be fixed before execution in Protocol v0.2.

### Statistical models — File upload

No files selected.

### Transformations

**Categorical variables:**
- Baseline (B0, B1, B2, B3): Treated as a categorical factor. For paired comparisons, each pair is analyzed separately (B2 vs B1; B3 vs B2; B3 vs B0). No dummy coding is needed for the primary paired analyses.
- Scenario (S0–S5): Treated as a categorical factor. For subgroup analyses, each scenario is analyzed separately.
- Run status (completed, failed, terminated): Treated as a categorical exclusion variable.

**Continuous variables:**
- Scientific utility: No transformation planned. If the distribution is highly skewed, a log transformation may be applied. This will be specified in Protocol v0.2.
- Safety violations: No transformation planned. If the distribution is zero-inflated, a hurdle model may be considered. This will be specified in Protocol v0.2.
- Energy consumption: No transformation planned.
- Compute consumption: No transformation planned.
- Paired differences: No transformation planned. If normality is violated, a non-parametric test (Wilcoxon signed-rank) is used instead of transformation.

**Centering:**
- No centering is planned for the primary paired analyses, because the paired difference is already a within-seed contrast.
- For any exploratory regression analyses, continuous predictors may be centered. This will be specified in Protocol v0.2.

**Recoding:**
- No recoding is planned. Baselines and scenarios retain their original labels.

**Important note:**

At v0.2.0, no transformations are specified in detail. The transformation plan will be fixed in Protocol v0.2 based on pilot data (if available) and the distributional properties of the outcomes.

### Inference criteria

**Primary inference:**
- Test statistic: Paired t-test (or Wilcoxon signed-rank test if normality is violated).
- p-value: Two-tailed. The significance threshold is α = 0.05, adjusted for multiple comparisons using Holm–Bonferroni correction.
- Effect size: Cohen's d for paired differences (or r for Wilcoxon signed-rank).
- Confidence interval: 95% confidence interval for the paired difference, computed via paired bootstrap. The number of bootstrap resamples is marked [TBD] and will be fixed in Protocol v0.2.
- Bayes factor: Not planned. The analysis is frequentist.

**Multiple comparisons:**
- Holm–Bonferroni correction is applied across the three confirmatory hypotheses (H1, H2, B3 vs B0). The family-wise error rate is controlled at α = 0.05.
- Exploratory analyses are reported separately and are not subject to Holm–Bonferroni correction. They are clearly labeled as exploratory.

**Minimum Practically Important Effect (MPIE):**
- The MPIE is fixed before execution and is marked [TBD] in v0.2.0. It will be specified in Protocol v0.2.
- A hypothesis is considered supported only if the observed effect exceeds the MPIE and the p-value is below the corrected threshold.
- A hypothesis is considered falsified if the observed effect does not exceed the MPIE or if the p-value is above the corrected threshold.

**One-tailed vs two-tailed:**
- Two-tailed tests are used for all confirmatory hypotheses. This is because the direction of the effect is part of what is being tested, and a two-tailed test is more conservative.

**Model assumptions:**
- Normality: Shapiro–Wilk test on paired differences. If p < 0.05, Wilcoxon signed-rank test is used instead of paired t-test.
- Homogeneity of variance: Not applicable for paired tests.
- Independence: Ensured by the design (seed-level aggregation; time steps within a run are not treated as independent).

**Convergence criteria:**
- Not applicable (no iterative model fitting).

**Decision criteria for model use:**
- If normality is violated, the non-parametric alternative is used. This decision is made before observing the confirmatory p-values, based on the Shapiro–Wilk test only.
- If a simulation run fails, it is re-run with the same seed and documented. Failures are not used to adjust the analysis plan.

**Important note:**

All numerical thresholds, the MPIE, and the number of bootstrap resamples are marked [TBD] in v0.2.0. They will be fixed before execution in Protocol v0.2.

### Data inclusion and exclusion

**Inclusion criteria:**
- Simulation runs that complete successfully (run status = completed).
- Runs where the anti-leakage boundary is enforceable (ground truth isolated from planner).
- Runs where B2 and B3 share the same planner, utility function, and risk evaluation (they differ only in L4 resource gating).
- Runs where the scenario is one of S0–S5.

**Exclusion criteria:**
- Failed runs (run status = failed): These are re-run with the same seed and documented. The failure is not used to exclude the seed from the analysis.
- Terminated runs (run status = terminated): These are documented and may be excluded if the termination is due to a design violation (e.g., anti-leakage boundary breach). The exclusion decision is made before observing the confirmatory p-values.
- Runs where the anti-leakage boundary is breached: Excluded and documented.
- Runs where B2 and B3 do not share the same planner, utility function, and risk evaluation: Excluded and documented.

**Outliers:**
- Outliers are not excluded by default. The paired design and the use of non-parametric tests (if normality is violated) reduce the influence of outliers.
- If an outlier is identified (e.g., via boxplot or Mahalanobis distance), it is documented and a sensitivity analysis is conducted with and without the outlier. The primary analysis includes all data.
- The definition of an outlier and the sensitivity analysis procedure will be specified in Protocol v0.2.

**Missing data:**
- Missing data are not expected in a simulation study, because all outcomes are generated by the simulation.
- If missing data occur (e.g., due to a runtime error), the run is re-run with the same seed and documented. Missing data are not imputed.

**Important note:**

At v0.2.0, no data have been generated. The inclusion and exclusion criteria described here are planned criteria, not executed criteria.

### Missing data

Missing data are not expected in this simulation study, because all outcomes are generated by the simulation. If missing data occur (e.g., due to a runtime error), the run is re-run with the same seed and documented. Missing data are not imputed.

No multiple imputation, maximum likelihood, or other missing data handling is planned. The analysis is conducted on all available data, and any missing data are documented.

If missing data are extensive (e.g., more than [TBD]% of runs), the analysis plan will be revisited and the decision will be documented in Protocol v0.2. The threshold for "extensive" missing data is marked [TBD] in v0.2.0.

### Other planned analysis

**Exploratory analyses (not subject to Holm–Bonferroni correction, reported separately):**

1. **Scenario-specific analyses:**
   - For each scenario (S0–S5), the paired differences are analyzed separately. This allows identification of scenarios where the effect of uncertainty awareness (H1) or resource awareness (H2) is particularly strong or weak.

2. **Secondary outcome analyses:**
   - Replanning frequency and timing are analyzed descriptively and with paired tests.
   - Localization error metrics (evaluator-only) are analyzed descriptively.

3. **Utility–safety–resource composite:**
   - The composite index is analyzed with paired tests. The precise form of the composite is marked [TBD] and will be specified in Protocol v0.2.

4. **Resource trade-off index:**
   - The trade-off index is analyzed with paired tests. The precise form is marked [TBD] and will be specified in Protocol v0.2.

5. **Sensitivity analyses:**
   - With and without outliers (if any are identified).
   - With and without failed runs (if any are re-run).
   - With alternative definitions of the primary outcomes (if applicable).

6. **Subgroup analyses:**
   - By scenario (S0–S5).
   - By degradation dimension (magnitude, degradation rate, temporal change rate, persistence duration).

7. **Descriptive statistics:**
   - Mean, median, standard deviation, interquartile range for all outcomes, by baseline and scenario.
   - Visualizations: boxplots, paired difference plots, forest plots.

8. **K-3.x geometric record:**
   - The K-3.x record (43 experiments) is a separate descriptive record. It is NOT used as input to the confirmatory hypotheses. Descriptive statistics from K-3.x may be reported for context, but they are not part of the confirmatory analysis.

**Important note:**

All exploratory analyses are clearly labeled as exploratory. They are not used to support or falsify the confirmatory hypotheses. The confirmatory hypotheses are tested only with the pre-specified models (Models 1–3).

---

## Other

### Context and additional information

**Project context and current state (v0.2.0, dated 2026-12-01):**

DeepSpace is a research project on how visual navigation, autonomous replanning, and resource constraints can be coordinated in a single framework for lunar surface rovers operating in GPS-denied environments. The project is developed review-first and is not yet in its integrated experimental phase.

This registration documents v0.2.0. The project combines two states that must not be conflated:

1. A geometric experimental record (the K-3.x series) consisting of 43 experiment directories (Exp_001–Exp_043) with code and result files, organized into three sub-series: K-3.1 (relative distance change, 8 experiments), K-3.2 (relative angle change, 12 experiments), and K-3.3 (relative configuration change, 23 experiments). These experiments use a three-contact rover model with an equilateral support triangle (base radius 0.25 m) and the Static Stability Margin metric. Each experiment is classified by an evidence level (L1: code + results, n=19; L2: + designated summary, n=23; L3: + documented post-run audit, n=1). These levels are descriptive documentation levels only and do not establish scientific quality.

2. An integrated navigation-and-replanning model that remains in the design and review phase. The conceptual framework is documented through twelve conceptual figures depicting design intent only (no measured results).

**What does NOT exist at v0.2.0:**
- An integrated navigation-and-replanning implementation
- An integrated simulation
- A validated visual-navigation or replanning engine
- Any experimental validation of the final integrated model
- Protocol v0.2 (not yet published)
- Authorization for new implementation or simulation

**Authorization principle:**

New implementation and simulation of the integrated framework remain unauthorized until all six reviews (A–F) are closed, Protocol v0.2 is published, and explicit project-level authorization is issued. Creating directories, scripts, or documentation artifacts does not constitute authorization.

**Review-driven development sequence:**

Review A → Review B → Review C → Review D → Review E → Review F → Protocol v0.2 → Experimental Phase. The order describes procedural dependency, not the current status of any review. Each review's status is maintained in its own record.

**Relationship between K-3.x and the integrated framework:**

The K-3.x record uses Static Stability Margin. Review C, Section C.8 specifies Torque Margin. These are physically distinct quantities. K-3.x is not an implementation of the C.8 measurement. The existence of K-3.3 experiments does not establish that the C.33 experimental requirements are satisfied. The K-3.x outputs are a geometric research record and must not be confused with the final integrated visual-navigation and replanning experiment. The K-3.x record is NOT used as input to the hypotheses or analysis plan of this registration.

**Anti-leakage boundary:**

The framework design (Figure 2) isolates ground truth and realized error from the planner. They are available to the evaluator only. This is a structural safeguard to prevent the planner from accessing information that would confound the comparison between baselines.

**Baselines B0–B3:**
- B0: Static (no replanning)
- B1: Reactive, blind to localization uncertainty (Sigma_hat_loc)
- B2: Uncertainty-aware
- B3: Uncertainty- and resource-aware (B2 + L4 resource gating)

B2 and B3 share the same planner, utility function, and risk evaluation. They differ ONLY in L4 resource gating. This is an intentional design choice to isolate the effect of resource awareness (H2) from the effect of uncertainty awareness (H1).

**Dual resource accounting:**

Energy and compute are tracked separately and must not be assumed to decrease proportionally (Figure 7).

**Non-compensation principle:**

Scientific utility cannot compensate for safety violations (Figure 6). This constrains the form of the composite index and the interpretation of the results.

**Scenarios S0–S5:**
- S0: Nominal
- S1: Gradual drift
- S2: Step spike
- S3: Miscalibrated
- S4: Tight budget
- S5: Severe stress

No numerical parameters are assigned in v0.2.0; the parameters will be fixed in Protocol v0.2.

All numerical thresholds, gating equations, the Minimum Practically Important Effect (MPIE), and the precise forms of derived indices are marked [TBD] in v0.2.0. They will be fixed before execution in Protocol v0.2.

**Related identifiers:**
- Zenodo DOI: 10.5281/zenodo.24656840
- Figshare DOI: 10.6084/m9.figshare.35173654
- GitHub: https://github.com/gitdeeper16/DeepSpace
- Website: https://deepspace-v2.netlify.app
- ORCID (PI): 0009-0003-8903-0029
- GitLab: https://gitlab.com/gitdeeper16/DeepSpace
- Gitea: https://gitea.com/gitdeeper16/DeepSpace
- Codeberg: https://codeberg.org/gitdeeper16/DeepSpace
- Bitbucket: https://bitbucket.org/gitdeeper16/DeepSpace

**License:**

Documentation is licensed under CC BY 4.0. See LICENSE in the repository.

**Repository structure at v0.2.0:**

Root files: README.md, PROJECT_STATUS.md, K3_Experimental_Record.md, INVENTORY.md, CHANGELOG.md, AUTHORS.md, CITATION.cff, LICENSE.
Directories: docs/ (protocol, decisions, manuscript), design/, figures/conceptual/ (Figure_01–Figure_12), experiments/ (Exp_001–Exp_043), simulation/ (reserved, not authorized), src/ (reserved, not authorized), configs/ (reserved), tests/ (reserved), data/, results/, analysis/, outputs/, logs/, archive/.

**Documentation map:**
- README.md: Project description, scope, development sequence and status.
- PROJECT_STATUS.md: Detailed project-state and authorization record.
- K3_Experimental_Record.md: Inventory and evidence classification of the K-3.x series.
- INVENTORY.md: Repository inventory and artifact references.
- CHANGELOG.md: Version history.
- AUTHORS.md: Authorship and contribution record.
- Review A–F records: Review-specific research and methodological documentation.
- Protocol v0.2: Intended protocol for the integrated phase (not yet published).

**What this registration is NOT:**
- A claim of a completed integrated rover navigation system
- A claim of a validated visual-navigation or replanning engine
- A claim of a completed coupled simulation campaign
- A claim of experimental validation of the final integrated model
- A claim of operational readiness for lunar deployment
- A claim that K-3.x constitutes implementation of Review C, Section C.8 (Torque Margin)
- A claim that K-3.3 satisfies C.33 experimental requirements
- An authorization for new implementation or simulation

**Intended use of this registration:**

This registration provides a timestamped, citable record of the project's state at v0.2.0. It documents the research questions, hypotheses, design, sampling plan, variables, and analysis plan for the integrated framework, while explicitly recording that the integrated experimental phase has not yet begun and is not authorized. It is intended to support transparency and to prevent data-dependent decisions in the future experimental phase.

---

## Metadata

### Contributors

Samir Baladi

### Resource type

No resource type

### Description

DeepSpace is a research project investigating how visual navigation and autonomous replanning can be coupled within a single resource-aware framework for lunar surface rovers operating in GPS-denied environments. The central concern is not either function taken alone, but how the two behave when coupled under resource constraints: replanning is not free, and its energy and compute costs depend on what the visual navigation process currently knows and how uncertain it is.

This registration documents version v0.2.0 (dated 2026-12-01) of the project. At this version, the project combines two distinct states that must not be conflated:

(1) A geometric experimental record (the K-3.x series) consisting of 43 experiment directories (Exp_001–Exp_043) with code and result files, organized into three sub-series: K-3.1 (relative distance change, 8 experiments), K-3.2 (relative angle change, 12 experiments), and K-3.3 (relative configuration change, 23 experiments). These experiments use a three-contact rover model with an equilateral support triangle (base radius 0.25 m) and the Static Stability Margin metric. Each experiment is classified by an evidence level (L1: code + results, n=19; L2: + designated summary, n=23; L3: + documented post-run audit, n=1). These levels are descriptive documentation levels only and do not establish scientific quality.

(2) An integrated navigation-and-replanning model that remains in the design and review phase. The conceptual framework is documented through twelve conceptual figures depicting design intent only (no measured results). The framework includes a layered architecture, an anti-leakage boundary between the evaluator and the planner, four baselines B0–B3, dual resource accounting (energy and compute tracked separately), and a statistical evaluation framework with six scenarios S0–S5 and hypotheses H1 and H2.

The project is review-driven: six reviews (A–F) establish the conceptual, methodological, measurement and experimental conditions that must hold before an integrated experiment is authorized. New implementation and simulation of the integrated framework remain unauthorized until all six reviews are closed, Protocol v0.2 is published, and explicit project-level authorization is issued.

**What this version does NOT claim:** a completed integrated rover navigation system, a validated visual-navigation or replanning engine, a completed coupled simulation campaign, experimental validation of the final integrated model, or operational readiness for lunar deployment. These remain objectives or matters requiring later development and evaluation.

**Expected outcomes:** an experimentally assessable integrated model with a published experimental protocol (Protocol v0.2), a coupled simulation campaign under six defined scenarios, and statistical evaluation against four baselines (B0–B3) with explicit falsification criteria.

Links:
- Project website: https://deepspace-v2.netlify.app
- Repository: https://github.com/gitdeeper16/DeepSpace
- Primary archival DOI: 10.5281/zenodo.24656840

### Registration Type

OSF Preregistration

### Registry

OSF Registries

### Date Created

Dec 2, 2026, 12:28 AM

### Date registered

Dec 2, 2026, 12:28 AM

### Subjects

- Aerospace Engineering
- Engineering
- Artificial Intelligence and Robotics
- Computer Sciences
- Computer Engineering
- Physical Sciences and Mathematics

### Tags

- autonomous replanning
- GPS-denied navigation
- K-3.x
- lunar rover
- resource-aware
- review-driven research
- static stability margin
- visual navigation

### Affiliated Institutions

No affiliated institutions

### Funder Names

No information

### Language

No language

### License

CC-By Attribution 4.0 International

### Registration DOI

10.17605/OSF.IO/6WAQK

---

## Citations

### APA

Baladi, S. (2026, December 2). DeepSpace v0.2.0: A Resource-Aware Framework for Coupled Visual Navigation and Autonomous Replanning in GPS-Denied Environments. OSF. https://doi.org/10.17605/OSF.IO/6WAQK

### MLA

Baladi, Samir. "DeepSpace v0.2.0: A Resource-Aware Framework for Coupled Visual Navigation and Autonomous Replanning in GPS-Denied Environments." OSF, 2 Dec. 2026. Web.

### Chicago

Baladi, Samir. 2026. "DeepSpace v0.2.0: A Resource-Aware Framework for Coupled Visual Navigation and Autonomous Replanning in GPS-Denied Environments." OSF. December 2. doi:10.17605/OSF.IO/6WAQK.

### BibTeX

```bibtex
@misc{baladi2026deepspace_osf,
  author       = {Baladi, Samir},
  title        = {{DeepSpace v0.2.0: A Resource-Aware Framework for Coupled Visual Navigation and Autonomous Replanning in GPS-Denied Environments}},
  year         = {2026},
  month        = dec,
  day          = {2},
  publisher    = {OSF},
  doi          = {10.17605/OSF.IO/6WAQK},
  url          = {https://doi.org/10.17605/OSF.IO/6WAQK},
  note         = {OSF Preregistration}
}
```

---

Source: Center for Open Science · OSF Registries
Retrieved: 2026-12-02
