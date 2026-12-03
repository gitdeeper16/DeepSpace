# DeepSpace v0.5.0 — Closure

**Version:** v0.5.0
**Date:** 2026-12-03
**Authority:** Principal Investigator
**Status after this record:** CLOSED

---

## 1. Executive summary

v0.5.0 (Scientific Extraction) is **closed** after completion of
the scientific extraction from the v0.4.0 evidence base.

The extraction is recorded in `docs/v0.5.0/SCIENTIFIC_EXTRACTION.md`.
It covers:

- 6 findings (F1–F6), each cited to evidence entries.
- 4 contributions (C1–C4).
- 6 open questions (OQ1–OQ6).
- 8 non-supported claims.
- Inherited limitations from v0.4.0.

---

## 2. Final evidence base

The evidence register (`docs/v0.5.0/EVIDENCE_REGISTER.md`) contains
**43 entries**:

| Source | Entries |
|--------|---------|
| DS-EXP-01 | 7 (Category A) |
| DS-EXP-07 | 12 |
| DS-EXP-08 | 8 |
| DS-EXP-09 | 5 |
| DS-EXP-10 | 5 |
| Combined | 6 |
| **Total** | **43** |

---

## 3. Extracted findings

| ID | Finding |
|----|---------|
| F1 | No strong 3D motion agreement between any pair |
| F2 | Net vertical agreement is an artifact of net displacement |
| F3 | Umeyama alignment does not close the gap |
| F4 | Divergence is non-monotonic and localized in time |
| F5 | External platforms track GT within a measurable band, with clear limits |
| F6 | Inter-platform agreement is higher than platform-vs-GT agreement |

---

## 4. Contributions

| ID | Contribution |
|----|--------------|
| C1 | A measurable, non-trivial divergence between commercial VIO platforms and a fiducial-marker GT on a single indoor sequence |
| C2 | Evidence that net-displacement agreement can mask incremental disagreement |
| C3 | Evidence that the divergence is non-monotonic and localized |
| C4 | A reproducible pipeline for three-source trajectory comparison with declared scope |

---

## 5. Inherited limitations

All extracted findings inherit the following limitations:

- **Single sequence** (advio-15).
- **GT is not MoCap.**
- **No covariance.**
- **External platforms only.**
- **DEFER items unaddressed** (A1-R1..R5, A3-R4, A4-R2).
- **No cause attribution.**

---

## 6. Non-supported claims

Recorded in `SCIENTIFIC_EXTRACTION.md` §6 (8 items). They must not
be derived from v0.5.0 findings.

---

## 7. Open questions

Recorded in `SCIENTIFIC_EXTRACTION.md` §7 (OQ1–OQ6). They remain
open and are not addressed by v0.5.0.

---

## 8. Produced artifacts

### v0.5.0 documentation

- `OPENING_v0.5.0.md` — original opening decision
- `SUSPENSION_v0.5.0.md` — suspension record (historical)
- `RESUMPTION_v0.5.0.md` — resumption record
- `EVIDENCE_REGISTER.md` — 43 evidence entries (19K)
- `SCIENTIFIC_EXTRACTION.md` — extraction document (10–12K)
- `CLOSURE_v0.5.0.md` — this file

### Data referenced

- `docs/v0.4.0/DS-EXP-09_summary.csv`
- `docs/v0.4.0/DS-EXP-10_summary.csv`
- `docs/v0.4.0/DS-EXP-10_perwaypoint.csv`

---

## 9. What this closure does not do

- It does **not** claim the findings generalize beyond ADVIO-15.
- It does **not** rank the platforms.
- It does **not** attribute the divergence to a specific cause.
- It does **not** extend the evidence base.
- It does **not** reopen v0.4.0.
- It does **not** authorize new experiments.

---

## 10. Closure decision

**v0.5.0 is hereby CLOSED.**

The scientific extraction is complete within the scope of the
v0.4.0 evidence. No further extraction work is authorized under
v0.5.0.

Future work (new experiments, additional sequences, deeper
analysis) requires an explicitly opened next version, with its
own scope and authorization.

---

## 11. Change history

- 2026-12-02: v0.5.0 opened.
- 2026-12-02: v0.5.0 suspended (pending v0.4.0 coverage).
- 2026-12-03: v0.4.0 final closure recorded (`docs/v0.4.0/FINAL_CLOSURE_v0.4.0.md`).
- 2026-12-03: v0.5.0 resumed.
- 2026-12-03: `SCIENTIFIC_EXTRACTION.md` recorded.
- 2026-12-03: v0.5.0 closure recorded (this file).

---

**Decision:** APPROVED — PI
**Date:** 2026-12-03
**Status:** CLOSED
