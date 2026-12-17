# A1-to-A2 Interface Readiness Assessment

**Phase:** DeepSpace v0.3.0 — Research Development Phase
**Step:** Cross-axis assessment (A1 → A2 boundary)
**Status:** ASSESSMENT — Not a closure, not an authorization
**Date:** 2026-12-02
**Author:** Samir Baladi
**Evidence rule:** Evidence Presence Is Not Evidence Adequacy

---

## 1. Scope and Method

### 1.1 Single Question

Is the information that A1 (Visual Observation) commits to retain in its
output record (Section 3.1.6, Q6) specified sufficiently to become a
checkable input to the design of A2 (State Estimation) requirements —
**without presupposing any estimation method**?

### 1.2 What This Assessment Is

- An analytical readiness check of the A1 → A2 interface.
- An evaluation of whether Q6's output record is **specifiable and
  checkable** as an input boundary.

### 1.3 What This Assessment Is Not

- It is **not** a reopening of A1. A1 is CLOSED (2026-12-02) and its
  scientific content is fixed.
- It is **not** a design of A2. It does not specify estimation methods,
  filters, estimators, or algorithms.
- It is **not** an authorization to begin A2. A2 remains LOCKED.
- It is **not** a re-review of Q6's scientific quality. Q6 was accepted in
  the A1 Final Scientific Review (18/18 PASS).

### 1.4 Sources

| # | Source | Role |
|---|---|---|
| 1 | `v0.3.0-b_Visual_Navigation_Requirements.md`, Section 3.1.6 (Q6) | Interface under assessment |
| 2 | `v0.3.0-b_Visual_Navigation_Requirements.md`, Section 3.1.9 (A1 Closure Record) | Closure context and reservations |
| 3 | `v0.3.0-a_What_K3x_Actually_Provides.md` (CLOSED) | Boundary constraints |
| 4 | Reviews A–F | Binding constraints |

No experiment directories were inspected. No code was run.

---

## 2. The Interface as Q6 Declares It

### 2.1 Q6 output record (as accepted in A1)

Q6 commits A1 to produce a structured record containing, at minimum:

1. The raw observation (or a lossless reference to it).
2. The acquisition context (time, sensor identity, configuration — to the
   extent available and identifiable).
3. The classes of navigation-relevant information that were successfully
   extracted.
4. The validity conditions that were met or not met.
5. The active limitations at acquisition time.
6. Explicit identification of what the record does NOT contain.
7. Five distinct missing-information states (Not available / Not applicable /
   Not observed / Not extracted / Extraction attempted but invalid).

Q6 also states, as constraints:

- Traceability is required; complete prior knowledge is not.
- An absent field must never be represented as an empty value, as zero, or
  as silently omitted.
- A1 is responsible for its own validity record.
- A2 may apply independent validity assessment, without transferring A1's
  responsibility to A2.

### 2.2 What Q6 explicitly does NOT do

- It does not prescribe a schema, encoding, or software representation.
- It does not define what A2 must do with the record.
- It does not collapse `s_GT(t)`, `s_hat(t)`, `e(t)`, or
  `Sigma_hat_loc(t)` into the record.
- It does not impose an estimation method.

---

## 3. Assessment Criteria

For each criterion, the judgment is about **interface readiness**, not about
scientific correctness of Q6 itself.

A criterion is **READY** if the interface is specifiable and checkable by an
independent reader without presupposing an estimation method.

A criterion is **PARTIAL** if the interface is specifiable but relies on an
unresolved term whose operational meaning is deferred.

A criterion is **NOT READY** if the interface cannot be checked without
committing to a specific estimation method, or if it is internally ambiguous
in a way that would force A2 to resolve an A1 matter.

---

## 4. Criterion-by-Criterion Assessment

### IR-1 — Raw observation or lossless reference

**Result:** READY.

Q6 requires "the raw observation (or a lossless reference to it)". The phrase
"lossless reference" is well-defined at interface level: A2 can always recover
the raw observation in full. This is checkable without presupposing any
estimation method.

**Residual note:** What counts as "lossless" is not defined numerically. This
is correct — A1 does not prescribe sensor format, and defining losslessness is
an implementation concern for A2's downstream use, not A1's obligation.

### IR-2 — Acquisition context (time, sensor identity, configuration)

**Result:** PARTIAL — consistent with A1 Reservation 1.

