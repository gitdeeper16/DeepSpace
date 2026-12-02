# Review D — Resource Accounting

**Status:** Open — in progress
**Scope:** Resource units, hard limits, overrun policy, deferral conditions,
budget-exhaustion behavior, resumption mechanism.
**Last updated:** 2026-12-01

---

## D-1.2 — Documentary Finding: Meaning of `computational budget`

**Status:** Adopted (2026-12-01)

**Finding:** (D) Computational Budget is an operationally undefined concept
in the original manuscript.

### What is established documentarily

- `B_cmp_rem(t)` is the remaining computational budget.
- It is independent of the energy budget `B_pwr_rem(t)`.
- B3 uses it to govern the timing of replanning (gating and scheduling).
- The manuscript does **not** specify whether `B_cmp_rem(t)` represents
  Computational Work, Execution Resource, or both.

### What is NOT implied

- The six resource-consumption sources (mobility, sensing, localization,
  risk evaluation, planning, communication) do **not** determine the
  nature of the budget. They identify potential consumption sources,
  not the accounting unit or the type of balance that is decremented.
- RQ2 and H2 specify **what we want to evaluate**, not **how
  `B_cmp_rem(t)` is represented**.

### Consequence for design

If (D) is adopted, decomposing Computational Budget into Work and
Execution Resource becomes a **new design decision**, not a
retrospective interpretation of the original text.

### Binding constraint

The independence of the energy and computational budgets must be
preserved. `execution_resource_consumed` is **not** assumed to be the
same as energy consumption.

---

## D-1 / Observability — Preliminary Design Recommendation

**Status:** Adopted (2026-12-01)

### Recommendation

L4 shall record, independently:

- `work_consumed`: amount of computational work executed.
- `execution_resource_consumed`: amount of execution resource consumed.

Energy consumption remains recorded independently, in accordance with
the existing energy budget `B_pwr_rem(t)`.

### What this decision does NOT mean

- It does not mean that both measurements will be used together in
  `B_cmp_rem(t)`.
- It does not determine their units or their update mechanism.

### Experimental comparability constraint

Accounting and recording rules **must be identical between B2 and B3**,
including:

- definition of the measurements,
- timing of recording,
- rules for computing consumption,
- handling of recorded data.

Otherwise, a difference in accounting would become a confounder for
the B3 vs B2 comparison.

### Recording-cost caveat

The cost of recording must not be hidden. The cost of measurement and
monitoring should be distinguished from the cost of the planning
operations we want to evaluate, so that monitoring cost is not
attributed to the algorithm without distinction.

---

## Open items

| Item | Status |
|---|---|
| Operational function of `B_cmp_rem(t)` in B3 | Open — next |
| Representation (A/B/C/D from D-1) | Open — after function |
| Units of measurement | Open — later |
| Hard limits | Open — later |
| Overrun policy | Open — later |
| Deferral conditions | Open — later |
| Budget-exhaustion behavior | Open — later |
| Resumption mechanism | Open — later |

---

## Change Log

- **2026-12-01 (v1)** — D-1.2 adopted: (D) Computational Budget is an
  operationally undefined concept in the original manuscript.
  D-1 / Observability adopted as preliminary design recommendation:
  L4 records `work_consumed` and `execution_resource_consumed`
  independently, with identical rules across B2 and B3. Recording
  cost is distinguished from algorithm cost. Operational function
  of `B_cmp_rem(t)` remains open.

---

## D-1.5 — Preliminary Design Finding: Scope of Resource Efficiency

**Status:** Recommended for adoption (2026-12-01)

For H2, Resource Efficiency shall be assessed across two primary dimensions:

- **Energy Efficiency.**
- **Computational Efficiency.**

### Scope table

| Resource | Decision |
|---|---|
| Energy | Independent dimension in efficiency evaluation |
| Computational | Independent dimension in efficiency evaluation |
| Communication | Expenditure source, not an independent resource budget |
| Memory | Open; not conclusively absorbed into computational accounting |
| Thermal | Open; not conclusively absorbed into energy accounting |
| Time | Separate temporal dimension, outside the proposed Resource Efficiency scope |

