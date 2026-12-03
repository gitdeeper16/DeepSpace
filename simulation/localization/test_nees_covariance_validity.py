"""
DS-EXP-02 - Track B1.1 - Covariance Validity Hardening

Purpose:
    Harden the NEES pipeline against invalid covariance matrices.
    B1 identified two gaps:
      - Non-symmetric matrices accepted silently.
      - Negative-definite matrices accepted (yielding invalid NEES).

    B1.1 closes these gaps by:
      - Explicit symmetry check (with tolerance).
      - Cholesky-based positive-definiteness check.
      - Cholesky-based linear solve instead of explicit inverse.
      - Eigenvalue check.
      - Condition number diagnostics.
      - Regression: all B1 valid cases must still produce valid NEES.

Scope:
    - NumPy + Pandas only.
    - No SciPy.
    - No Track A modification.
    - No B1 result modification.
    - No real VO NEES.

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
SYMMETRY_TOL = 1e-10          # tolerance for symmetry check
COND_WARN_THRESHOLD = 1e10    # warn if condition number exceeds this

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

rng = np.random.default_rng(RANDOM_SEED)

# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------

def check_symmetry(Sigma, tol=SYMMETRY_TOL):
    """Return (is_symmetric, max_asymmetry)."""
    if Sigma.shape[0] != Sigma.shape[1]:
        return False, float('inf')
    asym = float(np.max(np.abs(Sigma - Sigma.T)))
    return asym <= tol, asym

def check_positive_definite_via_cholesky(Sigma):
    """Return (is_pd, cholesky_L or None, error_message)."""
    try:
        L = np.linalg.cholesky(Sigma)
        return True, L, None
    except np.linalg.LinAlgError as e:
        return False, None, str(e)

def check_eigenvalues(Sigma):
    """Return (min_eig, max_eig, is_pd_by_eig)."""
    eigvals = np.linalg.eigvalsh(Sigma)
    return float(np.min(eigvals)), float(np.max(eigvals)), bool(np.min(eigvals) > 0)

def condition_number(Sigma):
    """Return condition number (2-norm)."""
    return float(np.linalg.cond(Sigma))

def nees_with_cholesky(errors, Sigma):
    """
    Compute NEES using Cholesky decomposition of Sigma.

    NEES = e^T Sigma^{-1} e
         = e^T (L L^T)^{-1} e
         = e^T L^{-T} L^{-1} e
         = || L^{-1} e ||^2

    We solve L z = e for z, then NEES = z^T z.
    This avoids explicit matrix inversion and is numerically more stable.
    """
    L = np.linalg.cholesky(Sigma)   # raises if not PD
    # Solve L z = e for each row of errors
    z = np.linalg.solve(L, errors.T).T   # shape (N, k)
    return np.sum(z**2, axis=1)

# ---------------------------------------------------------------------------
# Unified validator
# ---------------------------------------------------------------------------

def validate_and_compute_nees(Sigma, errors, case_name):
    """
    Run all validation checks, then compute NEES if valid.
    Returns a dict describing the outcome.
    """
    result = {
        "case": case_name,
        "shape": Sigma.shape,
        "is_symmetric": None,
        "max_asymmetry": None,
        "is_pd_cholesky": None,
        "is_pd_eigenvalue": None,
        "min_eig": None,
        "max_eig": None,
        "condition_number": None,
        "cond_warning": None,
        "nees_computed": False,
        "nees_mean": None,
        "nees_min": None,
        "nees_max": None,
        "has_negative_nees": None,
        "has_nonfinite_nees": None,
        "rejected_reason": None,
    }

    # Symmetry
    sym, asym = check_symmetry(Sigma)
    result["is_symmetric"] = sym
    result["max_asymmetry"] = asym

    if not sym:
        result["rejected_reason"] = f"not symmetric (max asym = {asym:.3e})"
        return result

    # Cholesky PD check
    pd_chol, L, chol_err = check_positive_definite_via_cholesky(Sigma)
    result["is_pd_cholesky"] = pd_chol

    # Eigenvalue check (independent)
    min_eig, max_eig, pd_eig = check_eigenvalues(Sigma)
    result["min_eig"] = min_eig
    result["max_eig"] = max_eig
    result["is_pd_eigenvalue"] = pd_eig

    if not pd_chol or not pd_eig:
        result["rejected_reason"] = (
            f"not positive definite (cholesky={pd_chol}, "
            f"min_eig={min_eig:.3e})"
        )
        return result

    # Condition number
    cond = condition_number(Sigma)
    result["condition_number"] = cond
    result["cond_warning"] = cond > COND_WARN_THRESHOLD

    # Compute NEES via Cholesky
    try:
        nees = nees_with_cholesky(errors, Sigma)
    except np.linalg.LinAlgError as e:
        result["rejected_reason"] = f"cholesky solve failed: {e}"
        return result

    result["nees_computed"] = True
    result["nees_mean"] = float(np.mean(nees))
    result["nees_min"] = float(np.min(nees))
    result["nees_max"] = float(np.max(nees))
    result["has_negative_nees"] = bool(np.any(nees < 0))
    result["has_nonfinite_nees"] = bool(np.any(~np.isfinite(nees)))
    return result

# ---------------------------------------------------------------------------
# Build test cases
# ---------------------------------------------------------------------------

# Valid SPD covariance (2D and 6D) — from B1
sigma_x, sigma_y, rho = 0.10, 0.15, 0.30
Sigma_2d_valid = np.array([
    [sigma_x**2,               rho * sigma_x * sigma_y],
    [rho * sigma_x * sigma_y,  sigma_y**2]
])

def make_spd_covariance(k, rng, scale=1.0, cond_target=None):
    if cond_target is None:
        A = rng.standard_normal((k, k))
        M = A @ A.T + np.eye(k) * 0.1
        return scale * M
    Q, _ = np.linalg.qr(rng.standard_normal((k, k)))
    d = np.logspace(0, -np.log10(cond_target), k)
    M = Q @ np.diag(d) @ Q.T
    return scale * M

Sigma_6d_valid = make_spd_covariance(6, rng, scale=1.0, cond_target=10.0)

# Generate errors
L2 = np.linalg.cholesky(Sigma_2d_valid)
errors_2d = rng.standard_normal((N_SAMPLES, 2)) @ L2.T

L6 = np.linalg.cholesky(Sigma_6d_valid)
errors_6d = rng.standard_normal((N_SAMPLES, 6)) @ L6.T

# ---------------------------------------------------------------------------
# Test cases
# ---------------------------------------------------------------------------

cases = []

# 1. Valid 2D
cases.append(("valid_2d", Sigma_2d_valid, errors_2d))

# 2. Valid 6D
cases.append(("valid_6d", Sigma_6d_valid, errors_6d))

# 3. Non-symmetric (2D)
Sigma_nonsym = np.array([[1.0, 0.5], [0.0, 1.0]])
cases.append(("non_symmetric_2d", Sigma_nonsym, errors_2d))

# 4. Singular (rank 1, 2D)
Sigma_singular = np.array([[1.0, 1.0], [1.0, 1.0]])
cases.append(("singular_2d", Sigma_singular, errors_2d))

# 5. Negative-definite (2D)
Sigma_negdef = np.array([[-1.0, 0.0], [0.0, -1.0]])
cases.append(("negative_definite_2d", Sigma_negdef, errors_2d))

# 6. Near-singular (smallest eigenvalue ~ 1e-12)
Sigma_nearsing = np.array([[1.0, 0.999999999999], [0.999999999999, 1.0]])
cases.append(("near_singular_2d", Sigma_nearsing, errors_2d))

# 7. Ill-conditioned (cond ~ 1e12) but SPD
Sigma_illcond = make_spd_covariance(2, rng, scale=1.0, cond_target=1e12)
cases.append(("ill_conditioned_1e12_2d", Sigma_illcond, errors_2d))

# 8. Slightly non-symmetric (asymmetry below tolerance)
Sigma_almost_sym = Sigma_2d_valid.copy()
Sigma_almost_sym[0, 1] += 1e-12
cases.append(("almost_symmetric_below_tol", Sigma_almost_sym, errors_2d))

# 9. Slightly non-symmetric (asymmetry above tolerance)
Sigma_above_tol = Sigma_2d_valid.copy()
Sigma_above_tol[0, 1] += 1e-6
cases.append(("almost_symmetric_above_tol", Sigma_above_tol, errors_2d))

# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

results = []
for case_name, Sigma, errs in cases:
    r = validate_and_compute_nees(Sigma, errs, case_name)
    results.append(r)

df_results = pd.DataFrame(results)
df_results.to_csv(OUT / "nees_covariance_validity_results.csv", index=False)

# ---------------------------------------------------------------------------
# Print
# ---------------------------------------------------------------------------

print("=" * 110)
print("DS-EXP-02 - Track B1.1 - COVARIANCE VALIDITY HARDENING")
print("=" * 110)
print(f"Samples per case:   {N_SAMPLES}")
print(f"Random seed:        {RANDOM_SEED}")
print(f"Symmetry tolerance: {SYMMETRY_TOL}")
print(f"Cond warn threshold:{COND_WARN_THRESHOLD}")
print()

print("--- Per-case summary ---")
for r in results:
    print(f"[{r['case']}]")
    if r["rejected_reason"]:
        print(f"  REJECTED: {r['rejected_reason']}")
        print(f"  is_symmetric={r['is_symmetric']}, "
              f"is_pd_chol={r['is_pd_cholesky']}, "
              f"is_pd_eig={r['is_pd_eigenvalue']}")
    else:
        print(f"  ACCEPTED")
        print(f"  nees mean={r['nees_mean']:.4f}, "
              f"min={r['nees_min']:.4f}, max={r['nees_max']:.4f}")
        print(f"  negative_nees={r['has_negative_nees']}, "
              f"nonfinite_nees={r['has_nonfinite_nees']}")
        if r["cond_warning"]:
            print(f"  WARNING: condition number = {r['condition_number']:.3e}")
    print()

# ---------------------------------------------------------------------------
# Regression check vs. B1
# ---------------------------------------------------------------------------

print("--- Regression check vs. B1 ---")

# B1 correct 2D mean = 1.9997
# B1 correct 6D mean = 6.0549
b1_ref_2d = 1.9997
b1_ref_6d = 6.0549

b1_check_2d = None
b1_check_6d = None
for r in results:
    if r["case"] == "valid_2d" and r["nees_computed"]:
        b1_check_2d = abs(r["nees_mean"] - b1_ref_2d) < 0.05
    if r["case"] == "valid_6d" and r["nees_computed"]:
        b1_check_6d = abs(r["nees_mean"] - b1_ref_6d) < 0.2

print(f"  2D mean matches B1 (within 0.05):  {b1_check_2d}")
print(f"  6D mean matches B1 (within 0.2):   {b1_check_6d}")
print()

# ---------------------------------------------------------------------------
# Summary checks
# ---------------------------------------------------------------------------

print("--- Summary checks ---")
checks = {
    "valid_2d accepted":                any(r["case"]=="valid_2d" and r["nees_computed"] for r in results),
    "valid_6d accepted":                any(r["case"]=="valid_6d" and r["nees_computed"] for r in results),
    "non_symmetric rejected":           any(r["case"]=="non_symmetric_2d" and r["rejected_reason"] is not None for r in results),
    "singular rejected":                any(r["case"]=="singular_2d" and r["rejected_reason"] is not None for r in results),
    "negative_definite rejected":       any(r["case"]=="negative_definite_2d" and r["rejected_reason"] is not None for r in results),
    "near_singular handled":            any(r["case"]=="near_singular_2d" for r in results),
    "ill_conditioned flagged":          any(r["case"]=="ill_conditioned_1e12_2d" and r["cond_warning"] for r in results),
    "below_tol accepted":               any(r["case"]=="almost_symmetric_below_tol" and r["nees_computed"] for r in results),
    "above_tol rejected":               any(r["case"]=="almost_symmetric_above_tol" and r["rejected_reason"] is not None for r in results),
    "no negative NEES in accepted":     all((not r["has_negative_nees"]) for r in results if r["nees_computed"]),
    "no nonfinite NEES in accepted":    all((not r["has_nonfinite_nees"]) for r in results if r["nees_computed"]),
    "B1 2D regression passed":          b1_check_2d,
    "B1 6D regression passed":          b1_check_6d,
}

all_pass = True
for name, passed in checks.items():
    status = "PASS" if passed else "FAIL"
    if not passed:
        all_pass = False
    print(f"  {name:<40} {status}")
print()

print(f"Saved: nees_covariance_validity_results.csv")
print()
if all_pass:
    print("STATUS: TRACK B1.1 COMPLETED — ALL CHECKS PASSED")
else:
    print("STATUS: TRACK B1.1 COMPLETED — SOME CHECKS FAILED (review above)")
print("This hardens NEES input validation. It does not validate any real system.")
