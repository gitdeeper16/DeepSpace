# Raw-Minimum Detection vs. Tracked-Branch Representation
## A Post-Run Audit of Exp_043

**Document type:** Technical note (reference)
**Version:** 1.0
**Date:** 2026-11-30
**Status:** Derived from post-processing audit only
**Scope:** Methodological clarification, not a new experiment

---

## Revision History

| Version | Date       | Change                                                              |
|---------|------------|---------------------------------------------------------------------|
| 1.0     | 2026-11-30 | Initial release — derived from the Exp_043 audit stages 4.0–4.2     |

---

## 1. Purpose and Scope

This note documents a methodological distinction that emerged during a
post-processing audit of Exp_043, a K-3.3 perturbation-magnitude scan
that combines geometric local-minimum detection with a branch-tracking
mechanism.

The distinction is not specific to Exp_043. It concerns the general
practice of treating *detected geometric minima* and *tracked branch
representations* as if they were two measurements of the same quantity.
In Exp_043 they are not, and the audit provides a concrete, documented
example of the gap.

**This note documents:**

- A precise definition of the representation gap (Section 2).
- The audit method used to characterize it (Section 3).
- The evidence produced by the audit (Section 4).
- A bounded interpretation of that evidence (Section 5).
- A documentation rule derived from it (Section 6).
- Provenance and open questions (Sections 7–8).

**This note does NOT document:**

- A new measurement.
- A new experiment.
- A mechanistic claim about the branch-tracking algorithm.
- A proof that detected minima correspond to physical branches.

The distinction is a *documentation* caution, supported by evidence but
not extending beyond it.

---

## 2. Definitions

### 2.1 Detected minima

*Detected minima* at a given `(delta_alpha, theta)` are the local minima
returned by the geometric evaluator's `find_local_minima` routine on the
margin profile around the contact-polygon path. They are the raw output
of geometric detection.

The count of detected minima is recorded in Exp_043 as `n_minima`.

### 2.2 Tracked branches

*Tracked branches* at a given `(delta_alpha, theta)` are the subset of
detected minima that the tracking mechanism (`track_branch`) was able to
associate with a branch carried forward from the previous angular step.

They are recorded in Exp_043 as `branches_json`, and their count as
`branches_tracked`.

### 2.3 Representation gap

The *representation gap* at a given `(delta_alpha, theta)` is:

> the set of detected minima at that angle that are not present in the
> tracked-branch record at the same angle.

Equivalently, it is the difference between the detected-minima set and
the tracked-branch set.

The count gap is `n_minima - branches_tracked`. The set gap is generally
larger than the count gap alone, because individual correspondence is
not guaranteed even when counts agree.

### 2.4 Persistent under-representation

*Persistent under-representation* refers to a recurring discrepancy in
which raw local minima remain detectable across adjacent angular
observations while corresponding minima are absent from the
tracked-branch representation. This is a representation-level
description, not proof of individual branch identity continuity.

The phrase *persistent* is used in the procedural sense above. It does
not assert that the gap concerns the same individual branch identity at
every step, nor that the first moment of loss is localized.

### 2.5 What `n_minima` is, and is not

`n_minima` is the number of local minima detected by the geometric
evaluator at a given angle.

- It is NOT an independent ground truth for the number of physical
  branches.
- It is NOT a claim about branch identity.
- It is NOT a substitute for per-minimum identity matching between
  observations.

The audit treats `n_minima` and `branches_tracked` as two different
quantities. Any interpretation that conflates them is outside the
scope of this note.

---

## 3. Method

### 3.1 Post-processing constraint

The entire audit was executed as post-processing on the existing Exp_043
outputs:

- `exp_043.py` was not modified.
- Exp_043 was not re-run.
- No original experiment file was altered.

The re-evaluation in Stage 4.0 used the same deterministic code path
(`sim.build_rover`, `apply_k33_direction`, `find_local_minima`) as the
original run, on the same deterministic base geometry. No new
experimental measurement was produced.

### 3.2 Stages 4.0–4.2

The audit proceeded in three stages. Each stage answered a specific
question left open by the previous one.

| Stage | Question                                                                  | Result  |
|-------|---------------------------------------------------------------------------|---------|
| 4.0   | For mismatch rows, does the raw detector reproduce the recorded counts?    | 269/269 |
| 4.1   | Do omitted minima have a *tracked* ancestor within 15° at theta − 2?       | 0/288   |
| 4.2   | Do omitted minima have a *raw* ancestor within 5° at theta − 2?            | 285/288 |

