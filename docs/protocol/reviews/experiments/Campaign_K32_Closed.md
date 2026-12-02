# K-3.2 Experimental Campaign — Closed

**Status:** Closed (documentation).
**Scope:** Experimental characterization of K-3.2 (relative angle change)
under the numerical rover model adopted in exp_001–exp_020.
**Not a general law.** The findings below are established *within the
specific experimental model*, not as a general claim about all support
triangles or all contact systems.

---

## Experiments (009–020)

| # | Title | Key result |
|---|---|---|
| 009 | K-3.2 Relative Angle Change (isolated) | min margin −39.5 mm at 20° |
| 010 | Geometric Response Analysis | V0 angle unchanged; S0/S2 change |
| 011 | Angular Magnitude Sweep (±180°) | 144/181 negative; symmetry exact |
| 012 | Stability Boundary Localization | threshold = 36.95° ± 0.05° |
| 013 | Stability Response Curve | smooth decline ~2 mm/deg |
| 014 | Limiting Edge Analysis (center) | V2-V0 only |
| 015 | Geometric Mechanism Verification | ~50 mm offset; traced to path vs center |
| 016 | Full-Path Geometric Reconstruction | max error 5.0e-7 m; crossing matched |
| 017 | Edge Distribution Analysis | V2-V0 59%, V1-V2 30%, V0-V1 11% |
| 018 | Edge Transition Geometry | 208 transitions; 4 patterns |
| 019 | Transition Resolution Convergence | 208 stable across 200–1600; tie error ∝ 1/N |
| 020 | Continuous Transition Localization | 208 reproduced; 4 patterns matched |

---

## Binding result (adopted)

> **Continuous localization reproduced all 208 effective limiting-edge
> transitions previously identified through sampled path evaluation,
> including the same four transition patterns and their respective counts.
> The continuous solver additionally identified 210 non-effective pairwise
> ties, where equality between two edge margins did not change the identity
> of the limiting edge. The numerical residuals were at machine-precision
> scale. Sampled and continuously localized transition positions differed
> by a mean of 0.1073° and a maximum of 0.2236°.**

**Pattern counts (binding):**

| Pattern | Count |
|---|---|
| V1-V2 → V2-V0 | 81 |
| V0-V1 → V1-V2 | 46 |
| V2-V0 → V0-V1 | 46 |
| V2-V0 → V1-V2 | 35 |
| **Total effective** | **208** |
| **Non-effective ties** | **210** |

---

## What is established

- The 208 effective transitions are a **geometric property of the model**,
  not a sampling artifact: reproduced identically at resolutions 200, 400,
  800, 1600, and by the continuous solver.
- The four transition patterns are **reproduced exactly** by an
  independent continuous method (bisection on the margin-equality
  equations), not just by resampling.
- The limiting-edge distribution across the path is
  **V2-V0 59%, V1-V2 30%, V0-V1 11%** at resolution 1600.
- The stability threshold for K-3.2 in this model is **36.95° ± 0.05°**,
  symmetric on the negative side (exp_011).

## What is NOT established

- The transition structure is **not** claimed as a general law for all
  support triangles or all contact systems. It is established **within
  the specific experimental model** adopted here.
- The **positions** of the transitions agree with sampled localization
  *within sampling resolution* (max 0.2236° < 0.225°), but a systematic
  bias has **not** been ruled out. A distribution-and-sign analysis of
  the position differences (beyond mean and max) would be required to
  exclude such bias. This does not affect the count or pattern agreement.

---

## Retention

Files of experiments 009–020 are retained as a **continuous evidence
record** under `experiments/exp_009_*` … `experiments/exp_020_*`.
No further experiment is added for the purpose of re-establishing the
count or the patterns — that has already been done by the continuous
method.

---

## Next stage

K-3.2 experimental campaign is **closed**. Next experiment family (per
the original sequence: K-3.1 → K-3.2 → next element) is deferred to a
new decision, not opened here.