### Methodological caveats

**Memory and thermal.** Memory shall not be considered part of computational
accounting, and thermal shall not be considered part of energy accounting,
as settled decisions. They may have accounting relations to these dimensions,
but Review C left them open. Review D preserves this openness and does not
close it.

**Time.** Time is outside the proposed Resource Efficiency scope. Its relation
to Mission Resource Margin remains subject to Review C's definition. It is not
decided here that time automatically enters that margin.

### What this decision does NOT determine

- The operational meaning of Computational Efficiency (Work vs Execution
  Resource vs both).
- The scheduling function of `B_cmp_rem(t)` in B3.
- Whether one or two computational budgets are needed.
- Units of measurement.
- Hard limits.
- Overrun policy.
- Deferral conditions.
- Budget-exhaustion behavior.
- Resumption mechanism.

### Change Log entry

- **2026-12-01 (v2)** — D-1.5 adopted: Resource Efficiency scope = Energy +
  Computational. Communication is an expenditure source, not a budget.
  Time is outside scope, relation to Mission Resource Margin open under
  Review C. Memory and thermal remain open under Review C, not absorbed
  into computational or energy accounting. Operational meaning of
  Computational Efficiency and scheduling function of `B_cmp_rem(t)`
  remain open.

---

## D-1.6.1 — Documentary Interpretation of "Computational"

**Status:** Documentary Finding (2026-12-01)

**Question:** Does the manuscript contain any evidence linking
`B_cmp_rem(t)` to computational work rather than to execution-resource
usage?

**Answer:** No. The manuscript contains no explicit link to
Computational Activity (number of operations), Computational Work
(amount of work executed), or Execution Resource (processor time or
share). The term "computational" remains generic throughout.

### Evidence from the manuscript

| Term | Occurrences | What it establishes |
|---|---|---|
| `computational` | 4 (lines 20, 41, 85, 111) | Generic "computational budget" / "computational efficiency" |
| `compute` | 0 | — |
| `operations` | 0 (only "operational" in unrelated context) | — |
| `work` | 0 (only "working title", "Working Draft", "Related Work") | — |
| `processor`, `CPU`, `runtime`, `latency`, `throughput` | 0 | — |
| `time` | 0 (only "execution of the scientific activity") | — |

### Relevant manuscript statements

- **Line 20:** "energy and computational resource constraints" — generic.
- **Line 41:** "B3 uses energy and computational budgets to govern the
  timing of replanning" — functional, not operational.
- **Line 85:** `"B_cmp_rem(t)": Remaining computational budget.` — generic.
- **Line 111:** "energy and computational efficiency" — generic.
- **Line 153 (TBD list):** "Resource units and consumption coefficients"
  — explicitly unresolved.

### Conclusion

The manuscript does **not** specify whether `B_cmp_rem(t)` measures
Computational Activity, Computational Work, or Execution Resource.
Any choice among these levels is a **new design decision**, not a
retrospective interpretation of the manuscript.

This finding is consistent with D-1.2 (D): Computational Budget is an
operationally undefined concept in the original manuscript.

### Change Log entry

- **2026-12-01 (v3)** — D-1.6.1 recorded: documentary finding that the
  manuscript does not link `B_cmp_rem(t)` to Computational Activity,
  Computational Work, or Execution Resource. The term "computational"
  remains generic. This confirms D-1.2 (D) and leaves the choice among
  (1)/(2)/(3) as a design decision, not a documentary extraction.

---

## D-1.6.5 — Relationship Between Evaluation Scope and Success Criteria

**Status:** Adopted (2026-12-01)

**Finding:** D-1.1 defines **what we evaluate** (Computational Work and
Execution Resource), not **how we judge success**. The success criterion
for H2 is a separate decision, addressed in D-1.6.4, and remains open.

### The distinction

