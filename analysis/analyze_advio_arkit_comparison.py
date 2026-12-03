import numpy as np
import pandas as pd

BASE = "data/advio/advio-15"

COLS = ["t", "x", "y", "z", "qw", "qx", "qy", "qz"]

ar = pd.read_csv(f"{BASE}/pixel/arcore.csv", header=None, names=COLS)
ak = pd.read_csv(f"{BASE}/iphone/arkit.csv", header=None, names=COLS)
gt = pd.read_csv(f"{BASE}/ground-truth/pose.csv", header=None, names=COLS)

for name, df in [("ARCore", ar), ("ARKit", ak), ("GT", gt)]:
    print(
        f"{name:7s}: rows={len(df)}, "
        f"time=[{df.t.min():.3f}, {df.t.max():.3f}], "
        f"y_range={df.y.max()-df.y.min():.3f}m"
    )

# Shared interval
start = max(ar.t.min(), ak.t.min(), gt.t.min())
end = min(ar.t.max(), ak.t.max(), gt.t.max())

# Use ARKit timestamps as comparison timeline
ak = ak[(ak.t >= start) & (ak.t <= end)].copy()
t = ak.t.to_numpy()

ar_y = np.interp(t, ar.t, ar.y)
gt_y = np.interp(t, gt.t, gt.y)
ak_y = ak.y.to_numpy()

# Raw vertical deviations; meaningful only if axis conventions agree
ar_err = ar_y - gt_y
ak_err = ak_y - gt_y

print("\n" + "=" * 72)
print("DS-EXP-05 — ARKIT vs ARCORE vs GROUND TRUTH")
print("=" * 72)
print(f"Shared interval: {start:.3f} to {end:.3f}s")
print(f"ARKit comparison samples: {len(t)}")

def stats(name, y, err):
    print(f"\n{name}")
    print(f"  y range:       {np.ptp(y):.4f} m")
    print(f"  y displacement: {y[-1]-y[0]:+.4f} m")
    print(f"  error initial: {err[0]:+.4f} m")
    print(f"  error final:   {err[-1]:+.4f} m")
    print(f"  error mean:    {np.mean(err):+.4f} m")
    print(f"  error std:     {np.std(err):.4f} m")
    slope, intercept = np.polyfit(t, err, 1)
    pred = slope*t + intercept
    ss_res = np.sum((err-pred)**2)
    ss_tot = np.sum((err-np.mean(err))**2)
    r2 = 1-ss_res/ss_tot if ss_tot else float("nan")
    print(f"  error slope:  {slope:+.5f} m/s")
    print(f"  linear R2:    {r2:.4f}")

stats("ARCORE vs GT", ar_y, ar_err)
stats("ARKIT vs GT", ak_y, ak_err)

print("\n10-SECOND WINDOW MOTION")
print("-" * 72)
print(f"{'Window':<14}{'ARCore Dy':>12}{'ARKit Dy':>12}{'GT Dy':>12}")
for w in range(6):
    a = start + 10*w
    b = min(a+10, end)
    mask = (t >= a) & (t < b)
    if mask.sum() < 2:
        continue
    def delta(v):
        z = v[mask]
        return z[-1]-z[0]
    print(
        f"{a:5.1f}-{b:5.1f}s"
        f"{delta(ar_y):12.3f}"
        f"{delta(ak_y):12.3f}"
        f"{delta(gt_y):12.3f}"
    )

print("\nFINAL PERIOD — ONE-SECOND VERTICAL MOTION")
print("-" * 72)
print(f"{'Time':<10}{'ARCore Dy':>12}{'ARKit Dy':>12}{'GT Dy':>12}")
for sec in range(40, 52):
    mask = (t >= sec) & (t < sec+1)
    if mask.sum() < 2:
        continue
    def delta(v):
        z = v[mask]
        return z[-1]-z[0]
    print(
        f"{sec:02d}-{sec+1:02d}s"
        f"{delta(ar_y):12.3f}"
        f"{delta(ak_y):12.3f}"
        f"{delta(gt_y):12.3f}"
    )

out = pd.DataFrame({
    "t": t,
    "arcore_y": ar_y,
    "arkit_y": ak_y,
    "gt_y": gt_y,
    "arcore_y_error": ar_err,
    "arkit_y_error": ak_err,
})
out.to_csv("advio_arkit_comparison.csv", index=False)
print("\nSaved: advio_arkit_comparison.csv")
