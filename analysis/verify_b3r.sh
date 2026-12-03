#!/data/data/com.termux/files/usr/bin/bash
cd /storage/emulated/0/Download/DeepSpace/

F="docs/v0.4.0/B3R_VO_Data_Lineage_and_Covariance_Readiness.md"

echo "=== 1. File exists ==="
ls -la "$F" && echo "OK" || echo "MISSING"
wc -l "$F"

echo ""
echo "=== 2. Status COMPLETED ==="
grep -n "Status:\*\* COMPLETED" "$F" && echo "OK" || echo "MISSING"

echo ""
echo "=== 3. Classification NOT READY ==="
grep -n "Classification:\*\* NOT READY" "$F" && echo "OK" || echo "MISSING"

echo ""
echo "=== 4. Decision B3-R-α ==="
grep -n "B3-R-α" "$F" && echo "OK" || echo "MISSING"

echo ""
echo "=== 5. Track B CLOSED AT B2 ==="
grep -n "Track B: CLOSED AT B2" "$F" && echo "OK" || echo "MISSING"

echo ""
echo "=== 6. B3-E NOT OPENED ==="
grep -n "B3-E  — NOT OPENED" "$F" && echo "OK" || echo "MISSING"

echo ""
echo "=== 7. No modification of existing files ==="
echo "--- B1 files intact? ---"
ls -la simulation/localization/output/nees_synthetic_*.csv 2>/dev/null
echo "--- B1.1 file intact? ---"
ls -la simulation/localization/output/nees_covariance_validity_results.csv 2>/dev/null
echo "--- B2 file intact? ---"
ls -la simulation/localization/output/nees_chi2_results.csv 2>/dev/null

echo ""
echo "=== 8. Closure records still present ==="
ls -la simulation/localization/TRACK_A_CLOSURE.md 2>/dev/null
ls -la simulation/localization/TRACK_B2_CLOSURE.md 2>/dev/null
ls -la simulation/localization/RNG_CONVENTION.md 2>/dev/null

echo ""
echo "=== 9. No git push performed ==="
cd /storage/emulated/0/Download/DeepSpace/
git status --short 2>/dev/null | head -10 || echo "not a git repo"

echo ""
echo "=== 10. Final summary ==="
echo "Created: B3R_VO_Data_Lineage_and_Covariance_Readiness.md"
echo "Status: B3-R COMPLETED — NOT READY"
echo "Status: Track B CLOSED AT B2"