| Item | What it defines | What it does not define |
|---|---|---|
| D-1.1 | Evaluation scope — both measures | Success criterion — how to judge |
| D-1.6.4 | Success criterion — how to judge | Evaluation scope — what to measure |

Evaluating two variables does **not** imply requiring simultaneous
improvement in both. They may be recorded and analysed independently,
with the success criterion set separately.

### Consequence

The choice among (أ)/(ب)/(ج) in D-1.6.4 remains **open**. Adopting (ب)
here does not commit us to any of those options.

### Change Log entry

- **2026-12-01 (v4)** — D-1.6.5 adopted: D-1.1 defines evaluation scope
  (what we measure), not success criteria (how we judge). The success
  criterion for H2 (D-1.6.4) remains open, independent of D-1.1.

---

## D-1.6.4 — Success Criterion for H2 (Provisional)

**Status:** Provisional adoption (2026-12-01)

**Decision:** (ج) — Evaluate `work_consumed` and
`execution_resource_consumed` as independent outcome measures, without
imposing a joint success criterion at this stage.

**Reason:** The operational meaning of Computational Efficiency has
not yet been settled (D-1.3 = D). Imposing a joint success criterion
now would precede the definition of the measures on which it would be
built.

**Scope of deferral:** This provisional decision does **not** mean that
improvement is not required in H2. It means that the success criterion
is deferred until the operational measures are clarified.

**Binding constraint:** H2 cannot be considered ready for confirmatory
testing before a clear operational criterion for improvement and
non-degradation is defined.

**Return obligation:** D-1.6.4 must be revisited after D-1.6
(Operational function of `B_cmp_rem(t)`) and D-1 (Representation) are
settled.

### Change Log entry

- **2026-12-01 (v5)** — D-1.6.4 adopted provisionally: (ج) — evaluate
  `work_consumed` and `execution_resource_consumed` as independent
  outcomes, without a joint success criterion at this stage. Deferral
  is bounded: H2 cannot be considered confirmatory-ready before a
  clear operational criterion is defined. D-1.6.4 must be revisited
  after D-1.6 and D-1 are settled.

---

## D-1.6.6 — Conceptual Basis: Work vs Execution Resource

**Status:** Conceptual Finding (2026-12-01)

**Source:** Literature on computing resource accounting (NIST), embedded
systems (CPU accounting for multicore), and space autonomy (NASA CASPER,
NASA Robotics Roadmap, NASA High Performance Spaceflight Computing).

### Distinction established

| Concept | Question it answers | Not equivalent to |
|---|---|---|
| Computational Work | How much computational work did the task perform? | Resource consumption |
| Execution Resource Consumption | How much execution capacity did the task consume? | Work performed |
| Execution Time | How long did the task take? | Resource consumption (directly) |

The three are related but distinct. A program can consume high processor
time without producing useful work (NIST example). Execution time is
affected by waiting, contention, and scheduling, not only by work.

### Relationship

```

Computational Work (work to be done)
↓
executed on a platform under operational conditions
↓
Execution Resource Consumption (resource consumed)
↓
affected by processor, scheduling, contention, memory, parallelism

```

Work may remain constant while execution resource varies, and vice versa.

### Consequence for DeepSpace

- `work_consumed` and `execution_resource_consumed` measure different
  things. Recording both is conceptually well-founded.
- The literature does **not** justify merging them into a single metric.
- The literature does **not** require both to be enforced as binding
  constraints.
- The literature **does** reveal a functional difference:
  - **Work Constraint**: limits the amount of computational work.
  - **Execution Resource Constraint**: limits consumption of execution
    capacity, protecting the processor's availability to other functions.

In an autonomous rover, this difference is important: work may be
acceptable in size, but its execution at a particular moment may compete
with other priority functions. An execution-resource constraint protects
against this; a work constraint limits the amount.

### Binding conclusion

Options (1) and (2) are **not** alternative definitions of the same thing.
They are **different constraints**, each with an independent engineering
justification. Which one B3 should control — and whether it needs both —
remains a **design decision in Review D**, not a fact extracted from the
literature alone.

### Change Log entry

