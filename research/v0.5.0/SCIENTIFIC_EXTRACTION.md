# DeepSpace v0.5.0 — Scientific Extraction

**Version:** v0.5.0
**Date:** 2026-12-03
**Authority:** Principal Investigator
**Evidence base:** `docs/v0.5.0/EVIDENCE_REGISTER.md` (43 entries)
**Status:** OPEN — in progress

---

## 0. Purpose and discipline

This document extracts scientific findings from the evidence
register. It is **not** a restatement of the register. It is an
extraction: what the evidence supports, what it does not support,
and what remains open.

Discipline rules:

1. Every finding cites at least one evidence entry (E-XX-XX).
2. Interpretations are separated from findings.
3. Non-supported claims are listed explicitly.
4. Limitations are inherited from the evidence register and
   declared per finding where relevant.
5. No conclusion exceeds the declared scope of v0.4.0.

---

## 1. Cross-experiment synthesis

### 1.1 What the evidence base consists of

The 43 evidence entries derive from:

- **DS-EXP-01** (7 entries, Category A): analytical foundations.
- **DS-EXP-07** (12 entries): 3D consistency on ADVIO-15.
- **DS-EXP-08** (8 entries): temporal localization of divergence.
- **DS-EXP-09** (5 entries): external-estimator comparison.
- **DS-EXP-10** (5 entries): waypoint-following suitability.
- **Combined** (6 entries): cross-experiment synthesis.

All experimental entries use **one sequence** (`advio-15`), **two
external platforms** (ARCore, ARKit), and **one reference**
(ADVIO GT, fiducial-marker-derived, not MoCap).

### 1.2 Three consistent axes of evidence

The evidence supports findings along three axes:

**Axis A — Inconsistency between the three sources.**
ARCore, ARKit, and GT do not track the same 3D motion on
ADVIO-15. This is established by:

- No strong 3D motion agreement between any pair
  (E-07-04..E-07-06, E-C-01).
- ARCore↔ARKit net vertical agreement does not survive
  incremental analysis (E-C-02).
- Two distinct divergence regimes (early ~20–23 s, late
  ~40–46 s) (E-08-08, E-C-04).

**Axis B — Non-monotonic, localized divergence.**
The divergence is not a linear drift. This is established by:

- Linear model explains only R² = 0.10 of vertical error
  (recorded in DS-EXP-03; operational, not a standalone entry).
- ARCore↔GT gap peaks at 4.12 m @ t=23.01 s (E-08-02).
- ARKit↔GT gap peaks at 3.40 m @ t=20.98 s (E-08-03).
- ARCore↔ARKit gap peaks at 1.53 m @ t=45.10 s (E-08-01).
- Final errors much lower than mean errors for all three
  comparisons in DS-EXP-09 (E-09-05).

**Axis C — External platforms track GT within measurable bounds,
with clear limits.**
This is established by:

- ARCore vs GT mean 1.09 m, ARKit vs GT mean 0.77 m (E-09-01,
  E-09-02).
- ARCore and ARKit are closer to each other (0.70 m) than to GT
  (E-09-03, E-09-04).
- Waypoint-following pass rate 71.43 % for both platforms at
  0.5 m tolerance (E-10-01, E-10-02).
- 28.57 % of GT-derived waypoints are missed by both platforms
  (E-10-03).

---

## 2. Findings supported by the evidence

### F1 — No strong 3D motion agreement between any pair

**Finding:** On ADVIO-15, no pair of sources (ARCore, ARKit, GT)
tracks the same 3D motion with strong correlation.

**Evidence:** E-07-04 (ARCore↔ARKit |Δ| r = 0.4367),
E-07-05 (ARCore↔GT |Δ| r = 0.4246), E-07-06 (ARKit↔GT |Δ| r = 0.5266),
E-C-01.

**Scope:** Single sequence. Rotation-invariant metric. Max
correlation 0.5266 is well below the >0.9 expected for
identical-motion tracking.

**What this establishes:** The three sources produce trajectories
that differ in incremental motion, not just in frame or scale.

**What this does not establish:** Which source is "correct."
GT is the reference, but GT is not MoCap-quality.

---

### F2 — ARCore↔ARKit net vertical agreement is an artifact of net displacement

**Finding:** The apparent agreement between ARCore and ARKit in
**net** vertical displacement (noted during early investigation)
does not survive **incremental** analysis.

**Evidence:** E-C-02 (ARCore↔ARKit incremental y correlation
r = 0.1445, from DS-EXP-06, which is operational, not a
standalone entry).

**Scope:** Single sequence.

**What this establishes:** Net agreement can coexist with
incremental disagreement. Reporting only net displacement would
mask this.

