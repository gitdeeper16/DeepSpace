#!/data/data/com.termux/files/usr/bin/bash
cd /storage/emulated/0/Download/DeepSpace/

ARCORE="data/advio/advio-15/pixel/arcore.csv"
POSES="data/advio/advio-15/ground-truth/pose.csv"

echo "=== 1. File sizes ==="
ls -lh "$ARCORE"
ls -lh "$POSES"

echo ""
echo "=== 2. ARCore header ==="
head -3 "$ARCORE"

echo ""
echo "=== 3. Poses header ==="
head -3 "$POSES"

echo ""
echo "=== 4. Row counts ==="
echo -n "ARCore: "; wc -l < "$ARCORE"
echo -n "Poses:  "; wc -l < "$POSES"

echo ""
echo "=== 5. Column analysis (Python) ==="
python - <<'PY'
import pandas as pd

arcore = pd.read_csv("data/advio/advio-15/pixel/arcore.csv")
poses = pd.read_csv("data/advio/advio-15/ground-truth/pose.csv")

print("=== ARCore ===")
print("Shape:", arcore.shape)
print("Columns:", list(arcore.columns))
print()
print("First 3 rows:")
print(arcore.head(3).to_string())
print()
print("Last 3 rows:")
print(arcore.tail(3).to_string())
print()

print("=== Poses (Ground Truth) ===")
print("Shape:", poses.shape)
print("Columns:", list(poses.columns))
print()
print("First 3 rows:")
print(poses.head(3).to_string())
print()
print("Last 3 rows:")
print(poses.tail(3).to_string())
print()

arcore_cols_lower = [c.lower() for c in arcore.columns]
has_cov = any('cov' in c for c in arcore_cols_lower)
print("=== Covariance check ===")
print("ARCore has covariance columns:", has_cov)
if not has_cov:
    print("  → NEES DEFERRED: no covariance found in ARCore output")
else:
    cov_cols = [c for c in arcore.columns if 'cov' in c.lower()]
    print("  → Covariance columns:", cov_cols)

ts_cols_arcore = [c for c in arcore.columns if any(x in c.lower() for x in ['time', 'stamp', 'ts'])]
ts_cols_poses = [c for c in poses.columns if any(x in c.lower() for x in ['time', 'stamp', 'ts'])]
print()
print("=== Timestamp check ===")
print("ARCore timestamp cols:", ts_cols_arcore)
print("Poses timestamp cols:", ts_cols_poses)
PY

echo ""
echo "=== 6. Directory tree ==="
find data/advio/advio-15 -maxdepth 2 -type f -name "*.csv" -exec ls -lh {} \;

