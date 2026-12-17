# Review B — Localization Uncertainty

**Status:** **Closed (design-level)** — B.1–B.7 accepted.
**Scope:** State model, localization estimator, uncertainty representation, degradation model, calibration model, terrain uncertainty, validation and anti-leakage.
**Last updated:** 2026-11-30

**Closure note.** Review B is closed at the design level. This closure means the conditions for proving the Review B claims have been specified — it does **not** mean the system has been shown to be free of leakage, nor that the verification mechanisms have been implemented. Implementation of the validation mechanisms, and empirical demonstration that the system satisfies them, remain future work and are **not automatically authorized** by this closure.

---

## Open Decisions

| ID | Decision | Status |
|---|---|---|
| B.1 | State Model | **Accepted** |
| B.2 | Motion Model and Localization Estimator | **Accepted** |
| B.3 | Uncertainty Representation (`Sigma_hat_loc`) | **Accepted** |
| B.4 | Degradation Model | **Accepted** |
| B.5 | Calibration Model | **Accepted** |
| B.6 | Terrain Uncertainty (`Sigma_trv`) | **Accepted** |
| B.7 | Validation and Anti-Leakage | **Accepted** |

---

## Inherited Constraints from Review A

Binding on Review B; not reopened here:

- **A.2 / A.3:** B1 must not be forced to use EKF.
- **A.2 / A.3:** `Sigma_hat_loc` and `Sigma_trv` are distinct and must not be merged.
- **A.1 constraint 3 / A.7:** Operational planning must not access ground-truth state.
- **A.2 / A.6:** H1 (B2−B1) examines the effect of explicit `Sigma_hat_loc` use on scientific utility; H2 (B3−B2) examines resource efficiency with non-degradation of `J_sci` and `R_safe`.

### Fixed symbol meanings across Review B

| Symbol | Meaning | Availability |
|---|---|---|
| `s_GT(t)` | Ground-truth state | Oracle / evaluation only |
| `s_hat(t)` | Estimated state | Operational system |
| `e(t)` | Actual localization error | Evaluation and diagnosis only |
| `Sigma_hat_loc(t)` | Estimated localization uncertainty | Mission planning / target selection |
| `T_GT(i,j)` | Ground-truth traversability | Oracle / evaluation only |
| `T_hat(i,j)` | Estimated traversability | Operational system |
| `Sigma_trv(i,j)` | Estimated traversability uncertainty | Motion and path risk evaluation |

Four degradation dimensions fixed as names (parameterization in B.4):
`alpha_mag`, `r_deg`, `alpha_dot`, `tau_pers`.

Three calibration states fixed as names (operational definition in B.5):
Calibrated, Overconfident, Underconfident.

### Cross-baseline invariance (B2 vs B3)

The motion model, the observation sources, the localization estimator, and all of their settings **shall be identical between B2 and B3**. Deferral of planning in B3 must not alter the localization model, the update mechanism, or the estimator's parameters. This is a precondition for the validity of the B3−B2 ablation (A.7).

### Two-process separation (B.4 / B.5 boundary)

The **true localization error process** (which generates `e(t)`) and the **believed uncertainty process** (which produces `Sigma_loc(t)`) are **distinct processes**. Their relationship is declared per scenario; it is not fixed by B.4. The assessment of whether the believed process correctly reflects the true process is the subject of B.5.

### Truth / estimate / uncertainty separation (B.6)

| Quantity | Meaning | Availability |
|---|---|---|
| `T_GT(i,j)` | Ground-truth traversability | Oracle / evaluation only |
| `T_hat(i,j)` | Estimated traversability | Operational system |
| `Sigma_trv(i,j)` | Uncertainty in that estimate | Operational system |

This is the spatial analogue of the `s_GT / s_hat / Sigma_loc` separation used in B.3 and B.4.

---

## B.1 — State Model

**Status:** Accepted.

The estimated state is the rover pose:

\[
s(t) = [x(t),\ y(t),\ \theta(t)]^\top
\]

in the declared reference frame. Velocities:

\[
u(t) = [v(t),\ \omega(t)]^\top
\]

enter the motion model as **control inputs**, not as estimated states.

### Explicit deferrals

