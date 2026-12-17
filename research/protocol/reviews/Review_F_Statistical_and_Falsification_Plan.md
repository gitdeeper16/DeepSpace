# Review F — Statistical and Falsification Plan

**Status:** Scope Definition — Q1 LOCKED; Q2 CLOSED; Q3 LOCKED
**Date:** 2026-12-01
**Canonical file:** docs/protocol/reviews/Review_F_Statistical_and_Falsification_Plan.md
**Note:** This file supersedes any earlier file named Review_F_Statistical_Plan.md.
        Only this path is authoritative for Review F.

## 0. Phase Purpose
This phase converts RQ2 into adjudicable claims. It is NOT an execution,
analysis, or pre-registration phase. The sequence is:

    Research Question -> Claims -> Outcomes -> Falsification -> Statistical Decisions

## 1. Research Question (reference)
RQ2: How does the computational and energy cost of uncertainty estimation
affect autonomous mission replanning under fixed resource budgets?

## 2. Question Status Board

| ID | Question | Status |
|----|----------|--------|
| Q1 | Claims and Hypotheses | LOCKED |
| Q2 | Primary and Secondary Outcomes | CLOSED (measurement layer only) |
| Q3 | Falsification Conditions | LOCKED — Verified |
| Q4 | Statistical Decisions | Not started |
| **Review F (overall)** | **Overall review status** | **ON HOLD — Pending Mission Design** |

## 3. Q1 — Claim Map (LOCKED)

| ID | Comparison | Type | Directional Claim |
|----|------------|------|-------------------|
| H1 | B2 vs B1 | Primary (confirmatory) | Explicit integration of localization uncertainty improves Scientific Utility without violating safety constraints. |
| H2 | B3 vs B2 | Primary (confirmatory) | Resource-Aware Gating/Scheduling improves BOTH energy efficiency AND computational efficiency, while maintaining Scientific Utility and safety within pre-specified non-degradation margins. |
| S1 | B3 vs B0 | Secondary (descriptive, end-to-end) | End-to-end comparison of the final system against the baseline. Not used for confirmatory accept/reject decisions. |

### Q1 Locked Conventions
- H1 and H2 are directional; each carries an embedded acceptance condition
  (improvement AND constraint satisfaction). Rejection occurs if either part fails.
- H2 requires improvement on BOTH energy and computational efficiency; improvement
  on only one dimension does not satisfy H2.
- Safety constraints (H1) and non-degradation margins (H2) are acceptance
  conditions inside the hypotheses, not separate hypotheses.
- S1 (B3 vs B0) is a descriptive end-to-end comparison, not a confirmatory test.
- No new hypotheses are added at this stage.

## 4. Q2 — Outcomes (CLOSED at measurement layer)

Q2 defines the identity and conceptual role of outcomes. It does NOT define
detailed operational definitions, measurement units, aggregation rules,
or acceptance thresholds. Those belong to later stages.

### 4.1 Measurement Discipline (locked convention)
Three distinct layers must not be conflated:

1. Outcome Measurement  — the quantity actually measured (quantitative or categorical).
2. Acceptance Criterion — the pre-specified rule the measurement is compared against.
3. Acceptance Decision  — the resulting verdict (satisfied / not satisfied).

Q2 defines Layer 1 only. Layers 2 and 3 belong to later stages.
Outcomes are NOT to be reduced to pass/fail at the measurement stage.

### 4.2 Outcome Map (measurement layer, locked)

| Claim | Primary Outcomes | Constraint Outcomes |
|-------|------------------|---------------------|
| H1 (B2 vs B1) | Scientific Utility | Safety |
| H2 (B3 vs B2) | Energy Cost + Computational Cost | Scientific Utility + Safety |

### 4.3 Variable Role Note (locked)
- Scientific Utility appears in BOTH H1 and H2, but with different roles:
  - In H1: primary outcome, expected to improve.
  - In H2: constraint outcome, expected NOT to degrade beyond a pre-specified margin.
- This is a difference in role within the claim, NOT a difference in variable identity.

