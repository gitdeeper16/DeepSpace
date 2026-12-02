# K-3.3 Lateral Symmetry-Breaking Campaign — Closed

**Status:** Closed (documentation).
**Scope:** Experimental characterization of K-3.3 lateral symmetry-breaking perturbation
under the numerical rover model adopted in exp_001–exp_039.
**Not a general law.** The findings below are established within the
specific experimental model, not as a general claim about other geometries
or contact systems.

---

## Experiments (032–039)

| # | Title | Key result |
|---|---|---|
| 032 | Symmetry-Breaking Perturbation | residual and margins respond to lateral offset |
| 033 | Signed Symmetry-Breaking Response | response symmetric about alpha=0; min_margin flat until threshold |
| 034 | Minimum-Margin Transition Localization | first decrease at alpha = 0.0580 m |
| 035 | Limiting-Edge Transition Localization | V1-V2 appears before min_margin decreases; not sufficient alone |
| 036 | Global-Minimum Attribution | global min shifts from (V1-V2, phi=270) to (V0-V1, phi=149.4) at 0.058 m |
| 037 | Critical-Location Transition Refinement | transition between two distinct critical locations, not continuous migration |
| 038 | Competing-Minima Crossover | crossover identified at alpha = 0.057735 m |
| 039 | Crossover Verification | crossover confirmed at 0.057735 m; global min == min(M_A, M_B) in all 8 checks |

---

## Binding result (adopted)

> **The onset of global minimum-margin degradation is governed by a
> crossover between two competing local minima, rather than by a
> continuous migration of a single critical location.**

**Crossover details (binding, within the model):**

| Item | Value |
|---|---|
| Candidate A | phi = 270 deg, limiting edge V1-V2 |
| Candidate B | phi = 150.075 deg, limiting edge V0-V1 |
| Crossover alpha | 0.057735 m |
| Before crossover | A controls the global minimum; margin flat at 0.075000 m |
| After crossover | B controls the global minimum; margin decreases |
| Global-min consistency | global_min == min(M_A, M_B) in 8/8 checks |

---

## What is established

- The transition in global minimum-margin degradation is a **crossover
  between two competing local minima**, not a continuous migration of a
  single critical location.
- Before the crossover, the global minimum is **flat** even though the
  mean margin and symmetry residual change.
- After the crossover, the global minimum tracks the **smaller of the two
  local candidates**.
- The crossover is **verified independently** at alpha = 0.057735 m
  (difference from expected: 1.5e-7 m, numerical resolution).

## What is NOT established

- The crossover value 0.057735 m is **specific to the model** (three-contact
  rover, equilateral support triangle, circular evaluation path radius
  0.05 m, delta_r = 0.10 m). It is **not** a general constant.
- The two candidate locations (270 deg, 150.075 deg) are **specific to the
  model**. Other geometries may exhibit different or more candidates.
- The crossover is a **model-level** result, not a physical measurement.

---

## Retention

Files of experiments 032–039 are retained as a **continuous evidence
record** under `experiments/exp_032_*` ... `experiments/exp_039_*`.

---

## Next stage

The K-3.3 lateral symmetry-breaking campaign is **closed**. Further
experiments (e.g., different geometries, different perturbation directions,
or different base delta_r) are **deferred to a new decision**, not opened
here.