**What this does not establish:** Why the two platforms disagree
incrementally — hardware, tracking, timestamp, or scene factors
are all possible.

---

### F3 — Umeyama alignment does not close the gap

**Finding:** Optimal rigid alignment of each platform to GT does
not reduce mean position error below 0.77 m for ARKit or below
1.09 m for ARCore.

**Evidence:** E-09-01 (ARCore vs GT after alignment: mean 1.0884 m),
E-09-02 (ARKit vs GT: mean 0.7720 m), E-07-10, E-07-11, E-C-03.

**Scope:** Single sequence. Rigid alignment (no scale).

**What this establishes:** The residual error is not explained by
a rigid transformation between frames alone.

**What this does not establish:** Cause of the residual error
(scale, drift, GT quality, or a combination).

---

### F4 — Divergence is non-monotonic and localized in time

**Finding:** The VIO↔GT divergence on ADVIO-15 is not a linear
drift. It occurs in two distinct regimes: an early divergence
around 20–23 s, and a late re-organization around 40–46 s.

**Evidence:** E-08-01, E-08-02, E-08-03, E-08-08, E-09-05, E-C-04.

**Scope:** Single sequence.

**What this establishes:** A single "drift rate" or "linear bias"
does not describe the observed behavior. A time-localized
explanation is required.

**What this does not establish:** What causes each regime.
Relocalization, scale changes, scene-specific degradation, and GT
artifacts all remain possible.

---

### F5 — External platforms track GT within a measurable band, with clear limits

**Finding:** On ADVIO-15, ARCore and ARKit both track GT within a
~0.7–1.1 m mean position error band after Umeyama alignment, and
both reach ~71 % of GT-derived waypoints (0.5 m spacing) within
0.5 m tolerance.

**Evidence:** E-09-01, E-09-02, E-09-03, E-09-04, E-10-01,
E-10-02, E-10-03.

**Scope:** Single sequence. External platforms. Fiducial-marker GT.

**What this establishes:** Both platforms produce usable trajectory
outputs on this indoor office sequence, within the tolerances
tested.

**What this does not establish:** Ranking between the platforms,
generalization beyond ADVIO-15, or suitability for richer
navigation functions.

---

### F6 — Inter-platform agreement is higher than platform-vs-GT agreement

**Finding:** ARCore and ARKit are closer to each other (mean
0.7027 m after alignment) than either is to GT (ARCore 1.0884 m,
ARKit 0.7720 m).

**Evidence:** E-09-03, E-09-04, E-09-01, E-09-02.

**Scope:** Single sequence.

**What this establishes:** The residual error relative to GT is
not purely per-platform noise. Both platforms deviate from GT in a
partly common direction.

**What this does not establish:** Cause of the common deviation.
The GT-derived reference, shared environmental factors, and
shared tracking characteristics are all possible.

---

## 3. Cross-axis relationships

The evidence supports the following relationships:

- **A1 (Visual Observation) → A3 (Localization):** No direct
  evidence links visual observability to localization performance
  in the current evidence base. A1 experimental requirements were
  `DEFER` in `COVERAGE_DECISIONS.md` because no image data is
  present. This relationship remains **untested**.

- **A2 (State Estimation) → A3 (Localization):** Localization
  performance (A3) is measured via the same trajectories that
  A2-R2 treats as external state estimators (E-09-01, E-09-02,
  E-07-10, E-07-11). The two axes are **measurement-coupled** on
  the current evidence: a finding about localization residual
  error is, at the same time, a finding about estimator-vs-reference
  residual error.

- **A3 (Localization) → A5 (Navigation Outputs):** Waypoint
  following performance (E-10-01..E-10-03) is consistent with
  localization error (E-09-01, E-09-02). The ~28.57 % waypoint
  miss rate is compatible with localization residuals of the
  observed magnitude. This is a **qualitative consistency**, not
  a proven causal link.

- **A4 (Uncertainty):** No evidence in the register supports a
  relationship between uncertainty estimation and observed
  errors, because no covariance is available (E-07-10, E-07-11,
  E-C-03, and `EVIDENCE_REGISTER.md` §3). The A4 experimental
  requirement is `DEFER`.

---

## 4. Scientific contributions

The evidence base, within its declared scope, supports the
following contributions:

### C1 — A measurable, non-trivial divergence between commercial VIO platforms and a fiducial-marker GT on a single indoor sequence

Both ARCore and ARKit deviate from ADVIO GT by mean errors in
the 0.77–1.09 m range after rigid alignment, and both miss ~29 %
of GT-derived waypoints at 0.5 m tolerance. This is a quantitative
baseline, not a claim that either platform is "inaccurate" in
general.