### 4.4 S1 Handling (locked convention)
S1 (B3 vs B0) is recorded here as a descriptive end-to-end row only. It carries
no acceptance criteria and does not enter falsification logic. Its variables
(Utility, Safety, Energy, Compute) are reported descriptively in the results
narrative, not tested against pre-specified verdict rules.

## 5. Explicit Non-Actions (this phase)
- No sample size selection.
- No significance level selection.
- No statistical test selection.
- No acceptance thresholds yet.
- No operational definitions or measurement units yet.
- No simulation execution.
- No data collection.
- No final pre-registration.

## 6. Constraints
- Do not convert outcomes into verdicts before Q3 (Falsification) and
  subsequent stages are defined.
- Q1 LOCKED and Q2 CLOSED do not authorize any downstream execution.

## 7. Next Step
Q3 (Falsification Conditions) is LOCKED. Its falsification logic for H1 and H2
is defined in Section 8 and verified.

Q3 initially addresses logical falsification conditions only.
Operational definitions and criteria remain unresolved and must be addressed
before any falsification decision can be operationally applied.
Statistical test selection and statistical decision rules remain deferred
to Q4.

S1 does not enter Q3. No numerical thresholds, sample sizes, or statistical
tests are fixed in Q3.

## 8. Q3 — Falsification Conditions (LOCKED — Verified)

### 8.1 Rejection Rule (locked)
Disjunctive rejection: any single falsification condition is sufficient to
render the associated claim unsupported. This follows from the compound
nature of H1 and H2, whose acceptance requires ALL of their constituent
conditions to hold.

### 8.2 H1 — B2 vs B1

| ID   | Falsification Condition |
|------|--------------------------|
| F1.1 | The results do not support the claimed improvement in Scientific Utility. |
| F1.2 | A required safety condition is not satisfied. |

### 8.3 H2 — B3 vs B2

| ID   | Falsification Condition |
|------|--------------------------|
| F2.1 | The results do not support the claimed improvement in energy efficiency. |
| F2.2 | The results do not support the claimed improvement in computational efficiency. |
| F2.3 | The Scientific Utility non-degradation condition is not satisfied. |
| F2.4 | A required safety condition is not satisfied. |

### 8.4 Independence of F2 Conditions (locked)
F2.1 through F2.4 are independent. No condition requires prior satisfaction
or prior failure of any other condition. In particular, F2.3 and F2.4 are
sufficient on their own to render H2 unsupported, without requiring prior
demonstration of improvement in energy or computational efficiency.

### 8.5 Measurement Failure (locked convention)
Failure to measure an outcome is NOT a falsification condition. It is
classified separately as "Inconclusive / Not Adjudicable" and its handling
is deferred to a later stage. It does not enter Q3's falsification logic.

### 8.6 Safety Terminology (locked)
The phrase "Failure to satisfy a safety condition" is used in Q3, rather than
"Safety violation", because no operational threshold or rule has yet been
fixed.

### 8.7 S1 (locked)
S1 (B3 vs B0) does not enter Q3. No falsification conditions are defined for
S1, and it does not participate in any accept/reject decision for H1 or H2.

### 8.8 Q3 Explicit Non-Actions
- No numerical thresholds.
- No sample sizes.
- No statistical tests.
- No operational definitions.
- No acceptance criteria.
- No treatment of measurement failure beyond classifying it as
  "Inconclusive / Not Adjudicable".

### 8.9 Q3 Boundary Note
Q3 defines the logical structure of falsification only. Applying this logic
operationally requires Operational Criteria that have not yet been fixed.
The location of those Operational Criteria (whether in a dedicated stage or
in Q4) remains undecided and is NOT settled by this section.

## 9. V-consistency Rule (status consistency of Q1–Q4)

### 9.1 Purpose
This rule ensures that the status of each phase (Q1–Q4) is recorded
consistently across the canonical Review F file. It addresses a documented
failure mode observed during scope definition, in which a phase status was
updated in one location while remaining unchanged in another.

### 9.2 Scope
This rule applies to the canonical file only:
  docs/protocol/reviews/Review_F_Statistical_and_Falsification_Plan.md
Archived files and stubs are not operational references and are not subject
to this rule.