Q6 requires acquisition time, sensor identity, and configuration "to the extent
available and identifiable". The interface is specifiable, but the term
"available and identifiable" is itself operationally unspecified at A1.

**Consequence for the interface:** An A2 requirement writer can check that a
field is either filled, or explicitly marked as missing with a state code from
the five-state list. The check is possible. What cannot be checked at interface
level is whether A1 "should have" been able to provide the field — this
requires A1's acquisition-process knowledge, which A2 does not have.

**Assessment:** The interface is checkable (field is present OR is explicitly
tagged missing). The acceptability criterion — whether a given configuration
field is reasonably "available" — is A1's responsibility, not the interface's.
This is a scope limit, not an interface defect.

**Reference:** A1 Reservation 1 (Section 3.1.9) explicitly preserves this.

### IR-3 — Classes of extracted navigation-relevant information

**Result:** READY, with one refinement needed at A2 design time.

Q6 requires listing which classes were successfully extracted. The classes are
enumerated in Q2 (geometric structure, apparent visual displacement, visually
salient features, contextual indicators).

**Checkable at interface level:** For each Q2 class, the record must state
whether extraction succeeded. Yes / No / Missing-state-code.

**Residual note:** Q2's three-level distinction (Potential observability /
Actual extractability under stated conditions / Validity) must be reflected in
the record's per-class fields. Q6 does not literally repeat the three levels as
separate fields — the interface inherits them from Q2's framing.

**Assessment:** The interface is checkable. A2 requirement writers can require
that each Q2 class appears in the record with one of the three Q2 levels
explicitly resolved.

### IR-4 — Validity conditions met / not met

**Result:** READY.

Q6 requires "the validity conditions that were met or not met". This is
checkable: for every extraction, the record states whether the declared
validity conditions held.

**Residual note:** The validity conditions themselves are declared by A1 (per
Q2, per Q3). They are not A2's to redefine. The interface is: A1's declared
conditions + A1's per-case met/not-met assessment.

**Assessment:** Checkable. Does not force A2 to specify an estimator.

### IR-5 — Active limitations at acquisition time

**Result:** READY.

Q6 requires reporting active limitations from Q5's list. Checkable: which of
Q5's limitation classes were present for this observation.

**Residual note:** Q5 limits are qualitative (limited field of view, sensitivity
to illumination, etc.). The interface does not require numerical severity — it
requires presence / absence. That is sufficient for interface readiness and
consistent with A1's analytical character.

### IR-6 — Explicit statement of what the record does NOT contain

**Result:** READY.

Q6 requires explicit non-containment. Checkable: the record has a declared
"not contained" section, and every Q2 class not extracted is listed.

**Assessment:** Checkable. Reinforced by Q6's rule against silent omissions.

### IR-7 — Five missing-information states

**Result:** READY, with one subtlety.

Q6 requires that missing information be tagged with one of five distinct states
(Not available / Not applicable / Not observed / Not extracted / Extraction
attempted but invalid).

**Checkable at interface level:** For any required field, the record must
contain either a value or one of the five codes. This is checkable.

**Subtlety:** A1 correctly specifies that these states must be distinguishable
"in principle" without prescribing a software encoding. This means the
interface is checkable at the conceptual level but not at the byte level. That
is the intended scope of A1 — an analytical requirement, not an encoding.

**Assessment:** Checkable in principle. A2 requirement writers can require
that each missing field be tagged with one of the five distinguishable states.
Actual encoding is a downstream implementation concern, not an A1 obligation.

### IR-8 — Preservation of Review B four quantities

**Result:** READY.

Q6 does not attribute `s_GT(t)`, `s_hat(t)`, `e(t)`, or `Sigma_hat_loc(t)` to
the A1 record. Q7 explicitly attributes them to A2.

**Checkable at interface level:** The A1 record must contain none of these four
quantities as output. Checkable by inspection.

**Assessment:** Clean boundary. No ambiguity.

### IR-9 — No estimator presupposition

**Result:** READY.

Q6 makes no reference to any estimation method, filter, or algorithm. It
specifies an observation record, not a state estimate.

**Checkable at interface level:** By textual inspection, no estimator is named
or implied in Q6.

**Assessment:** Neutral. A2 requirement design can proceed (once authorized)
without inheriting any estimator commitment from A1.

### IR-10 — Traceability of missing fields

**Result:** READY, dependent on IR-2 and IR-7.

Q6 requires that missing fields be tagged with their state, and that traceability
be preserved. The interface is checkable: for every required field, the record
shows either a value or a traceable missing-state tag.

