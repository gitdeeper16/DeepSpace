"""
DS-EXP-02 - Track B1 - Synthetic NEES Validation

Purpose:
    Validate the numerical correctness of NEES computation on synthetic data
    with known ground truth and known covariance, using NumPy and Pandas only.

    This is NOT a covariance-calibration experiment on real data.
    It is a measurement-tool validation for NEES.

Scope:
    - Synthetic Gaussian errors with known covariance.
    - NEES computed for each sample.
    - Theoretical properties checked (E[NEES], Var[NEES] for chi2_k).
    - Edge cases: singular covariance, non-positive-definite matrix.
    - Independent reference computation for cross-check.
    - Reproducibility with fixed seeds.

    No SciPy. No simulation engine. No real VO data.
    No chi-square statistical test (deferred until SciPy is installed).

Dimension:
    Primary test: 2D (k=2). Expected E[NEES] = 2, Var[NEES] = 4.
    Secondary test: 6D (k=6). Expected E[NEES] = 6, Var[NEES] = 12.

RNG method:
    Sequential draws per RNG_CONVENTION.md.
"""

import numpy as np
import pandas as pd
from pathlib import Path

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

N_SAMPLES = 2000
RANDOM_SEED = 42

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

rng = np.random.default_rng(RANDOM_SEED)

# ---------------------------------------------------------------------------
# Helper: build a random SPD covariance matrix
# ---------------------------------------------------------------------------

def make_spd_covariance(k, rng, scale=1.0, cond_target=None):
    """
    Build a k x k symmetric positive definite matrix.
    If cond_target is given, we construct Q diag(d) Q^T with
    condition number approx cond_target.
    """
    if cond_target is None:
        A = rng.standard_normal((k, k))
        M = A @ A.T + np.eye(k) * 0.1
        return scale * M

    Q, _ = np.linalg.qr(rng.standard_normal((k, k)))
    d = np.logspace(0, -np.log10(cond_target), k)
    M = Q @ np.diag(d) @ Q.T
    return scale * M

# ---------------------------------------------------------------------------
# Helper: reference NEES via explicit loop (independent of einsum)
# ---------------------------------------------------------------------------

def nees_reference_loop(errors, Sigma):
    """Reference implementation: explicit loop, explicit inverse."""
    Sigma_inv = np.linalg.inv(Sigma)
    n = errors.shape[0]
    out = np.empty(n)
    for i in range(n):
        e = errors[i]
        out[i] = float(e @ Sigma_inv @ e)
    return out

# ---------------------------------------------------------------------------
# Helper: NEES via einsum (efficient, to be cross-checked)
# ---------------------------------------------------------------------------

def nees_einsum(errors, Sigma):
    Sigma_inv = np.linalg.inv(Sigma)
    return np.einsum('ij,jk,ik->i', errors, Sigma_inv, errors)

# ---------------------------------------------------------------------------
# Generate synthetic 2D errors from N(0, Sigma_true)
# ---------------------------------------------------------------------------

sigma_x = 0.10
sigma_y = 0.15
rho = 0.30

Sigma_true_2d = np.array([
    [sigma_x**2,               rho * sigma_x * sigma_y],
    [rho * sigma_x * sigma_y,  sigma_y**2]
])

L = np.linalg.cholesky(Sigma_true_2d)
z = rng.standard_normal((N_SAMPLES, 2))
errors_2d = z @ L.T

# ---------------------------------------------------------------------------
# Compute NEES under three declarations (2D)
# ---------------------------------------------------------------------------

nees_2d_correct = nees_einsum(errors_2d, Sigma_true_2d)
nees_2d_2x      = nees_einsum(errors_2d, 2.0 * Sigma_true_2d)
nees_2d_half    = nees_einsum(errors_2d, 0.5 * Sigma_true_2d)

# ---------------------------------------------------------------------------
# Cross-check: einsum vs reference loop
# ---------------------------------------------------------------------------

ref_check = nees_reference_loop(errors_2d, Sigma_true_2d)
max_abs_delta_ref = float(np.max(np.abs(nees_2d_correct - ref_check)))
ref_check_passed = max_abs_delta_ref < 1e-12

# ---------------------------------------------------------------------------
# Build a 6D SPD covariance and test 6D NEES
# ---------------------------------------------------------------------------