### 9.3 Status Consistency
Any change to the status of Q1–Q4 must be reflected consistently in ALL
relevant locations and references throughout the canonical file, including
(where applicable, but not limited to):
- the Status header,
- the Question Status Board (Section 2),
- section titles (e.g., Section 8 title),
- transition notes (e.g., Section 7 Next Step),
- constraint statements that reference phase status.

### 9.4 Cross-Section Verification
Verification MUST NOT be limited to the Question Status Board. A status
change is considered verified only after every relevant location listed in
9.3 has been checked and found consistent.

### 9.5 Update Verification
No new phase status is declared as adopted until the cross-section
verification in 9.4 has been performed and its outputs recorded.
A successful textual replacement (e.g., count == 1 in a script) is NOT,
on its own, sufficient evidence that all status references are consistent
throughout the canonical file.

### 9.6 No Implicit Authorization
A change of phase status does NOT authorize automatic transition to another
phase, nor does it authorize execution, data collection, or pre-registration.
Such authorization requires a separate explicit decision.

### 9.7 Non-Scope
This rule does not add new phases, new hypotheses, new outcomes, new
falsification conditions, or new statistical decisions. It governs
documentation consistency only.

## 10. Operational Criteria

### 10.0 Writing and Adoption Rules

**Rule 1 — Result-neutral specification.**
Each operational definition specifies WHAT is measured and HOW, without
presupposing the direction or value of the result. Definitions may not be
phrased in a way that anticipates superiority of any variant (B0–B3).

**Rule 2 — No post-hoc adjustment to favor acceptance.**
A definition may not be revised after adoption on the grounds that the
resulting measurements made H1 or H2 harder to support. Revisions are
permitted only to correct methodological defects, and require a full review
cycle with the reason recorded.

**Rule 3 — Minimum content.**
Every operational definition specifies at least:
  (a) what is measured,
  (b) how it is measured (instrument, unit, procedure),
  (c) the measurement scope (time window, validity conditions, context).

**Rule 4 — Separation from acceptance and decision.**
Operational definitions may specify measurement-validity boundaries
where necessary, but must not establish acceptance thresholds,
non-degradation margins, or statistical decision rules. These belong
to the appropriate subsequent decision stage.

**Rule 5 — Independent applicability.**
Each operational definition must be applicable on its own, without relying
on an implicit definition of another variable. Cross-variable dependencies
are checked in 10.5, but should not be introduced implicitly.

**Rule 6 — Documentation and revision log.**
Material revisions to or withdrawals of previously reviewed definitions
must be recorded briefly, including the affected variable, the reason for
the change, and the resulting status. Rejected exploratory drafts need not
be retained in the canonical file.

**Rule 7 — Staged adoption.**
Adoption proceeds through two distinct stages:
  1. Textual Approval — explicit approval of the definition text for
     insertion into the file.
  2. Formal Closure — formal adoption of the definition after insertion
     and after V-consistency verification of the insertion.
A passing V-check does not replace the explicit approval decision; it
verifies the documentation integrity on which the closure is based.

**Rule 8 — Explicit non-scope.**
Every operational definition must explicitly state what it does not
measure, represent, or include. Its non-scope must be sufficiently clear
to prevent unintended expansion or conflation with other variables.

### 10.1 Scientific Utility

#### Conceptual subject
Scientific Utility concerns the degree to which the mission's pre-specified
scientific objectives are attained. The unit of measurement is the
mission-level attainment, with the individual objective retained as a
potential unit of analysis.

The phrase "mission's pre-specified scientific objectives" refers to a
common, fixed reference objective set, identical across B0–B3. The scientific
objectives are specified before the experiment and remain fixed across all
experimental variants (B0–B3). Objectives are not redefined per variant.

#### What is measured
- Degree of attainment of each scientific objective in the pre-specified
  objective set.
- A mission-level aggregate, computed from individual objectives
  (aggregation rule to be defined under How is it measured).

#### How is it measured — Measurement mechanism

##### Measurement specification (per objective)

Each scientific objective in the reference set has a measurement specification
defined before the experiment. The specification consists of five mandatory
elements.