1. Process noise is propagated through the motion model; it is **not** added directly to the state vector (fixed in B.2).
2. `Sigma_hat_loc` includes orientation (fixed in B.3: 3×3).
3. Reference frame is fixed in B.2 (site-fixed).
4. `e(t)` and anti-leakage are fixed in B.7.
5. Heading parameterization and wrapping are fixed in B.2.

---

## B.2 — Motion Model and Localization Estimator

**Status:** Accepted.

### B.2.1 — Motion Model

**Decision:** Discrete-time pose transition.

\[
s_{k+1} = f(s_k,\ u_k,\ \Delta t) + w_k
\]

The motion is represented through the equivalent control-input form \(u_k = [v_k,\ \omega_k]^\top\). Process noise \(w_k\) is defined **through the transition model**, not as an arbitrary additive term on the state vector.

Wheel-level velocity-to-motion conversion is **out of scope for B.2**.

### B.2.2 — Reference Frame

**Decision:** Site-fixed reference frame.

### B.2.3 — Heading Parameterization

**Decision:** \(\theta \in (-\pi, \pi]\), with wrapping:

\[
\operatorname{wrap}(\theta) = \operatorname{atan2}(\sin\theta,\ \cos\theta)
\]

**Angle differences must also be wrapped**, not only the heading value itself.

### B.2.4 — Control Input and Observation Sources

**Decision:** Commanded control with tracking noise, **plus** independent observation updates.

| Element | Role |
|---|---|
| **Commanded control** | Issued by the control system; used in the motion model |
| **Actual motion observations** | Motion/odometry measurements |
| **Visual observations** | Visual-navigation observations |
| **Tracking / process noise** | The difference between commanded and actual motion |

The commanded control is **not** the sole source of motion information.

**Cross-baseline invariance.** Observation sources, their models, and the estimator's update mechanism **shall be identical between B2 and B3**.

### B.2.5 — Estimator Structure

**Decision:** Recursive Bayesian estimator; specific family deferred.

### Prediction vs correction (constraint)

The estimator architecture must distinguish explicitly between **prediction** and **correction**.

---

## B.3 — Uncertainty Representation (`Sigma_hat_loc`)

**Status:** Accepted.

### B.3.1 — Representation dimension: 3×3 pose covariance

\[
\Sigma_{\text{loc}} =
\begin{bmatrix}
\sigma_{xx} & \sigma_{xy} & \sigma_{x\theta}\\
\sigma_{yx} & \sigma_{yy} & \sigma_{y\theta}\\
\sigma_{\theta x} & \sigma_{\theta y} & \sigma_{\theta\theta}
\end{bmatrix}
\]

### B.3.2 — Statistical interpretation: believed covariance

`Sigma_loc` is the **believed covariance**. It is **not** a guarantee that the true distribution of localization errors is represented. True errors are not assumed Gaussian; `Sigma_loc` is not assumed calibrated.

### B.3.3 — Gaussianity assumption: none (global)

### B.3.4 — Calibration guarantee: none

### B.3.5 — Use of heading uncertainty: deferred to Review C and Review D

### Constraint on the deferral

1. **Presence in L2 does not obligate L3.**
2. **Deferral does not mean exclusion.**

### Architectural separation (constraint)

`Sigma_loc` remains **independent** of `Sigma_trv` (fixed in A.2).

---

## B.4 — Degradation Model

**Status:** Accepted.

### Two-process architecture (constraint)

| Process | Produces | Availability |
|---|---|---|
| **True localization error process** | `e(t)` | Evaluation / diagnosis only |
| **Believed uncertainty process** | `Sigma_loc(t)` | Operational system |

**Anti-leakage (binding on B.4).** No use of `e(t)` is permitted in operational system decisions.

### B.4.1 — Parameterization: scenario-defined temporal profiles

| Dimension | Meaning |
|---|---|
| `alpha_mag` | Magnitude / severity of the degradation |
| `r_deg` | Rate of evolution of degradation severity |
| `alpha_dot` | Rate of change of `r_deg` |
| `tau_pers` | Duration or persistence window |

