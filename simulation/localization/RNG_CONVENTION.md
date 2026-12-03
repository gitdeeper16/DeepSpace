# RNG Convention — DS-EXP-01

**Status:** APPROVED — 2026-12-02
**Applies to:** All simulation/localization experiments

---

## Approved Method: Sequential

All random noise in DS-EXP-01 must be drawn sequentially, one step at a time:

```python
rng = np.random.default_rng(seed)
for i in range(1, N_STEPS):
    noise = rng.normal(0, std, 2)
    position[i] = position[i-1] + delta + noise
```

Not vectorized:

```python
rng = np.random.default_rng(seed)
noise_matrix = rng.normal(0, std, (N_STEPS, 2))  # WRONG
for i in range(1, N_STEPS):
    position[i] = position[i-1] + delta + noise_matrix[i]
```

---

Reason

Sequential and vectorized draws consume the RNG stream in different orders.
With the same seed, they produce different sequences. The difference is not
an error, but it makes results from the two methods non-comparable.

Evidence (from audit_rng_consistency.py, 30 seeds, WHEEL_STD=0.05):

Method Mean error (m)
Sequential 0.45991
Vectorized 0.46742
Difference 0.00751
Max per-seed difference 0.08741
Identical False

Sequential is closer to the physical model: noise added at each step.

---

Consequence

Experiments that used vectorized noise must be re-run before comparison:

Experiment Method used Action
test_position_error.py Sequential No change
test_position_error_seed_sweep.py Sequential No change
test_vo_noise_sensitivity.py Sequential No change
test_vo_crossover.py Vectorized Re-run required
audit_rng_consistency.py Compares both Kept as documentation

---

For Future Experiments

Every new experiment must:

1. Use sequential draws.
2. State this in the file header.
3. Not mix methods within the same experiment.

If a future experiment intentionally uses vectorized noise, it must:

1. State this explicitly in the header.
2. Not be compared to sequential results without re-running.
