"""
DS-EXP-02 - Track B2 - Statistical Chi-square Validation

Validates that the empirical distribution of NEES is statistically
consistent with the theoretical chi-square distribution chi2_k,
for correctly calibrated covariance, and detects miscalibration.

Requires SciPy. Run with: python simulation/localization/test_nees_chi2.py
"""

import numpy as np
import pandas as pd
from pathlib import Path
from scipy import stats
import scipy

N_SAMPLES = 2000
RANDOM_SEED = 42
SYMMETRY_TOL = 1e-10

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

rng = np.random.default_rng(RANDOM_SEED)

def check_symmetry(Sigma, tol=SYMMETRY_TOL):
    asym = float(np.max(np.abs(Sigma - Sigma.T)))
    return asym <= tol, asym

def is_pd_cholesky(Sigma):
    try:
        np.linalg.cholesky(Sigma)
        return True
    except np.linalg.LinAlgError:
        return False

def nees_cholesky(errors, Sigma):
    L = np.linalg.cholesky(Sigma)
    z = np.linalg.solve(L, errors.T).T
    return np.sum(z**2, axis=1)

def validate(Sigma):
    ok_sym, asym = check_symmetry(Sigma)
    if not ok_sym:
        return False, f"asym={asym:.3e}"
    if not is_pd_cholesky(Sigma):
        return False, "not PD"
    return True, None

def make_spd_covariance(k, rng, scale=1.0, cond_target=None):
    if cond_target is None:
        A = rng.standard_normal((k, k))
        M = A @ A.T + np.eye(k) * 0.1
        return scale * M
    Q, _ = np.linalg.qr(rng.standard_normal((k, k)))
    d = np.logspace(0, -np.log10(cond_target), k)
    M = Q @ np.diag(d) @ Q.T
    return scale * M

# --- Build covariances and errors ---
sigma_x, sigma_y, rho = 0.10, 0.15, 0.30
Sigma_2d = np.array([
    [sigma_x**2, rho * sigma_x * sigma_y],
    [rho * sigma_x * sigma_y, sigma_y**2]
])
L2 = np.linalg.cholesky(Sigma_2d)
errors_2d = rng.standard_normal((N_SAMPLES, 2)) @ L2.T

Sigma_6d = make_spd_covariance(6, rng, scale=1.0, cond_target=10.0)
L6 = np.linalg.cholesky(Sigma_6d)
errors_6d = rng.standard_normal((N_SAMPLES, 6)) @ L6.T

def chi2_quantiles(k, confidence):
    alpha = 1.0 - confidence
    return (float(stats.chi2.ppf(alpha / 2.0, df=k)),
            float(stats.chi2.ppf(1.0 - alpha / 2.0, df=k)))

def evaluate_case(name, errors, Sigma_declared, k):
    ok, reason = validate(Sigma_declared)
    if not ok:
        return {"case": name, "k": k, "status": "INVALID_INPUT", "reason": reason}

    nees = nees_cholesky(errors, Sigma_declared)
    mean_nees = float(np.mean(nees))
    var_nees = float(np.var(nees, ddof=0))

    cov_95 = chi2_quantiles(k, 0.95)
    cov_99 = chi2_quantiles(k, 0.99)
    frac_in_95 = float(np.mean((nees >= cov_95[0]) & (nees <= cov_95[1])))
    frac_in_99 = float(np.mean((nees >= cov_99[0]) & (nees <= cov_99[1])))

    up_95 = float(stats.chi2.ppf(0.95, df=k))
    up_99 = float(stats.chi2.ppf(0.99, df=k))
    frac_below_95 = float(np.mean(nees <= up_95))
    frac_below_99 = float(np.mean(nees <= up_99))

    ks_stat, ks_pvalue = stats.kstest(nees, "chi2", args=(k,))

    return {
        "case": name, "k": k, "n": int(len(nees)),
        "mean_nees": mean_nees, "expected_mean": float(k),
        "mean_ratio": mean_nees / k,
        "var_nees": var_nees, "expected_var": float(2 * k),
        "var_ratio": var_nees / (2 * k),
        "cov95_lower": cov_95[0], "cov95_upper": cov_95[1],
        "cov99_lower": cov_99[0], "cov99_upper": cov_99[1],
        "frac_in_95": frac_in_95, "frac_in_99": frac_in_99,
        "upper95_threshold": up_95, "upper99_threshold": up_99,
        "frac_below_95": frac_below_95, "frac_below_99": frac_below_99,
        "ks_stat": float(ks_stat), "ks_pvalue": float(ks_pvalue),
        "status": "OK",
    }

