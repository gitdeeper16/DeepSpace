# Review A — Baseline Architecture

**Status:** Partially Closed (A.1, A.2, A.3, A.5, A.7 accepted; A.4 open; A.6 accepted in principle)
**Scope:** L1-L5, B0-B3, shared planner, B0 definition, L4 policy, four-state falsification, decision vs algorithm separation.
**Last updated:** 2026-11-30

---

## Open Decisions

| ID | Decision | Status |
|---|---|---|
| A.1 | Adopt five-layer architecture (L1-L5) | **Accepted — Architectural Decomposition Only** |
| A.2 | Baseline matrix B0-B3 | **Accepted (corrected)** |
| A.3 | Shared planner engine with flags | **Accepted — Shared Planning Framework, not one identical execution path** |
| A.4 | Precise B0 definition | **Pending — Bounded by Review B state-model decisions** |
| A.5 | L4 constrains policy vs execution | **Accepted — L4 enforces hard limits + exposes state; L3-Policy owns scheduling** |
| A.6 | Four-state falsification framework | **Accepted in principle — all sub-decisions (A.6.1–A.6.5) recorded; pending Review F statistical alignment** |
| A.7 | Decision mechanism vs algorithm separation | **Accepted — subject to Review D policy specification** |

---

## A.1 — Five-Layer Architecture (L1–L5)

**Status:** Accepted — Architectural Decomposition Only.

| Layer | Responsibility |
|---|---|
| L1 | Environment & Rover Dynamics |
| L2 | Localization & Uncertainty Estimator |
| L3 | Mission Planner / Replanner |
| L4 | Resource Accounting & Throttling |
| L5 | Safety & Constraint Validation |

### Methodological constraints

1. **L4 vs L3 separation is architectural, not experimental.** Resource accounting exists in B2 and B3; the experimental distinction is the resource-aware Gating/Scheduling mechanism, owned by L3-Policy.
2. **L5 is a common safety framework.** Identical rules across B0–B3; baseline differences arise only from L5's inputs.
3. **L2 and L3 remain informationally separated.** L3 may consume L2 outputs through declared interfaces, but must not access ground-truth state or introduce undeclared channels.

### Scope of "Accepted"

Layer decomposition and responsibility assignment are frozen. Interface contracts and internal contents remain subject to their respective reviews.

---

## A.2 — Baseline Matrix B0–B3

**Status:** Accepted with corrections.

| Baseline | Planning | Localization Uncertainty | Resource Control |
|---|---|---|---|
| **B0** | Static mission plan | No explicit use | No gating |
| **B1** | Interactive replanning | Does not explicitly use `Sigma_hat_loc` | Passive resource recording |
| **B2** | Interactive replanning | Explicitly uses `Sigma_hat_loc` | Records consumption and overruns; no budget gating |
| **B3** | Same planner as B2 | Same uncertainty information as B2 | Resource-aware gating and scheduling |

### Comparison invariants

1. No EKF imposed on B1 (deferred to Review B).
2. No merging of `Sigma_hat_loc` and `Sigma_trv`.
3. Shared planner, utility, and risk between B2 and B3.
4. No additional baselines.
5. B3 is not "the full system."

### Corrections applied

- **(Rejected)** Mandatory EKF for B1.
- **(Rejected)** Fusing `Sigma_hat_loc` with `Sigma_trv`.
- **(Rejected)** Active resource accounting at B2.

Incremental ablation: B1−B0 (interactive replanning); B2−B1 (explicit localization-uncertainty use); B3−B2 (resource-aware Gating/Scheduling).

---

## A.3 — Shared Planning Framework with Flags

**Status:** Accepted — Shared Planning Framework, not one identical execution path.

### Decision

- **B0** runs in **Static-Plan Mode**, structurally outside the interactive loop.
- **B1, B2, B3** run in **Interactive Mode**, sharing the same planning/replanning loop.

B0 is not "interactive replanning with the trigger disabled."

### Shared components

| Component | B0 | B1 | B2 | B3 |
|---|---|---|---|---|
| Mission representation | shared | shared | shared | shared |
| Target evaluation | static-plan rules | interactive | interactive | interactive |
| Replanning trigger | absent | interactive | interactive | interactive |
| Explicit `Sigma_hat_loc` input | no | no | yes | yes |
| Resource accounting | basic recording | recording | recording + overruns | recording + overruns |
| Resource-aware gating | no | no | no | yes |

B0's resource-recording scope is subject to A.4 and Review D.

### Flags

| Flag | B0 | B1 | B2 | B3 |
|---|---|---|---|---|
| `INTERACTIVE_REPLANNING` | 0 | 1 | 1 | 1 |
| `LOCALIZATION_UNCERTAINTY_INPUT` | 0 | 0 | 1 | 1 |
| `RESOURCE_ACCOUNTING` | 1* | 1 | 1 | 1 |
| `RESOURCE_GATING` | 0 | 0 | 0 | 1 |

