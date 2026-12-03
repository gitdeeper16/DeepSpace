import numpy as np
import pandas as pd

BASE = "data/advio/advio-15"

ar = pd.read_csv(
    f"{BASE}/pixel/arcore.csv",
    header=None,
    names=["t","x","y","z","qw","qx","qy","qz"]
)

gt = pd.read_csv(
    f"{BASE}/ground-truth/pose.csv",
    header=None,
    names=["t","x","y","z","qw","qx","qy","qz"]
)

# Keep overlapping time interval
start = max(ar.t.min(), gt.t.min())
end = min(ar.t.max(), gt.t.max())

ar = ar[(ar.t >= start) & (ar.t <= end)].copy()
gt = gt[(gt.t >= start) & (gt.t <= end)].copy()

# Interpolate GT y at ARCore timestamps
gt_y = np.interp(ar.t, gt.t, gt.y)
delta_y = ar.y.to_numpy() - gt_y

print("=" * 68)
print("DS-EXP-03 — TEMPORAL VERTICAL DRIFT ANALYSIS")
print("=" * 68)
print(f"Overlap: {start:.3f} to {end:.3f} s")
print(f"ARCore samples: {len(ar)}")
print()

print("WINDOW ANALYSIS (10-second windows)")
print("-" * 68)
print(f"{'Window':<14} {'AR Dy':>10} {'GT Dy':>10} {'Error start':>13} {'Error end':>11}")
print("-" * 68)

for w in range(5):
    a, b = start + w*10, min(start + (w+1)*10, end)

    mask = (ar.t >= a) & (ar.t < b)
    if mask.sum() < 2:
        continue

    ay = ar.loc[mask, "y"].to_numpy()
    gy = np.interp(
        [ar.loc[mask, "t"].iloc[0], ar.loc[mask, "t"].iloc[-1]],
        gt.t, gt.y
    )

    ey = delta_y[mask.to_numpy()]

    print(
        f"{a:5.1f}-{b:5.1f}s"
        f"{ay[-1]-ay[0]:10.3f}"
        f"{gy[1]-gy[0]:10.3f}"
        f"{ey[0]:13.3f}"
        f"{ey[-1]:11.3f}"
    )

print()
print("VERTICAL ERROR OVER TIME")
print(f"Initial error: {delta_y[0]:.4f} m")
print(f"Final error:   {delta_y[-1]:.4f} m")
print(f"Mean error:    {np.mean(delta_y):.4f} m")
print(f"Std error:     {np.std(delta_y):.4f} m")
print(f"Min error:     {np.min(delta_y):.4f} m")
print(f"Max error:     {np.max(delta_y):.4f} m")

# Linear trend in vertical error
slope, intercept = np.polyfit(ar.t.to_numpy(), delta_y, 1)
pred = slope * ar.t.to_numpy() + intercept
ss_res = np.sum((delta_y - pred)**2)
ss_tot = np.sum((delta_y - np.mean(delta_y))**2)
r2 = 1 - ss_res/ss_tot if ss_tot > 0 else float("nan")

print()
print("LINEAR ERROR TREND")
print(f"Slope: {slope:.5f} m/s ({slope*60:.3f} m/min)")
print(f"R2:    {r2:.4f}")

out = pd.DataFrame({
    "t": ar.t.to_numpy(),
    "arcore_y": ar.y.to_numpy(),
    "gt_y_interpolated": gt_y,
    "delta_y": delta_y
})
out.to_csv("advio_y_drift.csv", index=False)
print()
print("Saved: advio_y_drift.csv")