| Element | Content |
|---------|---------|
| 1. Instrument / Source | The instrument or data source and its relevant specifications. |
| 2. Unit / Representation | The unit or representation in which the value is recorded. |
| 3. Measurement Procedure | The steps that produce the value from the instrument or source. |
| 4. Measurement Conditions | Measurement timing, measurement window, and operating conditions. |
| 5. Validity Conditions | The conditions under which the resulting value is accepted as a valid measurement of the objective. |

For composite objectives, the five elements are specified for each sub-
indicator, and the rule for combining sub-indicators into the objective
score is documented. Weights, if used, are fixed and justified before the
experiment.

Sub-indicators are not assumed to be mutually compensable; the compensation
structure reflects the objective's scientific structure.

For derived objectives, the five elements are specified for the source
measurements, and the derivation formula is documented, including units,
transformations, and any preprocessing. Scientific Utility is NOT derived
from Energy Cost, Computational Cost, or Safety.

##### Instrument / Source documentation

Instrument or source documentation must be proportionate to the
reproducibility needs of the measurement. As applicable, it includes:
name, manufacturer and model, relevant specifications (range, resolution,
accuracy, sampling frequency), calibration status and procedure, and
configuration or identifier. A serial number is used only where individual
traceability is required; it is not a universal requirement.

The documented information must be sufficient to identify the measurement
source, its relevant configuration, and the procedure used to obtain the
measurement.

##### Measurement conditions vs. validity conditions

Measurement timing specifies WHEN the measurement is taken. Validity
conditions specify WHEN the resulting value is accepted as a valid
measurement. These are distinct: a measurement taken at the correct time
may still fail validity conditions.

##### Classification boundaries vs. acceptance thresholds vs. decision rules

The following distinctions are fixed:

| Type | Function | Location |
|------|----------|----------|
| Measurement classification boundary | Converts a value into a measurement category. | How (if applicable) |
| Acceptance threshold | Determines whether a claim or condition is satisfied. | Acceptance Criteria stage |
| Statistical decision rule | Determines the statistical decision. | Q4 |

Measurement classification boundaries describe or categorize measurement
values. They must not be used to determine whether H1 or H2 is supported,
whether a non-degradation condition is satisfied, or whether an acceptance
criterion is met. Such determinations belong to the Acceptance Criteria
and Q4 stages, as applicable.

Classification boundaries, if used, must not function as disguised
acceptance thresholds.

##### Measurement outcome classification

| Case | Classification |
|------|----------------|
| No measurement obtained (including absence of source or instrument failure) | Inconclusive / Not Adjudicable |
| Measurement obtained but invalid under validity conditions | Inconclusive / Not Adjudicable |
| Valid measurement obtained, indicating low or partial attainment | A valid attainment value (not Inconclusive) |

The measurement mechanism is NOT replaced when a valid measurement cannot
be obtained. The value is NOT set to zero attainment. The classification
applies to the specific result or condition that could not be validly
measured, not necessarily to the entire variant.

##### Fixed constraints for measurement

1. Each objective's measurement specification is fixed before the experiment.
2. The methodological justification for each choice is documented.
3. The selected measurement approach (Direct, Composite, or Derived) is
   identical for the same objective across B0–B3. A measurement approach is
   not changed because of the experimental variant.
4. The objective's indicators and any within-objective weights are
   identical for the same objective across B0–B3.
5. The mechanism is not substituted when measurement fails.
6. Measurement classification, acceptance criteria, and statistical
   decisions are kept distinct.
7. Weights and formulas are not modified after observing results in a way
   that facilitates support for H1 or H2. Methodological corrections to
   this formally closed definition require Formal Reopening under Rule 2,
   followed by a full review cycle with the reason recorded.
8. Scientific Utility is not derived from Energy Cost, Computational Cost,
   or Safety.

##### Status note
Mission-Level Aggregation (the aggregation of objective-level attainment
into a mission-level Scientific Utility indicator) is DEFERRED. It depends
on the identification of actual scientific objectives in Mission Design.
This note does not reopen What is measured or How is it measured —
Measurement Mechanism, both of which remain formally closed.