\* B0's `RESOURCE_ACCOUNTING` semantics deferred to A.4 and Review D.

### Flag-binding constraint

Flags are bound to specific interfaces, owners, and declared consumers. Components not declared as consumers may not branch on a flag. Flags are not free configuration variables.

### Safeguard invariants — B2 vs B3

Identical between B2 and B3: planning engine, all inputs (including `Sigma_hat_loc`), scientific utility, risk evaluation, safety rules (via L5), resource accounting. The only difference is resource-aware Gating/Scheduling, owned by L3-Policy.

### What A.3 does not decide

Planner↔accounting interface (A.5); planner algorithm internals (A.7); B0's resource-recording scope (A.4, Review D).

---

## A.4 — Precise B0 Definition

**Status:** Pending — Bounded by Review B state-model decisions.

### Explicit non-assumptions

- Dead Reckoning is NOT adopted as B0's implementation choice at this stage.
- B0's resource-recording scope is NOT fixed here (depends on A.3 and Review D).

### Scope when addressed

A.4 will specify B0's state model, localization mechanism, static-plan specification, the precise meaning of "no gating" in B0, and the precise scope of B0's `RESOURCE_ACCOUNTING`.

### Bounding condition

A.4 cannot be resolved before the state-model question in Review B is at least scoped. Hard dependency.

---

## A.5 — L4 Resource Constraints and L3 Decision Policy

**Status:** Accepted — subject to Review D enforcement and scheduling details.

### Division of authority

- **L4 — Resource Accounting & Throttling**: maintains authoritative resource state, accounts for actual consumption, exposes applicable resource constraints through a declared interface, and may **enforce explicitly defined hard resource limits at the resource-execution boundary**.
- **L3 — Decision Policy**: consumes L4's resource state and constraint information through its decision policy, and decides whether planning/replanning operations are **executed, deferred, or rejected**.

L4 does **not** select scientific targets, modify planning objectives, or alter the planning algorithm. L4 is not "a data source only" — it holds accounting and enforcement authority — but it is also not a second Policy that competes with L3.

### Two distinct functions

1. **Resource enforcement (L4).** L4 verifies mandatory hard resource limits and blocks an operation that would violate an approved mandatory constraint. Protection authority, not plan-selection authority.
2. **Resource-aware scheduling (L3-Policy).** L3-Policy uses L4's information to decide whether planning is executed *now* or deferred. The experimental distinction between B2 and B3.

### Distribution across B2 and B3

| Function | B2 | B3 |
|---|---|---|
| Accounting in L4 | yes | yes |
| Resource-state update | yes | yes |
| Constraint-information emission | yes | yes |
| Budget used for deferral decisions | no | yes |
| Resource-aware scheduling | no | yes |
| Scientific plan selection | L3 | L3 |

**Important:** any mandatory hard resource constraints, if defined, must be **identical** between B2 and B3. Otherwise an additional difference in safety or execution is introduced, and the isolation of the scheduling-policy effect is broken. Accounting rules are also identical.

### Interface direction

L4 → (Resource State + Constraint Information) → L3-Policy → (Authorized Decision) → Execution Interface, which executes the authorized decision and records actual consumption and outcome.

### Acceptance formula

> L4 (Resource Accounting & Throttling) shall maintain the authoritative resource state, account for actual resource consumption, and expose applicable resource constraints through a declared interface. L3 (Mission Planner / Replanner) shall consume this information through its decision policy to determine whether planning or replanning operations are executed, deferred, or rejected. L4 may enforce explicitly defined hard resource limits at the resource-execution boundary, but it shall not independently select scientific targets, modify planning objectives, or alter the planning algorithm. Resource-aware scheduling decisions distinguishing B3 from B2 shall remain within the L3 decision policy. The same mandatory hard resource constraints and accounting rules shall apply across B2 and B3. B2 shall record resource state without budget-based scheduling, whereas B3 shall use that state to implement resource-aware gating and scheduling.

### Deferred to Review D

Resource units, definition of hard limits, overrun policy, deferral conditions, budget-exhaustion behavior, and resumption mechanism are fixed in Review D and are **not** decided here.

---

## A.6 — Four-State Falsification Framework

**Status:** Accepted in principle — all sub-decisions (A.6.1–A.6.5) recorded. Not fully closed pending Review F statistical alignment.

### The four states

1. **Supported** — statistical evidence, under the pre-specified test, in the direction predicted by the hypothesis, with preconditions satisfied.
2. **Unsupported** — insufficient evidence to support the hypothesis, with no statistically significant evidence in the opposite direction.
3. **Falsified within tested conditions** — statistically significant evidence opposite to the hypothesis's prediction, within the tested regime.
4. **Inconclusive** — insufficient evidence to classify into any of the above.