**Constraint.** A single formula such as \(\Sigma_{\text{loc}}' = \alpha_{\text{mag}} \cdot \Sigma_{\text{loc}}\) is **not** adopted as the general model.

### B.4.2 — Where degradation acts: both processes, with declared coupling

Degradation acts on **both** the true-error process and the believed-uncertainty process, with an explicit per-scenario declaration of their relationship.

### B.4.3 — Deterministic vs stochastic generation: mixed

- Deterministic temporal profiles define structure, magnitude, and timing.
- Stochastic residuals with declared distributions, seeds, and full logging.

### B.4.4 — Interaction with Calibration (B.5): explicit, without premature state assignment

> **B.4 defines the degradation processes and their coupling; B.5 determines the resulting calibration state.**

The final calibration state of S1, S2, and S5 is **not fixed in B.4**.

### B.4.5 — Reproducibility controls

Full reproducibility record required: scenario ID, configuration version, seeds, profiles, distributions, declared relationship between the two processes, initial conditions, degradation timing, `tau_pers` mechanism, and any change in settings or generator version.

### Two additional constraints (binding)

1. **Do not conflate degradation with calibration.**
2. **B.4 is not an implementation authorization.**

### Note on B0 and A.4

B.4 alone does **not** open A.4.

---

## B.5 — Calibration Model

**Status:** Accepted.

### B.5.1 — Operational metric: coverage + directional calibration

1. **Coverage probability** at a declared nominal confidence level.
2. **Directional calibration** via eigen-decomposition of the believed covariance.

**Explicit rejections as primary metrics:** NES; likelihood-based score. Both presume a reference distribution not adopted by B.3.

### B.5.2 — Temporal granularity: hybrid

1. Per-window evaluation for transitions.
2. Per-episode classification for cross-baseline comparison.
3. Per-step evaluation **only for diagnosis**, never for classification.

### B.5.3 — Thresholds: nominal, declared in advance

| State | Nominal condition |
|---|---|
| Calibrated | Coverage within \([\,\text{nominal} - \delta,\ \text{nominal} + \delta\,]\) |
| Overconfident | Coverage below \(\text{nominal} - \delta\), sustained |
| Underconfident | Coverage above \(\text{nominal} + \delta\), sustained |

Thresholds declared **before** execution; **not modified** after results are seen.

### B.5.4 — Discrete state vs continuous score: continuous with discrete bands

Primary output is a **continuous calibration score**; discrete states are derived via B.5.3 thresholds and used for analysis and cross-baseline comparison.

### B.5.5 — S3-Miscalibrated: three-layer verification

1. Design-time declaration.
2. Empirical verification.
3. Double verification.

**Binding constraint.** A failure of the empirical verification is **not** re-interpreted as partial success.

### B.5.6 — Anti-leakage

`e(t)` is available **only** to the B.5 evaluator; evaluation is **post hoc**; calibration state is used for **analysis only**; any operational use requires an explicit decision in a dedicated review.

### Additional constraints (binding)

1. Failed empirical verification of S3 is not partial success.
2. Discrete states are derived from the continuous score.
3. No metric presuming Gaussianity as a primary criterion.
4. Per-step evaluation is diagnostic only.
5. **B.5 is not an implementation authorization.**

---

## B.6 — Terrain Uncertainty (`Sigma_trv`)

**Status:** Accepted.

### Truth / estimate / uncertainty separation (constraint)

\[
T_{\mathrm{GT}} \quad / \quad \hat{T} \quad / \quad \Sigma_{\mathrm{trv}}
\]

### B.6.1 — Representation: scalar traversability-uncertainty field

`Sigma_trv(i,j)` = estimated uncertainty in traversability at cell `(i,j)`, distinct from `T_hat(i,j)`. The scalar field is adopted as the **representation structure**; numerical definition is deferred to the model specification.

### B.6.2 — Map relationship: same grid and site-fixed frame

Same grid, same resolution, same frame (B.2.2). **Unobserved cells** carry explicitly elevated uncertainty; **observed cells** carry uncertainty consistent with the quality and limitations of their observations. **Numeric bounds are not fixed here.**

### B.6.3 — Uncertainty sources

1. Sensor noise.
2. Spatial interpolation.
3. Unobserved regions.

**Addition (binding).** Localization uncertainty is **not** part of the intrinsic terrain-uncertainty field, but its effect on the reliability of assigning observations to map cells **must not be ignored** when designing the map update mechanism.

Model uncertainty is **not** excluded from the system; it is excluded from the *basic definition* of `Sigma_trv` at this stage.

### B.6.4 — Static or evolving: evolving with observations

Update process must be **traceable**; observation quality must be considered; this path is **distinct** from B.4 degradation.

### B.6.5 — Availability to planning: available at every planning invocation

Available for path evaluation and motion-risk evaluation; may enter path selection (Review C); **not** an automatic input to `J_sci` (current design).

**Constraint.** B.6 does **not** fix that `Sigma_trv` can never affect scientific utility in the future.

### B.6.6 — Anti-leakage

1. `Sigma_trv` and `T_hat` are available to the operational system.
2. `T_GT` is **not** available to planning.
3. Terrain-map updates use operational observations, not `T_GT`.
4. **`T_GT` may be used only by the evaluation layer.**

**Additional binding constraint.** No future-information leakage into current map updates.

---

## B.7 — Validation and Anti-Leakage

**Status:** Accepted.

### B.7.1 — Architectural enforcement: static data-flow audit + enforcing runtime guard

**Decision:** Combination of:

1. **Static data-flow audit** — static analysis of data paths and dependencies to verify the absence of any operational path reaching `s_GT`, `e(t)`, or `T_GT`.
2. **Enforcing runtime guard** — a runtime guard that **prevents or halts** unauthorized access, and records the violation type and source.

**Constraint.** The runtime guard must **enforce prevention**, not merely record access after the fact.

Type-system separation is **not** mandated at this stage; it may be adopted later if the implementation language or system architecture requires it.

### B.7.2 — Cross-baseline invariance verification (B2 vs B3)

**Decision:** Three verification layers, with a precise definition of "trace equality":

1. **Configuration equality** — the motion-model settings, observation sources, estimator, and its parameters are identical between B2 and B3.
2. **Controlled reference test** — a controlled reference test with identical inputs and identical observation timings, verifying that the estimation path itself produces the same outputs within the declared determinism bounds.
3. **Independence audit** — demonstration that B3's policy cannot modify the estimator's settings or change its update mechanism.

**Explicit distinction.** The controlled reference test verifies **estimator invariance in isolation**. It is **not** a demand for step-by-step trace equality between natural B2 and B3 runs, because B3's deferral of planning legitimately changes planner-invocation timing and downstream state sequence.

### B.7.3 — S3-Miscalibrated audit

**Decision:** Three independent audit layers:

1. **Design-time declaration audit** — machine-readable verification that the scenario file contains the declared relationship between the true-error and believed-uncertainty processes.
2. **Empirical verification audit** — automatic verification that the first evaluation window yields Overconfident via B.5.1–B.5.3.
3. **Double verification audit** — automatic comparison confirming that S3 is accepted as Miscalibrated only if both layers 1 and 2 pass.

**Additional binding constraint.** The system must retain **independent evidence** of each layer. A later layer's result may not substitute for an earlier layer's evidence, and final verification success may not conceal a failure in one of the layers.

### B.7.4 — Reproducibility record verification

**Decision:** Two declared reproducibility levels:

1. **Deterministic reproducibility** — exact match of results and recorded outputs when the execution environment is deterministic and pinned.
2. **Statistical reproducibility** — when exact match is prevented by documented technical reasons, comparison metrics and acceptance bounds are **pre-declared** and re-execution is compared to the reference according to them.

**Binding constraints.**

- `bit-exact` is **not** adopted as a general requirement prior to knowledge of the simulator, libraries, and platform characteristics.
- Pre-declaration is mandatory: "the two results are statistically close" is **not** an acceptable post-hoc substitute for pre-declared acceptance criteria.
- The run record must contain **software and dependency versions and the execution environment**, not only random seeds.

### B.7.5 — Separate validation tool vs integrated: hybrid

**Decision:** Hybrid.

- **Standalone validation tool** — configuration inspection, settings comparison, log auditing, B2/B3 invariance verification.
- **Integrated runtime monitoring** — embedded in the simulation but **isolated** from decision-making and planning logic.

**Binding constraint.** Validation components may **not** modify operational state or influence planning decisions or experiment results. Their role is observation, enforcement, and documentation only.

### B.7.6 — One-time vs continuous verification: both

**Decision:** Both levels.

**Design-time:**

- Architecture audit and access-boundary check.
- Data-flow analysis.
- Evaluation-component independence check.
- B2 and B3 settings verification.

**Per-run:**

- Runtime guard active.
- Run-record completeness check.
- S3 verification.
- Logging of any unauthorized access attempt or constraint violation.

**Binding constraint.** Failure of any blocking test during execution causes the affected run to be declared **invalid for confirmatory analysis** — not merely a warning that may be ignored.

### Two general constraints on B.7 (binding)

1. **Failure invalidation.** Any demonstrated breach of the operational/ground-truth data separation renders the affected run **invalid for confirmatory analysis**. It may **not** be retroactively repaired, and deletion of the offending log without documentation is **not** an acceptable remedy.
2. **Evidence preservation.** Verification evidence, audit results, blocking logs, and reasons for invalidating runs must be retained so that an independent reviewer can re-examine a run's acceptance or rejection decision.

### What B.7 does not decide

- The implementation of the data-flow audit tool.
- The implementation of the runtime guard.
- The implementation of the standalone validation tool.
- The specific pre-declared statistical comparison metrics (selected at pre-registration).
- The simulator, libraries, or platform.
- Any authorization to begin implementation or simulation.

---

## Review B — Closure

**Review B is closed at the design level.**

| ID | Decision | Status |
|---|---|---|
| B.1 | State Model | Accepted |
| B.2 | Motion Model and Localization Estimator | Accepted |
| B.3 | Uncertainty Representation (`Sigma_hat_loc`) | Accepted |
| B.4 | Degradation Model | Accepted |
| B.5 | Calibration Model | Accepted |
| B.6 | Terrain Uncertainty (`Sigma_trv`) | Accepted |
| B.7 | Validation and Anti-Leakage | Accepted |

### What closure means

- The **conditions** for proving the Review B claims have been specified.
- The **verification mechanisms** have been specified as testable requirements, not as general claims.

### What closure does not mean

- It does **not** mean the system has been shown to be free of leakage.
- It does **not** mean the verification mechanisms have been implemented.
- It does **not** authorize implementation or simulation.

Implementation of the validation mechanisms, and empirical demonstration that the system satisfies them, remain **future work** and are **not automatically authorized** by this closure.

---

## Change Log

- **2026-11-30 (v1)** — Review B opened. B.1 accepted.
- **2026-11-30 (v2)** — B.2 accepted: discrete-time pose transition; site-fixed frame; `θ ∈ (−π, π]` with wrapping on differences; commanded control plus independent motion/visual observations; recursive Bayesian estimator with family deferred; prediction/correction distinction fixed; cross-baseline invariance B2 vs B3 fixed.
- **2026-11-30 (v3)** — B.3 accepted: 3×3 pose covariance; believed covariance interpretation; no global Gaussianity assumption; no calibration guarantee; orientation-uncertainty use deferred with double constraint. Architectural separation from `Sigma_trv` reaffirmed.
- **2026-11-30 (v4)** — B.4 accepted: two-process architecture; four dimensions as temporal profiles; single-multiplier formula rejected; both-process degradation with declared coupling; mixed generation; explicit interaction with B.5 without pre-assigning calibration states; full reproducibility record; two binding constraints. B.4 does not open A.4.
- **2026-11-30 (v5)** — B.5 accepted: coverage + directional calibration; NES and likelihood scores rejected as primary; hybrid granularity; nominal thresholds pre-declared and not modifiable; continuous score with discrete bands; three-layer verification for S3; anti-leakage confined to evaluation layer. B.6 opened.
- **2026-11-30 (v6)** — B.6 accepted: truth/estimate/uncertainty separation; scalar traversability-uncertainty field; same grid and site-fixed frame with principle (not numeric values); three uncertainty sources with localization-impact constraint; evolving with observations; available at every planning invocation, not an automatic `J_sci` input; four anti-leakage rules. B.7 opened.
- **2026-11-30 (v7)** — B.7 accepted: static data-flow audit + **enforcing** runtime guard (prevention, not just logging); B2/B3 invariance defined as configuration equality + **controlled reference test** (estimator invariance in isolation, not step-by-step trace equality between natural runs) + independence audit; S3 audit with independent evidence per layer; two declared reproducibility levels (deterministic, statistical) with pre-declared comparison criteria and software/environment in the record; hybrid validation tool; design-time + per-run verification with run invalidation on blocking-test failure; two general constraints (failure invalidation, evidence preservation). **Review B closed at the design level**, with explicit non-implications: closure specifies the conditions of proof, not their satisfaction; implementation of verification mechanisms and empirical demonstration remain future work and are not automatically authorized.