cases = [
    evaluate_case("2d_correct", errors_2d, Sigma_2d, 2),
    evaluate_case("2d_x2", errors_2d, 2.0 * Sigma_2d, 2),
    evaluate_case("2d_x0.5", errors_2d, 0.5 * Sigma_2d, 2),
    evaluate_case("6d_correct", errors_6d, Sigma_6d, 6),
    evaluate_case("6d_x2", errors_6d, 2.0 * Sigma_6d, 6),
    evaluate_case("6d_x0.5", errors_6d, 0.5 * Sigma_6d, 6),
]

df = pd.DataFrame(cases)
df.to_csv(OUT / "nees_chi2_results.csv", index=False)

print("=" * 110)
print("DS-EXP-02 - Track B2 - STATISTICAL CHI-SQUARE VALIDATION")
print("=" * 110)
print(f"Samples per case: {N_SAMPLES}")
print(f"Random seed:      {RANDOM_SEED}")
print(f"SciPy version:    {scipy.__version__}")
print()

for c in cases:
    print(f"--- [{c['case']}] (k={c['k']}) ---")
    if c["status"] != "OK":
        print(f"  STATUS: {c['status']}  reason: {c.get('reason')}")
        print()
        continue
    print(f"  Mean NEES:           {c['mean_nees']:.4f}  (expected {c['expected_mean']:.1f}, ratio {c['mean_ratio']:.4f})")
    print(f"  Var NEES:            {c['var_nees']:.4f}  (expected {c['expected_var']:.1f}, ratio {c['var_ratio']:.4f})")
    print(f"  95% CI (chi2):       [{c['cov95_lower']:.4f}, {c['cov95_upper']:.4f}]")
    print(f"  99% CI (chi2):       [{c['cov99_lower']:.4f}, {c['cov99_upper']:.4f}]")
    print(f"  Empirical in 95% CI: {c['frac_in_95']:.4f}  (expected 0.9500)")
    print(f"  Empirical in 99% CI: {c['frac_in_99']:.4f}  (expected 0.9900)")
    print(f"  KS statistic:        {c['ks_stat']:.4f}")
    print(f"  KS p-value:          {c['ks_pvalue']:.6f}  (>0.05 = consistent with chi2)")
    print()

print("--- Summary checks ---")
checks = {}
for c in cases:
    if c["status"] != "OK":
        continue
    if c["case"] == "2d_correct":
        checks["2d_correct_mean_ratio"] = abs(c["mean_ratio"] - 1.0) < 0.05
        checks["2d_correct_var_ratio"] = abs(c["var_ratio"] - 1.0) < 0.10
        checks["2d_correct_coverage_95"] = abs(c["frac_in_95"] - 0.95) < 0.03
        checks["2d_correct_coverage_99"] = abs(c["frac_in_99"] - 0.99) < 0.015
        checks["2d_correct_ks_consistent"] = c["ks_pvalue"] > 0.05
    if c["case"] == "6d_correct":
        checks["6d_correct_mean_ratio"] = abs(c["mean_ratio"] - 1.0) < 0.05
        checks["6d_correct_var_ratio"] = abs(c["var_ratio"] - 1.0) < 0.10
        checks["6d_correct_coverage_95"] = abs(c["frac_in_95"] - 0.95) < 0.03
        checks["6d_correct_coverage_99"] = abs(c["frac_in_99"] - 0.99) < 0.015
        checks["6d_correct_ks_consistent"] = c["ks_pvalue"] > 0.05
    if c["case"] == "2d_x2":
        checks["2d_x2_mean_ratio_halved"] = abs(c["mean_ratio"] - 0.5) < 0.05
    if c["case"] == "2d_x0.5":
        checks["2d_x0.5_mean_ratio_doubled"] = abs(c["mean_ratio"] - 2.0) < 0.10
    if c["case"] == "6d_x2":
        checks["6d_x2_mean_ratio_halved"] = abs(c["mean_ratio"] - 0.5) < 0.05
    if c["case"] == "6d_x0.5":
        checks["6d_x0.5_mean_ratio_doubled"] = abs(c["mean_ratio"] - 2.0) < 0.10

all_pass = True
for name, passed in checks.items():
    status = "PASS" if passed else "FAIL"
    if not passed:
        all_pass = False
    print(f"  {name:<40} {status}")

print()
print(f"Saved: nees_chi2_results.csv")
print()
if all_pass:
    print("STATUS: TRACK B2 COMPLETED — ALL CHECKS PASSED")
else:
    print("STATUS: TRACK B2 COMPLETED — REVIEW FAILED CHECKS")