Strict distinctions: absence of evidence ≠ evidence of absence; a wide CI that cannot exclude meaningful effects does not license Inconclusive; equivalence/non-inferiority require pre-specified margins.

### A.6.1 — Decision rule per hypothesis

**Status:** Accepted with modification.

Binding once Review F fixes tests, significance, multiple-comparison correction, sample sizes/power. CI covering zero is not sufficient for Inconclusive; the rule distinguishes (a) absence of evidence, (b) wide interval not excluding meaningful effects, (c) evidence for the opposite effect. Equivalence/non-inferiority require pre-specified margins.

### A.6.2 — Scope of "tested conditions"

**Status:** Accepted.

\[
\mathcal{C} = (\text{Scenario},\ \text{Parameter Set},\ \text{Resource Range})
\]

recorded in `preregistration.md` with configuration version identifiers. Falsification verdicts may not be generalized beyond this set.

### A.6.3 — Handling of "Inconclusive"

**Status:** Accepted.

Terminal verdict. No automatic follow-up. Subsequent experiments registered independently. No retroactive merging without pre-registration.

### A.6.4 — Per-Hypothesis Aggregation Rules

**Status:** Accepted with modification.

#### No universal worst-case rule

No currently approved hypothesis carries a universal across-scenario claim. Worst-case shall therefore not be imposed as a universal aggregation rule.

#### Hypothesis claim types

| Hypothesis | Comparison | Claim type (per `Hypothesis Comparison Alignment v0.1`) | Aggregation |
|---|---|---|---|
| H1 | B2 − B1 | Effect of explicit localization uncertainty on scientific utility | Average-effect |
| H2 | B3 − B2 | Resource efficiency with preservation of scientific utility and safety | Average-effect for resource; independent non-degradation for `J_sci` and `R_safe` |
| Secondary | B3 − B0 | Overall system performance | Descriptive secondary comparison, not a separate confirmatory hypothesis |

#### H1 — B2 vs B1

The approved claim is that explicit use of `Sigma_hat_loc` improves `J_sci`. There is no requirement in the approved wording that the improvement hold in every scenario individually.

- Primary verdict: based on paired differences across the pre-specified comparison units.
- An independent scenario-level verdict is computed for each scenario.
- A scenario-level `Falsified within tested conditions` may co-exist with an overall `Supported`, if the overall comparison under the protocol supports it. This is not concealment — scenario results remain independently reported.

#### H2 — B3 vs B2

H2 contains two linked claims:
- Improved resource efficiency.
- Preservation of `J_sci` and `R_safe` within pre-specified non-degradation margins.

Both must be satisfied simultaneously:
- evidence of improved resource efficiency,
- satisfaction of non-degradation requirements for `J_sci` and `R_safe`.

Success in one shall not compensate for failure in the other.

#### Aggregation levels

| Level | Rule |
|---|---|
| Scenario-level | Independent verdict for each S0–S5 |
| Overall H1 | Average-effect across the pre-specified experimental population |
| Overall H2 | Average-effect for resource, with independent non-degradation conditions |
| Worst-case | Complementary robustness analysis identifying the worst scenario — not the default overall rule |

Overall verdicts remain bounded by the population of tested conditions defined in pre-registration; they do not become claims of general validity beyond the experimental scope.

#### Acceptance formula

> Scenario-level verdicts shall be reported independently for all tested scenarios. Overall hypothesis verdicts shall follow the estimand and scope of each hypothesis rather than a universal worst-case aggregation rule. H1 shall use an average-effect aggregation across the pre-specified experimental population of tested conditions, with scenario-specific verdicts reported separately. H2 shall use an average-effect assessment for resource efficiency, subject to independently evaluated non-degradation requirements for scientific utility and safety. Improvement in resource efficiency shall not compensate for unacceptable degradation in either requirement. Worst-case scenario analysis shall be reported as a complementary robustness assessment and shall not replace the primary aggregation rule unless a hypothesis explicitly makes a universal across-scenario claim.

### A.6.5 — Relationship to Review F

**Status:** Accepted.

A.6 defines states and classification logic; Review F defines tests, sample sizes, CIs, MPE, power, significance, multiple-comparison correction. `preregistration.md` contains the final conversion table.

### What remains for Review F

- Precise mathematical definition of the experimental population and estimand.
- How paired differences are aggregated.
- Scenario weights, if required (not assumed equal by default).
- Numerical non-degradation margins.
- Non-inferiority / equivalence tests as appropriate.

A.6 is **not fully closed** until these are fixed with Review F.

---

## A.7 — Decision Mechanism vs. Algorithm Separation

**Status:** Accepted — subject to Review D policy specification.

### Three-level separation

