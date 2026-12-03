# DeepSpace v0.4.0 — Interim Closure and Resumption

**Version:** v0.4.0
**Date:** 2026-12-02
**Authority:** Principal Investigator
**Status after this record:** OPEN — Experimental Investigation Ongoing

---

## 1. Purpose

This record documents two related decisions on v0.4.0:

1. The closure of 2026-12-02 recorded in `CLOSURE_v0.4.0.md` is
   hereby recharacterized as an **interim closure** of the first
   experimental batch (DS-EXP-01, DS-EXP-07, DS-EXP-08), not a
   final closure of the v0.4.0 research phase.
2. Experimental investigation under v0.4.0 is **resumed** in order
   to complete coverage of the five research axes (A1–A5) defined
   in Research Roadmap v1.0 §5.2.

No record is deleted. No finding is invalidated. No experiment is
re-run automatically.

---

## 2. Recharacterization of the 2026-12-02 closure

The closure recorded in `CLOSURE_v0.4.0.md` remains valid as a
**historical record of the first batch**. Its status was corrected
from `CLOSED` to `INTERIM CLOSURE (DS-EXP-01..08)` in its header
and a reference note was appended at its end. The body of the
closure record is unchanged.

Recorded findings of DS-EXP-01, DS-EXP-07, DS-EXP-08 remain in force.

---

## 3. Reason for resumption

The first experimental batch covered a subset of the axes defined
in Roadmap v1.0 §5.2. The coverage assessment
(`docs/v0.4.0/COVERAGE_GAPS.md`) documents the exact status per
requirement. Summary:

| Axis | Coverage of experimental requirements | Key remaining gap |
|------|---------------------------------------|-------------------|
| A1 — Visual Observation | `NOT PERFORMED` (all 5 experimental clauses) | No experiment directly tested the visual channel |
| A2 — State Estimation | `PARTIAL` (synthetic only) | No real estimator was evaluated against an independent reference |
| A3 — Localization | `PARTIAL` (ADVIO-15 only) | Behavior under changing observational/environmental conditions not tested |
| A4 — Uncertainty | `PARTIAL` (synthetic only) | No NEES with real covariance; `arcore.csv` has no covariance |
| A5 — Navigation Outputs | `NOT PERFORMED` (all 4 clauses) | No navigation-output experiment exists |

The first batch did not achieve the coverage required by the
roadmap's v0.4.0 objective. Resumption is therefore required.

---

## 4. Axis authorization for the resumed phase

Roadmap v1.0 §9 records:

- A1 — CLOSED
- A2 — LOCKED
- A3 — NOT OPENED
- A4 — NOT OPENED
- A5 — NOT OPENED

For experimental work to proceed under v0.4.0 on A2–A5, the
following is recorded explicitly:

**The resumption decision supersedes the A2–A5 axis states only to
the extent of experiments that will be individually opened under
v0.4.0.** No axis is globally "opened"; each experiment requires
its own scope, objective, and traceability to a specific
requirement row in `COVERAGE_GAPS.md`.

A1 is addressed as **already CLOSED**; any additional A1 experiment
would require its own authorization.

---

## 5. Effect on v0.5.0

v0.5.0 is **SUSPENDED** pending completion of v0.4.0 coverage.

- `docs/v0.5.0/OPENING_v0.5.0.md`: preserved.
- `docs/v0.5.0/EVIDENCE_REGISTER.md`: preserved; it will be resumed
  and extended, not replaced, when v0.4.0 closes finally.
- No v0.5.0 analysis work is authorized until v0.4.0 completes.

Suspension recorded in `docs/v0.5.0/SUSPENSION_v0.5.0.md`.

---

## 6. Coverage decisions (to be recorded separately)

A separate document `docs/v0.4.0/COVERAGE_DECISIONS.md` will record,
per requirement row in `COVERAGE_GAPS.md`, one of:

- **COVER NOW**: an experiment is authorized and will be executed
  under v0.4.0 before final closure.
- **DEFER**: coverage is acknowledged as required but postponed
  pending additional resources, data, or PI decision.
- **ACCEPT PARTIAL/NONE**: the current coverage (or absence) is
  accepted as the final state for v0.4.0, with the gap documented
  as a limitation.

No requirement is decided by assumption. Each decision is
traceable to a specific row identifier (`A?-R?`).

---

## 7. Constraints

- No experiment is authorized by this record alone.
- Each experiment will be opened individually with its own scope,
  objective, and roadmap traceability.
- DS-EXP-09 is **not** opened by this record.
- Original result files unchanged.
- No Git commit or push without explicit authorization.
- A **final closure** of v0.4.0 will be recorded only after:
  (a) all coverage decisions are documented in
      `COVERAGE_DECISIONS.md`,
  (b) authorized experiments are executed and documented,
  (c) PI performs a final coverage review.

---

**Decision:** APPROVED — PI
**Date:** 2026-12-02