Notes on the method:

- Stage 4.1 compares omitted minima against *tracked branches* at the
  previous angle.
- Stage 4.2 compares the same omitted minima against *raw detected
  minima* at the previous angle.
- The two stages use different ancestor sets and therefore answer
  different questions. Their results are not contradictory.

### 3.3 Coverage limit

The re-evaluation in Stage 4.0 was performed only for the mismatch
rows (269 rows at `delta_alpha` in {0.15, 0.20}). Non-mismatch rows
were not re-evaluated.

As a consequence, the raw-minima set at `theta − 2` is not available
in the re-evaluation CSV for every angle. Where it is unavailable,
Stage 4.2 classifies the corresponding omitted minimum as
`NO_PREV_RAW_OR_EMPTY`. This reflects a coverage gap, not a geometric
discontinuity.

---

## 4. Evidence

### 4.1 Stage 4.0 — count agreement

> **Stage 4.0 confirmed raw-minimum count agreement in all 269
> re-evaluated rows (269/269). This supports consistency of the
> geometric detection results with the recorded counts; it does not
> establish one-to-one minimum identity correspondence.**

The re-evaluation produced the same *count* of raw minima as recorded
in the original `n_minima` column at every mismatch row. Because the
code path and the base geometry are deterministic (verified separately
in the audit), this is a strong consistency check. It is a check of
*counts*, not of individual identities.

### 4.2 Stage 4.1 — no tracked ancestor within 15°

Every omitted minimum (288 in total at `delta_alpha` in {0.15, 0.20})
has no *tracked branch* ancestor within 15° at `theta − 2`. The
classification was FAR_FROM_ANCESTOR for 288/288 records.

This establishes that no omitted minimum is a borderline case of the
tracking tolerance. None of them is missed because a tracked ancestor
was *just outside* the tracking window; rather, none of them had a
tracked ancestor at all within the tracking window at the previous
angle.

### 4.3 Stage 4.2 — raw ancestor within 5°

The same 288 omitted minima were then compared against the *raw
detected minima* at `theta − 2` (definition (a) applied at the previous
angle). The classification results were:

| Classification         | Count  | Share    |
|------------------------|--------|----------|
| CONTINUOUS_TIGHT (≤ 5°)| 285    | 98.96 %  |
| CONTINUOUS_LOOSE (≤ 15°)| 0     |  0.00 %  |
| WEAK_CONTINUITY (≤ 30°)| 0      |  0.00 %  |
| FAR (≤ 60°)            | 0      |  0.00 %  |
| DISCONTINUOUS (> 60°)  | 1      |  0.35 %  |
| NO_PREV_RAW_OR_EMPTY   | 2      |  0.69 %  |

The 2 `NO_PREV_RAW_OR_EMPTY` records are both due to a coverage gap
(the previous theta row was not re-evaluated), not to a geometric
discontinuity.

### 4.4 What the three stages jointly establish

- The geometric detector and the recorded counts agree at every
  mismatch row (Stage 4.0).
- The omitted minima have no tracked ancestor within 15° (Stage 4.1).
- Nearly all of the omitted minima (285/288) have a raw ancestor
  within 5° (Stage 4.2).

The combination supports the procedural description in Section 2.4:
raw minima remain detectable across adjacent angles while the
corresponding tracked representation is absent.

---

## 5. Interpretation, Carefully Bounded

### 5.1 What the evidence supports

The evidence supports a description of *persistent under-representation*
of tracked branches relative to detected minima, at `delta_alpha` in
{0.15, 0.20}:

- Detected minima remain present in the raw geometric output across
  adjacent angles.
- Their counterparts are absent from the tracked-branch record across
  adjacent angles.
- This absence is not localized to one angular step, and not
  attributable to a single borderline tolerance miss.

### 5.2 What the evidence does NOT support

The following statements are **not** supported by the audit and must
not be inferred from this note:

- **First-loss localization.** The audit does not determine the first
  angle at which any omitted minimum ceased to be tracked. The
  re-evaluation covered only mismatch rows; non-mismatch rows were not
  re-evaluated.
- **Individual identity history.** The audit does not establish that
  a specific detected minimum at angle A corresponds to a specific
  detected minimum at angle B. The per-minimum identity matching
  between raw detections and recorded branches was not performed
  explicitly.