#### Data quality — conceptual placement
Data quality is NOT assumed to be an independent component of
Scientific Utility. Higher data quality, by itself, does not entail
higher Scientific Utility.

However, if a pre-specified scientific objective has an intrinsic data-
quality requirement defined before the experiment, that requirement is
part of the criterion for assessing attainment of that objective. In this
case, data quality functions as an internal criterion attached to a
specific objective — not as a separate dimension added to Scientific
Utility.

This distinction is retained: data quality may serve as evidence or as a
criterion for objective attainment, but does not enter Scientific Utility
as an autonomous axis.

#### What is NOT assumed
- Objectives are NOT assumed equal in importance.
- Aggregation is NOT assumed to be an unweighted mean.
- Each objective is NOT assumed to have a single indicator.
- Attainment is NOT assumed binary; partial attainment is permitted.
- Data quality is NOT assumed to enter the indicator automatically, nor
  as an independent component.
- Operational mission completion is NOT equated with scientific attainment.
- Decision correctness is NOT equated with attained Scientific Utility.
- The pre-specified scientific objective set is NOT assumed to vary across
  experimental variants (B0–B3).

#### Non-Scope (Rule 8)
- Operational mission completion: completing the mission operationally does
  not entail attaining its scientific objectives.
- Resource expenditure: energy and computational cost are NOT implicit
  measures of Scientific Utility.
- Decision correctness: the quality of replanning decisions is NOT
  automatically equivalent to attained Scientific Utility.
- Scientific Serendipity: scientific outputs outside the pre-specified
  objective set are NOT counted as Scientific Utility, and are NOT defined
  as a separate variable within Review F. They may be addressed in future
  independent work.
- Data quality: data quality is NOT an independent dimension of
  Scientific Utility. It may enter as an internal criterion attached to a
  specific pre-specified objective, as described above.

## 11. Review F Hold Record

### 11.1 Current status
Review F is ON HOLD, effective 2026-12-01. The hold does not revoke any
previously closed section, nor does it reopen any formally closed definition.

### 11.2 Reason for hold
Mission-Level Aggregation within Section 10.1 requires the actual set of
scientific objectives of the DeepSpace mission. As of the hold date, that
set has not been documented in the project record. Proceeding without it
would require assuming mission details that have not been established,
which would conflict with Rule 1 (result-neutral specification).

### 11.3 Dependency on Mission Design
Mission Design is designated as a separate work stream, to be initiated
in a separate conversation titled:
"DeepSpace — Mission Design & Scientific Objectives".
Review F will resume only after the scientific objectives and their
relationships are fixed in that stream.

### 11.4 What remains closed (unchanged by the hold)
- Q1 — Claims and Hypotheses: LOCKED
- Q2 — Outcomes: CLOSED
- Q3 — Falsification Conditions: LOCKED
- Section 10.0 — Writing and Adoption Rules: CLOSED
- Section 10.1 — What is measured, including its Data Quality
  conceptual placement, What is NOT assumed, and Non-Scope: CLOSED
- Section 10.1 — How: Measurement mechanism: CLOSED
- Section 9 — V-consistency Rule: in force

### 11.5 What remains open (deferred, not started, or on hold)
- Section 10.1 — Mission-Level Aggregation: DEFERRED
- Section 10.2 — Safety: NOT STARTED
- Section 10.3 — Energy Cost: NOT STARTED
- Section 10.4 — Computational Cost: NOT STARTED
- Section 10.5 — Cross-Variable Consistency Check: NOT STARTED
- Q4 — Statistical Decisions: NOT STARTED
- Simulation / Data Collection: NOT AUTHORIZED

### 11.6 Resumption condition
Review F resumes when Mission Design has fixed the scientific objectives
and their relationships. Resumption does not, by itself, authorize
simulation, data collection, or pre-registration. Those require separate
explicit decisions.

### 11.7 V-consistency note
When this section is inserted, the V-consistency rule (Section 9) applies.
Verification is not limited to the existence of the inserted text; it
extends to the consistency of status references across all relevant
locations in the canonical file. Cross-section verification is required
before Section 11 is formally closed.