Sigma_true_6d = make_spd_covariance(6, rng, scale=1.0, cond_target=10.0)

L6 = np.linalg.cholesky(Sigma_true_6d)
z6 = rng.standard_normal((N_SAMPLES, 6))
errors_6d = z6 @ L6.T

nees_6d_correct = nees_einsum(errors_6d, Sigma_true_6d)
nees_6d_2x      = nees_einsum(errors_6d, 2.0 * Sigma_true_6d)
nees_6d_half    = nees_einsum(errors_6d, 0.5 * Sigma_true_6d)

# Cross-check 6D
ref_check_6d = nees_reference_loop(errors_6d, Sigma_true_6d)
max_abs_delta_ref_6d = float(np.max(np.abs(nees_6d_correct - ref_check_6d)))
ref_check_6d_passed = max_abs_delta_ref_6d < 1e-10

# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------

edge_results = []

# Edge 1: singular matrix (rank 1) -> should raise on inverse
try:
    Sigma_singular = np.array([[1.0, 1.0], [1.0, 1.0]])
    _ = np.linalg.inv(Sigma_singular)
    edge_results.append({
        "case": "singular_matrix",
        "expected": "raises",
        "outcome": "no_raise",
        "passed": False
    })
except np.linalg.LinAlgError:
    edge_results.append({
        "case": "singular_matrix",
        "expected": "raises",
        "outcome": "LinAlgError",
        "passed": True
    })

# Edge 2: non-symmetric matrix -> inverse returns something, but it's not a covariance
try:
    Sigma_nonsym = np.array([[1.0, 0.5], [0.0, 1.0]])
    Sigma_inv = np.linalg.inv(Sigma_nonsym)
    # Should not be used as covariance, but we document that np.linalg.inv
    # does not raise for non-symmetric matrices
    edge_results.append({
        "case": "non_symmetric_matrix",
        "expected": "silently accepted by inv (documented limitation)",
        "outcome": "accepted",
        "passed": False  # we consider this a limitation, not a pass
    })
except np.linalg.LinAlgError:
    edge_results.append({
        "case": "non_symmetric_matrix",
        "expected": "raises",
        "outcome": "LinAlgError",
        "passed": True
    })

# Edge 3: negative-definite matrix
try:
    Sigma_negdef = np.array([[-1.0, 0.0], [0.0, -1.0]])
    Sigma_inv = np.linalg.inv(Sigma_negdef)
    edge_results.append({
        "case": "negative_definite_matrix",
        "expected": "inv succeeds but NEES becomes negative -> invalid",
        "outcome": "inv succeeded",
        "passed": False  # documented limitation
    })
except np.linalg.LinAlgError:
    edge_results.append({
        "case": "negative_definite_matrix",
        "expected": "raises",
        "outcome": "LinAlgError",
        "passed": True
    })

# Edge 4: very ill-conditioned matrix (cond ~ 1e12)
Sigma_illcond = make_spd_covariance(2, rng, scale=1.0, cond_target=1e12)
try:
    nees_illcond = nees_einsum(errors_2d[:100], Sigma_illcond)
    finite = bool(np.all(np.isfinite(nees_illcond)))
    edge_results.append({
        "case": "ill_conditioned_1e12",
        "expected": "finite values, numerically sensitive",
        "outcome": "finite" if finite else "non-finite",
        "passed": finite
    })
except np.linalg.LinAlgError:
    edge_results.append({
        "case": "ill_conditioned_1e12",
        "expected": "raises or finite",
        "outcome": "LinAlgError",
        "passed": True
    })

# ---------------------------------------------------------------------------
# Statistical properties (theoretical checks, no SciPy)
# ---------------------------------------------------------------------------

def report_props(name, nees, k):
    return {
        "case": name,
        "k": k,
        "n": len(nees),
        "mean_nees": float(np.mean(nees)),
        "expected_mean": float(k),
        "ratio_mean_to_expected": float(np.mean(nees) / k),
        "var_nees": float(np.var(nees)),
        "expected_var": float(2 * k),
        "ratio_var_to_expected": float(np.var(nees) / (2 * k)),
        "median_nees": float(np.median(nees)),
        "min_nees": float(np.min(nees)),
        "max_nees": float(np.max(nees)),
    }