**Assessment:** Checkable. The traceability obligation on the record is clear.

---

## 5. Cross-Criterion Coherence

| Dimension | Assessment |
|---|---|
| Internal consistency of Q6 fields | ✅ No field contradicts another. |
| Consistency with Q1–Q5 | ✅ All Q6 fields derive from Q1–Q5 categories. |
| Consistency with Q7 (open questions) | ✅ Q7 remains open; Q6 does not close it. |
| Consistency with A1 closure reservations | ✅ Both reservations are respected by Q6's interface framing. |
| Consistency with Reviews A–F | ✅ No conflict. |
| Consistency with Review B four quantities | ✅ Preserved. |
| Estimator neutrality | ✅ Preserved. |
| K-3.x neutrality | ✅ Preserved (no reference to K-3.x in Q6). |

---

## 6. Summary

| Criterion | Result |
|---|---|
| IR-1 — Raw observation / lossless reference | READY |
| IR-2 — Acquisition context (to the extent available) | PARTIAL (matches A1 Reservation 1) |
| IR-3 — Classes of extracted info | READY, with A2-design-time refinement needed |
| IR-4 — Validity conditions met/not met | READY |
| IR-5 — Active limitations | READY |
| IR-6 — Explicit non-containment | READY |
| IR-7 — Five missing-info states | READY (conceptual, not encoded) |
| IR-8 — Review B four quantities preserved | READY |
| IR-9 — No estimator presupposition | READY |
| IR-10 — Traceability of missing fields | READY |

**Overall: 9 READY / 1 PARTIAL — the single PARTIAL is consistent with the
already-recorded A1 Reservation 1 and does not block interface readiness.**

---

## 7. Verdict

### Is the interface READY for A2 requirement design?

**YES — READY, with one preserved PARTIAL (IR-2) and two A2-design-time
refinements to be addressed when A2 is authorized:**

- IR-2's "available and identifiable" criterion for acquisition configuration
  remains operationally unspecified. This is A1 Reservation 1; it is preserved
  and does not block A2 requirement design.
- IR-3 and IR-7 require A2 to specify, at design time, how the record's
  per-class fields and missing-state tags must be checkable in A2's evidence
  model. This is A2's scope, not A1's.

### What this verdict does NOT do

- It does **not** authorize opening A2. A2 remains LOCKED.
- It does **not** open, modify, or reopen A1. A1 remains CLOSED.
- It does **not** specify any A2 requirement. It only assesses the interface
  readiness that A2's requirement design would inherit from A1.
- It does **not** close or modify v0.3.0-b. v0.3.0-b remains OPEN — DRAFT.

### Consequence

The interface between A1 and A2 is specifiable and checkable. A2 requirement
design, when authorized, will inherit a well-formed input boundary. No
immediate A1 revision is required.

---

## 8. Status

**ASSESSMENT — Not a closure. Not an authorization.**

- A1: CLOSED (unmodified).
- A2: LOCKED (unchanged by this assessment).
- A3–A5: NOT OPENED.
- v0.3.0-b: OPEN — DRAFT.

This assessment is complete in its declared scope. Any decision to open A2
remains a separate, explicit PI decision.

---

## Appendix A — Terminology

| Term | Meaning in this document |
|---|---|
| Interface readiness | The degree to which Q6's output record is specifiable and checkable as an input boundary to A2 requirement design, without presupposing an estimation method. |
| Checkable | A property of the interface such that an independent reviewer can determine, from the record alone, whether a required field is present or marked missing. |
| A1's responsibility | A1's obligation to declare and apply its own validity and traceability rules for the record it produces. Not transferable to A2. |
| A2's responsibility | A2's obligation to design estimation requirements on the basis of A1's record, without inheriting A1's declarations as its own. |

## Appendix B — Sources Consulted

| # | Source | Consulted? |
|---|---|---|
| 1 | `v0.3.0-b_Visual_Navigation_Requirements.md` Section 3.1.6 (Q6) | Yes |
| 2 | `v0.3.0-b_Visual_Navigation_Requirements.md` Section 3.1.9 (A1 Closure) | Yes |
| 3 | `v0.3.0-a_What_K3x_Actually_Provides.md` (CLOSED) | Yes |
| 4 | Reviews A–F records | Yes — for constraint check only |
| 5 | `Exp_001–Exp_043` details | No — not inspected |

No code, no simulation, no tests, no data collection was performed.
