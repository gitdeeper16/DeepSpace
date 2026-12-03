#!/data/data/com.termux/files/usr/bin/bash
cd /storage/emulated/0/Download/DeepSpace/

echo "=========================================="
echo "B3 READINESS CHECK"
echo "=========================================="
echo ""

echo "=== 1. VO code in simulation/localization/ ==="
find simulation/localization/ -type f -name "*.py" 2>/dev/null | sort
echo ""

echo "=== 2. VO outputs in output/ ==="
find simulation/localization/output/ -type f 2>/dev/null | sort
echo ""

echo "=== 3. Data directories ==="
find data/ -type f 2>/dev/null | head -20
echo "Total files in data/:"
find data/ -type f 2>/dev/null | wc -l
echo ""

echo "=== 4. Results/Outputs ==="
find results/ outputs/ -type f 2>/dev/null | head -20
echo ""

echo "=== 5. Any VO-related files anywhere? ==="
find . -type f \( -iname "*vo*" -o -iname "*odometry*" -o -iname "*visual*" \) \
    -not -path "*/.git/*" 2>/dev/null | head -20
echo ""

echo "=== 6. Any covariance or ground truth files? ==="
find . -type f \( -iname "*covariance*" -o -iname "*ground*truth*" -o -iname "*gt*" \) \
    -not -path "*/.git/*" 2>/dev/null | head -20
echo ""

echo "=== 7. CSV files (any) in simulation/localization/output/ ==="
ls -la simulation/localization/output/*.csv 2>/dev/null
echo ""

echo "=== 8. What columns do existing CSVs have? ==="
for f in simulation/localization/output/*.csv; do
    if [ -f "$f" ]; then
        echo "--- $f ---"
        head -1 "$f"
        echo ""
    fi
done

echo "=== 9. Is there any recorded dataset? ==="
find . -type f \( -name "*.bag" -o -name "*.h5" -o -name "*.hdf5" -o -name "*.npy" -o -name "*.npz" \) \
    -not -path "*/.git/*" 2>/dev/null | head -20
echo ""

echo "=== 10. Summary ==="
echo -n "VO code files:      "
find simulation/localization/ -type f -name "*.py" 2>/dev/null | wc -l
echo -n "CSV outputs:        "
find simulation/localization/output/ -type f -name "*.csv" 2>/dev/null | wc -l
echo -n "Recorded datasets:  "
find . -type f \( -name "*.bag" -o -name "*.h5" \) -not -path "*/.git/*" 2>/dev/null | wc -l
echo ""
echo "Note: This check does NOT execute anything."
echo "It only lists what exists."