1. **Algorithm** — how planning options are generated and ranked.
2. **Policy** — when planning or replanning is permitted, deferred, or gated.
3. **Execution** — how the decided action is carried out.

A.7 constrains (1) and (2). Execution belongs to later reviews.

### Shared planning algorithm (B2 and B3)

Both B2 and B3 use the same algorithm: evaluate targets, consume `Sigma_hat_loc`, evaluate risk, generate options, rank via the approved utility function and risk mechanism. The algorithm does not change between B2 and B3.

### Decision mechanism / Policy

| Decision aspect | B2 | B3 |
|---|---|---|
| Consumes resource information | records | records + uses |
| Checks budget before planning | no | yes |
| Permits/defers planning based on budget | no | yes |
| Modifies planning algorithm | no | no |

In B2, budget constraints never block planning; overruns are recorded. In B3, the policy uses remaining budget to decide *when* planning is permitted or deferred, per Review D rules.

### Experimental-isolation condition

\[
\text{Algorithm}_{B2} = \text{Algorithm}_{B3}, \qquad \text{Inputs}_{B2} = \text{Inputs}_{B3}
\]

with \(\text{Policy}_{B2} \neq \text{Policy}_{B3}\).

This means the algorithm and its inputs are identical in **definition and source** at each call; the timing of the call is the intended effect of Gating/Scheduling. Differing call timing is the treatment, not a confound, and must be instrumented (per-call logging of inputs, outputs, and policy decision).

### What A.7 forbids

- A different planning algorithm in B3.
- A modified utility function in B3.
- A modified risk-evaluation mechanism in B3.
- Additional uncertainty information in B3 not available in B2.
- Different safety rules between B2 and B3.
- Embedding Gating inside the planning algorithm in a way that makes its effect inseparable from the algorithm.

### Deferred to Review D

Permit/defer conditions, budget thresholds, resource-exhaustion behavior — fixed in Review D, not here. A.7 fixes the separation, not the policy contents.

### Acceptance formula

> B2 and B3 shall use the same planning and replanning algorithm, with identical algorithmic inputs, scientific utility formulation, risk-evaluation mechanism, and safety constraints. The sole intended architectural difference is the resource-aware decision policy introduced in B3, which consumes resource-accounting information to gate or schedule planning and replanning operations. B2 records resource consumption and overruns without using resource budgets to constrain planning decisions. B3 applies resource-aware gating and scheduling without modifying the underlying planning algorithm.

---

## Review A — Open Items

| ID | Decision | Blocking dependency |
|---|---|---|
| A.4 | Precise B0 definition | **Bounded by Review B state-model decisions** |
| A.6 | Four-state falsification framework | Accepted in principle — pending Review F statistical alignment |

**Review A is NOT closed.** A.1, A.2, A.3, A.5, A.7 are accepted. A.4 is bounded by Review B. A.6 is accepted in principle with all sub-decisions recorded. Implementation and simulation must not begin until A.4 is resolved and A.6 is aligned with Review F.

---

## Change Log

- **2026-11-30 (v1)** — A.1 accepted (provisional). A.2 accepted with three corrections. A.4 pending.
- **2026-11-30 (v2)** — A.1 → "Architectural Decomposition Only"; A.4 bounded by Review B; L2/L3 clause rewritten. A.6 opened.
- **2026-11-30 (v3)** — A.6.1–A.6.5 recorded. A.6.1 and A.6.4 accepted with modification. A.6.2, A.6.3, A.6.5 accepted.
- **2026-11-30 (v4)** — A.3 accepted as Shared Planning Framework, not one identical execution path. B0 in static-plan mode. Four flags with binding constraint. Safeguard invariants for B2↔B3 fixed.
- **2026-11-30 (v5)** — A.7 accepted as Decision Mechanism vs. Algorithm Separation, subject to Review D. Three-level separation recorded. Deferral-timing identified as treatment, not confound, with per-call instrumentation. Policy contents deferred to Review D.
- **2026-11-30 (v6)** — A.5 accepted as L4 Resource Constraints and L3 Decision Policy. Two L4 functions recorded (enforcement vs scheduling). L4 not reduced to data source; not competing with L3 on plan selection. Mandatory hard constraints and accounting rules identical across B2 and B3.
- **2026-11-30 (v7)** — A.6.4 accepted with modification: **per-hypothesis aggregation rules** recorded. No currently approved hypothesis carries a universal across-scenario claim, so worst-case is rejected as a universal rule. H1 uses average-effect; H2 uses average-effect for resource with independent non-degradation for `J_sci` and `R_safe`; worst-case is a complementary robustness analysis only. Secondary B3−B0 comparison is descriptive, not confirmatory. A.6 status updated to "Accepted in principle — all sub-decisions recorded; pending Review F statistical alignment."