- **"New branches" or "geometric branch appearance".** The audit does
  not prove that an omitted minimum is a geometrically new branch. It
  only establishes that no *tracked* ancestor within tolerance exists
  at `theta − 2`, while a *raw* ancestor within 5° does.
- **"track_branch cannot recover".** The audit describes the current
  state of the tracked-branch record; it does not test whether
  `track_branch` could recover an omitted minimum under altered
  conditions or inputs.
- **n_minima as physical ground truth.** The audit uses `n_minima` as
  the count of *detected* local minima. It does not claim that
  `n_minima` equals the number of physical branches, nor that each
  detected minimum corresponds to a distinct physical branch.
- **Generalization beyond the measured regime.** The evidence is
  bounded to `delta_alpha` in {0.15, 0.20}. Extrapolation to other
  perturbation magnitudes, other scenarios, or other tracking
  mechanisms is outside the scope of this note.

### 5.3 Framing

The audit is best read as a **methodological caution**: it identifies a
distinction that must be preserved when reporting the Exp_043 outputs.
It is not a mechanistic claim about the branch-tracking algorithm, and
it is not a claim about the underlying physics.

---

## 6. Documentation Rule

The following rule is derived from the audit. It is a documentation
practice, not an experimental result.

> **Rule 1.** `branches_tracked` MUST NOT be used as a proxy for the
> number of geometric branches in any downstream analysis, at any
> perturbation magnitude, unless the tracking mechanism has been
> shown — for that regime — to have no representation gap relative to
> the raw geometric detection.

> **Rule 2.** `n_minima` should be treated as a count of *detected
> local minima*, not as an independent statement about physical
> branches.

> **Rule 3.** When both `n_minima` and `branches_tracked` are
> available, they should be reported together, with the
> representation gap made explicit.

### 6.1 Scope of the rule

The direct experimental support for Rules 1–3 comes from the audit of
Exp_043 at `delta_alpha` in {0.15, 0.20}.

Extending these rules to other regimes (other perturbation magnitudes,
other scenarios, other tracking implementations) is a **precautionary
documentation practice**, not an experimental result established by
Exp_043. Users who wish to rely on the rules outside the measured
regime should verify the presence or absence of a representation gap
for their own case.

---

## 7. Provenance

This note is derived from post-processing of the Exp_043 audit. It is
not a result of Exp_043 itself.

- The original experiment (`exp_043.py`) was not modified.
- Exp_043 was not re-run.
- No original experiment output (`results/magnitude_dependence.csv`
  and companion artifacts) was altered.

The audit artifacts referenced throughout this note live under:

`experiments/exp_043_k33_magnitude_dependence/audit/results/`

They are:

- `tracking_audit.csv` and `tracking_audit_summary.json`  (Stage 4.0a)
- `partial_re_eval.csv` and `partial_re_eval_summary.json` (Stage 4.0b)
- `missing_minima_classification.csv` and
  `missing_minima_classification_summary.json` (Stage 4.1)
- `raw_minima_continuity.csv` and
  `raw_minima_continuity_summary.json` (Stage 4.2)
- `FINAL_audit_summary.txt` — the close-out report of the audit.

The close-out report provides the raw numeric summary for verification.
This note remains self-contained with respect to its methodological
claims; the report is referenced for provenance only.

---

## 8. Open Questions

The audit does not answer the following questions. They are recorded
here for reference only. None of them is a prerequisite for accepting
the documentation rule in Section 6.

- **Tracking-mechanism improvement.** Whether and how `track_branch`
  could be modified to reduce the representation gap is a separate
  design question. This note makes no claim about whether such
  improvement is feasible or desirable.
- **Raw-minima behavior at higher perturbation magnitudes.** Whether
  the representation gap persists, widens, or narrows at
  `delta_alpha > 0.20` is a separate empirical question. It requires
  a new experiment, not a further post-processing of Exp_043.
- **Per-minimum identity matching.** A future audit could attempt to
  match each detected minimum across consecutive angles explicitly,
  rather than relying on counts. This would allow more precise
  statements about identity continuity than the current audit
  supports.
- **Generalization of the rule.** Whether Rules 1–3 should be
  adopted as standing project-wide practice is a project decision,
  outside the scope of this note.

---

*End of note.*
