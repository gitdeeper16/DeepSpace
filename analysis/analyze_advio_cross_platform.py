import numpy as np
import pandas as pd

d = pd.read_csv("advio_arkit_comparison.csv")

t = d.t.to_numpy()
ac = d.arcore_y.to_numpy()
ak = d.arkit_y.to_numpy()
gt = d.gt_y.to_numpy()

print("=" * 72)
print("DS-EXP-06 — CROSS-PLATFORM MOTION AGREEMENT")
print("=" * 72)

def compare(label, a, b):
    da = np.diff(a)
    db = np.diff(b)

    corr = np.corrcoef(da, db)[0, 1]
    rmse = np.sqrt(np.mean((da-db)**2))
    sign_agreement = np.mean(np.sign(da) == np.sign(db))

    print(f"\n{label}")
    print(f"  Increment correlation: {corr:.4f}")
    print(f"  Increment RMSE:        {rmse:.5f} m")
    print(f"  Direction agreement:   {sign_agreement*100:.2f}%")

compare("FULL OVERLAP: ARCore vs ARKit", ac, ak)
compare("FULL OVERLAP: ARCore vs GT", ac, gt)
compare("FULL OVERLAP: ARKit vs GT", ak, gt)

print("\nWINDOWED CROSS-PLATFORM AGREEMENT")
print("-" * 72)
print(f"{'Window':<14}{'AC-AK corr':>12}{'AC-GT corr':>12}{'AK-GT corr':>12}")

for w in range(6):
    a = t[0] + 10*w
    b = min(a+10, t[-1])
    mask = (t >= a) & (t < b)

    if mask.sum() < 10:
        continue

    def corr(x, y):
        dx, dy = np.diff(x[mask]), np.diff(y[mask])
        if np.std(dx) == 0 or np.std(dy) == 0:
            return float("nan")
        return np.corrcoef(dx, dy)[0, 1]

    print(
        f"{a:5.1f}-{b:5.1f}s"
        f"{corr(ac,ak):12.3f}"
        f"{corr(ac,gt):12.3f}"
        f"{corr(ak,gt):12.3f}"
    )

# Compare displacement from each platform's initial position
ac0 = ac - ac[0]
ak0 = ak - ak[0]
gt0 = gt - gt[0]

print("\nRELATIVE POSITION AGREEMENT")
print(f"ARCore-ARKit RMSE: {np.sqrt(np.mean((ac0-ak0)**2)):.4f} m")
print(f"ARCore-GT RMSE:    {np.sqrt(np.mean((ac0-gt0)**2)):.4f} m")
print(f"ARKit-GT RMSE:     {np.sqrt(np.mean((ak0-gt0)**2)):.4f} m")
