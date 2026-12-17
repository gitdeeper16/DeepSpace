# DeepSpace v0.4.0 — Closure Record

**Version:** v0.4.0
**Status:** INTERIM CLOSURE (DS-EXP-01..08)
**Closure point:** DS-EXP-08
**Date of closure:** 2026-12-02

---

## 1. Closed experimental register

The v0.4.0 experimental record is **closed at DS-EXP-08**.

| Experiment | Status |
|------------|--------|
| DS-EXP-01 — Measurement Adequacy Analysis | documented |
| DS-EXP-07 — 3D Consistency Check | closed and documented |
| DS-EXP-08 — Temporal Localization of 3D Divergence | closed and documented |

No further experiments are open under v0.4.0.

---

## 2. Documents in scope

| File | Role |
|------|------|
| `DS-EXP-01_Measurement_Adequacy_Analysis.md` | DS-EXP-01 record |
| `DS-EXP-07_3D_Consistency_Check.md` | DS-EXP-07 report |
| `DS-EXP-08_Temporal_Localization_of_3D_Divergence.md` | DS-EXP-08 report |
| `DS-EXP-07_08_Combined_Experimental_Record.md` | combined record for DS-EXP-07 & DS-EXP-08 |
| `figures/DS07_fig01..05_*.png` | DS-EXP-07 figures (5) |
| `figures/DS08_fig06..09_*.png` | DS-EXP-08 figures (4) |
| `generate_figures.py` | figure regeneration script |

---

## 3. Figures

9/9 figures exist and are referenced from the DS-EXP-07 and DS-EXP-08
reports.

**Recorded proof gap:** independent numerical verification between the
rendered figures and the values documented in the Markdown has **not**
been performed. This is a documented proof gap, **not** evidence of a
discrepancy.

---

## 4. Recorded boundaries

1. 9/9 figure references verified in DS-EXP-07 and DS-EXP-08.
2. Independent numerical verification (figure values ↔ CSV values ↔
   Markdown values) is **not** established. Recorded as a proof gap.
3. **DS-EXP-02 through DS-EXP-06 remain operational analyses**, not
   standalone research records. They are not documented as Markdown
   reports under `docs/v0.4.0/`.
4. **Original result files were not modified:**
   - `advio_3d_consistency.csv`
   - `advio_3d_divergence.csv`
   - `analyze_advio_3d_consistency.py`
   - `analyze_advio_3d_divergence.py`
5. **No Git commit. No Git push.**
6. **DS-EXP-09 is not open.** Its opening cannot be inferred from the
   closure of the current record.

---

## 5. Deferred items (independent future decisions)

The following are **not** part of the v0.4.0 closure. Each requires a
separate decision if raised later:

- Opening DS-EXP-09.
- Re-running any experiment.
- Independent numerical verification of figures against CSVs.
- Additional documentation.
- Promoting DS-EXP-02 through DS-EXP-06 from operational analyses to
  standalone research records.

---

## 6. Final decision

**No further action is taken under v0.4.0.**

The experimental register is closed. Work resumes only under a new,
explicitly opened decision.

---

**Note on status:** This closure records the **interim** closure of the
first experimental batch (DS-EXP-01, DS-EXP-07, DS-EXP-08). It is not
a final closure of the v0.4.0 research phase. See
`docs/v0.4.0/INTERIM_CLOSURE_AND_RESUMPTION.md` for the resumption
record and the current state of v0.4.0.