**Contribution type:** descriptive measurement on a documented
sequence.

**Novelty:** the specific three-source comparison
(ARCore / ARKit / GT) on ADVIO-15 with per-entry evidence and
explicit limits is a reusable reference point for future work on
the same sequence.

### C2 — Evidence that net-displacement agreement can mask incremental disagreement

F2 shows that ARCore and ARKit can agree in net vertical
displacement while disagreeing in incremental motion. This is a
methodological observation with implications for how VIO
comparisons are reported.

**Contribution type:** methodological caution.

**Novelty:** documented here with a concrete example on ADVIO-15.

### C3 — Evidence that the divergence is non-monotonic and localized

F4 shows that a single linear-drift model does not describe the
observed behavior on ADVIO-15. Two distinct regimes are identified
with timestamps.

**Contribution type:** descriptive characterization.

**Novelty:** time-localized divergence regimes on this sequence,
with explicit evidence entries.

### C4 — A reproducible pipeline for three-source trajectory comparison with declared scope

The v0.4.0 pipeline (DS-EXP-07..10, with `COVERAGE_GAPS.md`,
`COVERAGE_DECISIONS.md`, `EVIDENCE_REGISTER.md`) provides a
reusable methodology for comparing multiple trajectory sources
against a common reference, with per-requirement coverage
tracking.

**Contribution type:** methodological framework.

**Novelty:** the coverage-gap → decision → evidence pipeline is a
transferable structure, not specific to DeepSpace.

---

## 5. Limitations of the extracted findings

All findings above inherit the following limits:

- **Single sequence.** ADVIO-15 only. No claim generalizes
  beyond it.
- **GT is not MoCap.** Fiducial-marker-derived, with interpolation.
- **No covariance.** No probabilistic consistency claim is
  possible.
- **External platforms only.** No DeepSpace estimator was
  evaluated.
- **DEFER items unaddressed.** A1-R1..R5, A3-R4, A4-R2 remain
  uncovered in v0.4.0.
- **No cause attribution.** No finding assigns the divergence to
  a specific mechanism.

---

## 6. Non-supported claims

The following claims are **not** supported by the evidence and
must not be derived from this extraction:

1. **Ranking ARCore vs ARKit.** No evidence entry establishes a
   defensible ordering.
2. **Attributing the divergence to a specific cause.**
   Relocalization, scale drift, axis mismatch, GT artifact, and
   timestamp offset remain possible.
3. **Proving tracking failure or causal drift.** DS-EXP-03
   rejected the linear-drift model (R² = 0.10); absence of
   tracking loss was noted in operational analysis, not
   established as a finding.
4. **NEES or consistency covariance.** No covariance source
   exists.
5. **Generalization beyond ADVIO-15.**
6. **Accuracy recovery from convergence.** Decreasing gap does
   not imply improved estimation (E-C-04, E-08-08).
7. **GT is MoCap.** It is not.
8. **Full navigation capability.** F5 concerns waypoint
   following only.

---

## 7. Open questions

The extraction leaves the following questions open:

**OQ1 — What causes the two divergence regimes?**
The evidence establishes that they exist, not why. Candidate
explanations (relocalization events in one platform, scene-specific
degradation, scale, GT artifact) are not isolated.

**OQ2 — Does the observed behavior generalize?**
Only ADVIO-15 was tested. Additional sequences (currently not
present in the repository) would be needed to test generalization.

**OQ3 — Does the platform-vs-GT residual error scale with
sequence length?**
Not tested. Would require sequences of different durations.

**OQ4 — What is the relationship between visual observability and
localization performance?**
A1 experimental requirements were `DEFER`. The relationship is
untested in the current evidence base.

**OQ5 — How does the platform-vs-GT residual relate to
estimator-reported uncertainty?**
A4 experimental requirements were `DEFER` (no covariance). The
relationship is untested.

**OQ6 — Is the common ARCore↔ARKit deviation from GT
environmental, reference-driven, or platform-driven?**
F6 establishes that the deviation exists. It does not isolate its
source.

---

## 8. Extraction status

- **Evidence base:** complete as of 2026-12-03 (43 entries).
- **Findings extracted:** 6 (F1–F6).
- **Contributions identified:** 4 (C1–C4).
- **Non-supported claims recorded:** 8.
- **Open questions recorded:** 6 (OQ1–OQ6).
- **Limitations declared:** inherited from register plus those in
  §5.

The extraction is **complete within the scope of v0.4.0 evidence**.
It does not extend beyond that scope. Further extraction requires
additional evidence, which is not authorized by this record.

---

**Status:** OPEN — extraction drafted; PI review pending
