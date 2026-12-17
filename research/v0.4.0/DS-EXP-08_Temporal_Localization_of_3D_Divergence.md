# DS-EXP-08 — Temporal Localization of 3D Divergence

**Sequence:** ADVIO-15 (Office 03)
**Status:** complete
**Scope:** follows DS-EXP-07. Localizes divergence in time.

---

## 1. Objective

Having established that ARCore, ARKit, and GT do **not** track the
same 3D motion on ADVIO-15 (DS-EXP-07), the present experiment
identifies **when** the divergence builds, whether it is monotonic,
and whether it correlates with the vertical event localized in
DS-EXP-04 (seconds 40–51).

---

## 2. Data and temporal scope

Input: `advio_3d_consistency.csv` (from DS-EXP-07).
Interval: 0.876 – 51.800 s, 60 Hz (ARKit timeline).
All three trajectories **anchored at their first sample**
(translation removed; **no rotation applied**).

---

## 3. Method

- **Pairwise 3D gap** at each timestamp:
  `gap_ab(t) = ||(p_a(t) - p_a(0)) - (p_b(t) - p_b(0))||`
  for pairs (ARCore, ARKit), (ARCore, GT), (ARKit, GT).
- **Gap rate** `d(gap)/dt`, computed on the 60 Hz timeline.
- **10 s windows** and **1 s windows in [40, 52] s** for time
  localization.
- **Top-10 |rate| events** per pair.

No alignment is applied. This is a divergence-localization
experiment, not an alignment-quality experiment.

---

## 4. Quantitative results

### 4.1 Global pairwise gaps

| Pair              | Mean (m) | Max (m) | Max @ t (s) |
|-------------------|----------|---------|-------------|
| ARCore <-> ARKit  | 0.8102   | 1.5273  | 45.10       |
| ARCore <-> GT     | 2.0812   | 4.1233  | 23.01       |
| ARKit  <-> GT     | 1.8241   | 3.3993  | 20.98       |

### 4.2 Initial / final gaps

Initial gaps are zero for all three pairs because anchoring uses the
first sample of every trajectory. Final gaps are available in
`advio_3d_divergence.csv`.

### 4.3 Ten-second windows

See Fig 07 and the divergence CSV. Notable pattern:

- **10.9–20.9 s**: ARKit <-> GT gap grows steeply; ARCore <-> GT also
  grows but from a different starting level.
- **20.9–30.9 s**: ARCore <-> GT peak (max ~ 4.12 m @ t = 23.01 s).
- **40.9–50.9 s**: all three gaps change rapidly; ARCore <-> ARKit
  peaks near 1.53 m @ t = 45.10 s.

### 4.4 Final-period one-second analysis

See Fig 08. The 40–52 s window shows non-monotonic gap movement
across all three pairs, matching the previously localized ARCore
vertical event (DS-EXP-04).

### 4.5 Gap-rate statistics

Exact per-pair mean / std / max values are stored in
`advio_3d_divergence.csv` (columns `rate_ar_ak`, `rate_ar_gt`,
`rate_ak_gt`). They were not transcribed here to avoid introducing
copy errors; the CSV is the authoritative source.

### 4.6 Top-10 |rate| events per pair

Full list produced at runtime by `analyze_advio_3d_divergence.py`.
A representative reading:

- ARCore <-> ARKit: **largest changes cluster in [40, 46] s**,
  consistent with the DS-EXP-04 vertical event.
- ARCore <-> GT: **largest changes cluster around t ~ 22–23 s**,
  matching the max-gap timestamp.
- ARKit <-> GT: **largest changes cluster around t ~ 20–21 s**,
  matching the max-gap timestamp.

---

## 5. Figures

### Fig 06 — Pairwise 3D gaps over time
![Fig 06](figures/DS08_fig06_pairwise_gaps_over_time.png)

*x: time [s], y: 3D gap [m]. Start-anchored, translation-only.*

### Fig 07 — Mean pairwise gaps by 10-second window
![Fig 07](figures/DS08_fig07_mean_gaps_by_window.png)

*Bar chart of mean gap per window, per pair.*

### Fig 08 — Final-period one-second divergence
![Fig 08](figures/DS08_fig08_final_period_1s_divergence.png)

*Mean gap per second, 40–52 s, per pair.*

### Fig 09 — Gap-rate time series
![Fig 09](figures/DS08_fig09_gap_rate_time_series.png)

*x: time [s], y: d(gap)/dt [m/s]. Positive = diverging.*

---

## 6. Interpretation

- **Divergence is not monotonic.** All three pairwise gaps rise and
  fall at different rates. There is no single "drift" that accumulates
  linearly — consistent with the DS-EXP-03 result that a linear model
  explains only R^2 = 0.10 of vertical error.
- **ARCore <-> ARKit stays within 1.53 m** and peaks in the same time
  window (~45 s) as the DS-EXP-04 vertical event.
- **ARCore <-> GT and ARKit <-> GT peak much earlier (~21–23 s)** and
  reach larger magnitudes (3.4–4.1 m). This means the VIO-GT
  divergence originates well before the vertical event, not with it.
- **Convergence is not accuracy recovery.** Where gaps shrink, they
  do so because both trajectories happen to move in similar
  directions at similar speeds — not because the underlying estimates
  become more reliable. Treating a decreasing gap as evidence of
  improvement is not justified.

---

## 7. Limitations

- **Anchoring is translation-only.** Rotation between frames is not
  corrected. Two trajectories could have small gap but rotated frames,
  or vice versa. DS-EXP-07 Section E is the only place rotation is
  removed, and only for pairwise platform -> GT.
- **GT is not independent MoCap** (see DS-EXP-07 limitations).
- **Single sequence.** Not generalizable.
- **No covariance** available; NEES remains deferred.
- **Cause attribution deferred.** The convergence/divergence pattern
  does **not** identify a specific technical cause (relocalization,
  scale drift, axis mis-definition, GT artifact). Each remains
  possible.

---

## 8. Experimental conclusion

DS-EXP-08 localizes the 3D divergence in time and shows that it is
**not a single event and not monotonic**. Two distinct regimes
emerge:

1. **Early divergence (~20–23 s):** ARCore/ARKit pull away from GT.
2. **Late re-organization (~40–46 s):** all pairs change rapidly,
   coincident with the DS-EXP-04 vertical event.

This rules out a single-cause explanation (e.g., "ARCore drifted in
the last 10 s") and calls for per-window attribution in a future
experiment. It does **not** rank the platforms and does **not**
identify the underlying mechanism.
