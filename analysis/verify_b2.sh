#!/data/data/com.termux/files/usr/bin/bash
cd /storage/emulated/0/Download/DeepSpace/

echo "=== B2 RESULT FILE ==="
ls -lh simulation/localization/output/nees_chi2_results.csv

echo ""
echo "=== CSV ROW COUNT ==="
wc -l simulation/localization/output/nees_chi2_results.csv

echo ""
echo "=== CSV CASES ==="
python - <<'PY'
import pandas as pd

p = "simulation/localization/output/nees_chi2_results.csv"
df = pd.read_csv(p)

print("Rows:", len(df))
print("Cases:", df["case"].tolist())
print("Statuses:", df["status"].value_counts().to_dict())
print("Columns:", len(df.columns))
print()
print("=== Column names ===")
for i, c in enumerate(df.columns):
    print(f"  {i+1:2d}. {c}")
print()
print("=== Key values per case ===")
for _, r in df.iterrows():
    print(f"  {r['case']:<12}  k={r['k']}  mean={r['mean_nees']:.4f}  "
          f"ks_p={r['ks_pvalue']:.6f}  in95={r['frac_in_95']:.4f}")
PY