- **2026-12-01 (v6)** — D-1.6.6 recorded: conceptual distinction between
  Computational Work and Execution Resource, supported by NIST, NASA
  CASPER, and embedded-systems literature. The two are different
  constraints, not alternative definitions. The choice among (1)/(2)/(3)
  in D-1.6 remains a design decision. Review D remains open.

---

## D-1.6 — Operational Function of `B_cmp_rem(t)`

**Status:** Provisional adoption (2026-12-01)

**Decision:** (2) — Execution Resource Constraint.

> B3 shall use `B_cmp_rem(t)` to constrain execution-resource
> consumption. Computational Work shall remain an independently
> recorded and evaluated quantity, but shall not constitute a separate
> mandatory hard constraint unless a distinct design justification is
> established.

### Reason

- The function of `B_cmp_rem(t)` in B3 is to make planning and
  replanning decisions aware of remaining resources.
- The constraint most directly connected to this function is preventing
  execution-resource consumption beyond the available budget.
- `work_consumed` remains an independent measurement, used for
  evaluation, but not converted automatically into a second mandatory
  hard constraint.

### Why not (3) at this stage

Imposing two independent constraints introduces two distinct
enforcement authorities (Work Constraint and Execution Resource
Constraint). This adds design complexity that the current evidence
does not require. A binding constraint should not be added merely
because the corresponding measurement is recorded.

### Scope of this provisional decision

This adoption does **not** determine:

- What "execution resource" means operationally (CPU time, CPU
  share/capacity, or another metric).
- The unit of measurement or the update rule for `B_cmp_rem(t)`.
- Enforcement thresholds or deferral conditions.

These remain open and must be addressed in subsequent decisions.

### Change Log entry

- **2026-12-01 (v7)** — D-1.6 adopted provisionally: (2) — Execution
  Resource Constraint. B3 uses `B_cmp_rem(t)` to constrain execution-
  resource consumption. `work_consumed` remains independently recorded
  and evaluated but does not become a mandatory hard constraint.
  Operational meaning of "execution resource", units, thresholds, and
  update rules remain open.

---

## D-1.6.7 — Operational Meaning of Execution Resource (Provisional)

**Status:** Provisional Design Recommendation (2026-12-01)

**Recommendation:** CPU Share/Capacity is the preferred operational
candidate for the Execution Resource constraint in B3, because it
directly addresses the allocation of available processing capacity and
the preservation of processing availability for other onboard functions.

### What this decision establishes

- CPU Share/Capacity is the primary candidate for defining Execution
  Resource in B3.
- CPU Time remains a distinct accounting measure and may be retained as
  an independent evaluation quantity if the evaluation requires it, but
  it is not the currently preferred hard constraint.
- `work_consumed` does not become a mandatory hard constraint.

### What this decision does NOT establish

- No unit of measurement.
- No reference processing capacity against which the share is computed.
- No measurement interval.
- No maximum threshold.
- No update rule for `B_cmp_rem(t)`.

### Technical caveat

CPU Share and CPU Capacity should not be equated without an operational
definition. Measuring the share will later require specifying:

- the reference processing capacity against which the share is computed,
- the time interval over which the share is measured,
- how acquisition is counted when the processor is shared among multiple
  processes.

These are not cosmetic details: the meaning of the share may change with
the interval and the reference capacity.

### Caveat on the literature

The CASPER example supports attention to processor share, but it does not
by itself determine the measure DeepSpace should adopt. The general
reference to resource management in the NASA Robotics Roadmap is
supporting context, not direct evidence for choosing CPU Share.

### Change Log entry

- **2026-12-01 (v8)** — D-1.6.7 recorded as preliminary recommendation:
  CPU Share/Capacity is the preferred candidate for the Execution
  Resource constraint in B3. CPU Time remains a distinct measure, not
  the preferred hard constraint. `work_consumed` does not become a
  mandatory constraint. Units, reference capacity, measurement interval,
  thresholds, and update rules remain open. D-1.6.7 does not close
  Review D.