results_2d = [
    report_props("declared_correct", nees_2d_correct, 2),
    report_props("declared_2x", nees_2d_2x, 2),
    report_props("declared_half", nees_2d_half, 2),
]

results_6d = [
    report_props("declared_correct", nees_6d_correct, 6),
    report_props("declared_2x", nees_6d_2x, 6),
    report_props("declared_half", nees_6d_half, 6),
]

# ---------------------------------------------------------------------------
# Save
# ---------------------------------------------------------------------------

df_2d = pd.DataFrame({
    "sample": np.arange(N_SAMPLES),
    "err_x": errors_2d[:, 0],
    "err_y": errors_2d[:, 1],
    "nees_correct": nees_2d_correct,
    "nees_2x": nees_2d_2x,
    "nees_half": nees_2d_half
})
df_2d.to_csv(OUT / "nees_synthetic_2d_runs.csv", index=False)
pd.DataFrame(results_2d).to_csv(OUT / "nees_synthetic_2d_summary.csv", index=False)

df_6d = pd.DataFrame(np.column_stack([errors_6d, nees_6d_correct, nees_6d_2x, nees_6d_half]),
                     columns=["e1","e2","e3","e4","e5","e6",
                              "nees_correct","nees_2x","nees_half"])
df_6d.to_csv(OUT / "nees_synthetic_6d_runs.csv", index=False)
pd.DataFrame(results_6d).to_csv(OUT / "nees_synthetic_6d_summary.csv", index=False)

pd.DataFrame(edge_results).to_csv(OUT / "nees_synthetic_edge_cases.csv", index=False)

# ---------------------------------------------------------------------------
# Print
# ---------------------------------------------------------------------------

print("=" * 88)
print("DS-EXP-02 - Track B1 - SYNTHETIC NEES VALIDATION")
print("=" * 88)
print(f"Samples:          {N_SAMPLES}")
print(f"Random seed:      {RANDOM_SEED}")
print()
print("--- Cross-check: einsum vs explicit-loop reference ---")
print(f"2D max |delta|:   {max_abs_delta_ref:.2e}   PASSED: {ref_check_passed}")
print(f"6D max |delta|:   {max_abs_delta_ref_6d:.2e}   PASSED: {ref_check_6d_passed}")
print()
print("--- 2D NEES (expected mean=2.0, var=4.0) ---")
print(pd.DataFrame(results_2d).to_string(index=False, float_format=lambda x: f"{x:.4f}"))
print()
print("--- 6D NEES (expected mean=6.0, var=12.0) ---")
print(pd.DataFrame(results_6d).to_string(index=False, float_format=lambda x: f"{x:.4f}"))
print()
print("--- Edge cases ---")
print(pd.DataFrame(edge_results).to_string(index=False))
print()
print("--- Overall checks ---")
checks = {
    "einsum_2d_matches_reference": ref_check_passed,
    "einsum_6d_matches_reference": ref_check_6d_passed,
    "2d_correct_mean_near_2":      abs(results_2d[0]["mean_nees"] - 2.0) < 0.2,
    "2d_2x_mean_near_1":           abs(results_2d[1]["mean_nees"] - 1.0) < 0.15,
    "2d_half_mean_near_4":         abs(results_2d[2]["mean_nees"] - 4.0) < 0.4,
    "6d_correct_mean_near_6":      abs(results_6d[0]["mean_nees"] - 6.0) < 0.5,
    "6d_2x_mean_near_3":           abs(results_6d[1]["mean_nees"] - 3.0) < 0.3,
    "6d_half_mean_near_12":        abs(results_6d[2]["mean_nees"] - 12.0) < 1.0,
}
for name, passed in checks.items():
    print(f"  {name:<40} {'PASS' if passed else 'FAIL'}")
print()
print(f"Files saved in: {OUT}")
print(f"  - nees_synthetic_2d_runs.csv")
print(f"  - nees_synthetic_2d_summary.csv")
print(f"  - nees_synthetic_6d_runs.csv")
print(f"  - nees_synthetic_6d_summary.csv")
print(f"  - nees_synthetic_edge_cases.csv")
print()
print("STATUS: TRACK B1 COMPLETED")
print("This validates NEES computation, not covariance calibration in any real system.")
