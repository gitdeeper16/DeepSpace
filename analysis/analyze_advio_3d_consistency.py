"""
DS-EXP-07 — 3D Consistency Check: ARCore vs ARKit vs GT

Metrics:
  A. Per-axis increment correlation (diagnostic, frame-dependent caveat)
  B. 3D increment magnitude correlation (rotation-invariant)
  C. Cumulative displacement norm (rotation-invariant, scale-dependent)
  D. 10s-window per-axis increment correlation
  E. Umeyama per-platform vs GT (secondary diagnostic)
"""

import numpy as np
import pandas as pd
from scipy.spatial.transform import Rotation as R
from scipy.interpolate import interp1d

BASE = "data/advio/advio-15"
COLS = ["t", "x", "y", "z", "qw", "qx", "qy", "qz"]

ar = pd.read_csv(f"{BASE}/pixel/arcore.csv", header=None, names=COLS)
ak = pd.read_csv(f"{BASE}/iphone/arkit.csv", header=None, names=COLS)
gt = pd.read_csv(f"{BASE}/ground-truth/pose.csv", header=None, names=COLS)

# ---------------------------------------------------------------------------
# Common timeline (interpolate all onto ARKit timestamps inside shared interval)
# ---------------------------------------------------------------------------
start = max(ar.t.min(), ak.t.min(), gt.t.min())
end   = min(ar.t.max(), ak.t.max(), gt.t.max())

ak = ak[(ak.t >= start) & (ak.t <= end)].reset_index(drop=True)
t = ak.t.to_numpy()

def interp3(df):
    return np.column_stack([
        np.interp(t, df.t, df.x),
        np.interp(t, df.t, df.y),
        np.interp(t, df.t, df.z),
    ])

ar_xyz = interp3(ar)
ak_xyz = ak[["x", "y", "z"]].to_numpy()   # ARKit already on this timeline
gt_xyz = interp3(gt)

print("=" * 78)
print("DS-EXP-07 — 3D CONSISTENCY CHECK")
print("=" * 78)
print(f"Shared interval: {start:.3f} -> {end:.3f} s")
print(f"Samples (ARKit timeline, 60 Hz): {len(t)}")
print()

# ---------------------------------------------------------------------------
# Section A — Per-axis increment correlation (frame-dependent, diagnostic only)
# ---------------------------------------------------------------------------
dar = np.diff(ar_xyz, axis=0)
dak = np.diff(ak_xyz, axis=0)
dgt = np.diff(gt_xyz, axis=0)

def corr(a, b):
    if np.std(a) < 1e-12 or np.std(b) < 1e-12:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])

print("A. PER-AXIS INCREMENT CORRELATION (frame-dependent — diagnostic)")
print("-" * 78)
print(f"{'pair':<18}{'x':>12}{'y':>12}{'z':>12}")
for label, a, b in [
    ("ARCore <-> ARKit", dar, dak),
    ("ARCore <-> GT",    dar, dgt),
    ("ARKit  <-> GT",    dak, dgt),
]:
    print(
        f"{label:<18}"
        f"{corr(a[:,0], b[:,0]):>12.4f}"
        f"{corr(a[:,1], b[:,1]):>12.4f}"
        f"{corr(a[:,2], b[:,2]):>12.4f}"
    )
print()

# ---------------------------------------------------------------------------
# Section B — 3D increment magnitude correlation (rotation-invariant)
# ---------------------------------------------------------------------------
nar = np.linalg.norm(dar, axis=1)
nak = np.linalg.norm(dak, axis=1)
ngt = np.linalg.norm(dgt, axis=1)

print("B. 3D INCREMENT MAGNITUDE CORRELATION (rotation-invariant)")
print("-" * 78)
print(f"ARCore <-> ARKit : {corr(nar, nak):+.4f}")
print(f"ARCore <-> GT    : {corr(nar, ngt):+.4f}")
print(f"ARKit  <-> GT    : {corr(nak, ngt):+.4f}")
print()
print("  mean |d| (m):")
print(f"    ARCore: {nar.mean():.5f}")
print(f"    ARKit : {nak.mean():.5f}")
print(f"    GT    : {ngt.mean():.5f}")
print()

# ---------------------------------------------------------------------------
# Section C — Cumulative displacement norm (rotation-invariant, scale-dependent)
# ---------------------------------------------------------------------------
disp_ar = ar_xyz - ar_xyz[0]
disp_ak = ak_xyz - ak_xyz[0]
disp_gt = gt_xyz - gt_xyz[0]

Nar = np.linalg.norm(disp_ar, axis=1)
Nak = np.linalg.norm(disp_ak, axis=1)
Ngt = np.linalg.norm(disp_gt, axis=1)

print("C. CUMULATIVE DISPLACEMENT NORM")
print("-" * 78)
print(f"{'':<10}{'final |d|':>12}{'mean |d|':>12}{'max |d|':>12}")
for label, N in [("ARCore", Nar), ("ARKit", Nak), ("GT", Ngt)]:
    print(f"{label:<10}{N[-1]:>12.4f}{N.mean():>12.4f}{N.max():>12.4f}")
print()
print("Final |d| ratios vs GT:")
print(f"  ARCore / GT = {Nar[-1] / Ngt[-1]:.4f}")
print(f"  ARKit  / GT = {Nak[-1] / Ngt[-1]:.4f}")
print()

# Time series of |d| difference (signed, per second point)
print("  Sample of |d| over time (every ~5s):")
print(f"    {'t':>6}{'ARCore':>10}{'ARKit':>10}{'GT':>10}")
for ti in [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50]:
    idx = np.argmin(np.abs(t - ti))
    print(f"    {t[idx]:>6.1f}{Nar[idx]:>10.3f}{Nak[idx]:>10.3f}{Ngt[idx]:>10.3f}")
print()

# ---------------------------------------------------------------------------
# Section D — 10s-window per-axis increment correlation
# ---------------------------------------------------------------------------
print("D. 10s-WINDOW PER-AXIS INCREMENT CORRELATION")
print("-" * 78)
for w in range(6):
    a = start + 10 * w
    b = min(a + 10, end)
    mask = (t[:-1] >= a) & (t[:-1] < b)   # increments indexed by start point
    if mask.sum() < 3:
        continue
    print(f"Window {a:5.1f}-{b:5.1f}s   (n={mask.sum()})")
    print(f"  {'pair':<18}{'x':>10}{'y':>10}{'z':>10}{'|d|':>10}")
    for label, a3, b3, na, nb in [
        ("ARCore <-> ARKit", dar[mask], dak[mask], nar[mask], nak[mask]),
        ("ARCore <-> GT",    dar[mask], dgt[mask], nar[mask], ngt[mask]),
        ("ARKit  <-> GT",    dak[mask], dgt[mask], nak[mask], ngt[mask]),
    ]:
        print(
            f"  {label:<18}"
            f"{corr(a3[:,0], b3[:,0]):>10.3f}"
            f"{corr(a3[:,1], b3[:,1]):>10.3f}"
            f"{corr(a3[:,2], b3[:,2]):>10.3f}"
            f"{corr(na, nb):>10.3f}"
        )
    print()

# ---------------------------------------------------------------------------
# Section E — Umeyama per-platform vs GT (secondary diagnostic)
# ---------------------------------------------------------------------------
def umeyama(src, dst):
    mu_s = src.mean(axis=0)
    mu_d = dst.mean(axis=0)
    sc = src - mu_s
    dc = dst - mu_d
    Sigma = (dc.T @ sc) / len(src)
    U, _, Vt = np.linalg.svd(Sigma)
    S = np.eye(3)
    if np.linalg.det(U) * np.linalg.det(Vt) < 0:
        S[2, 2] = -1
    R_ = U @ S @ Vt
    t_ = mu_d - R_ @ mu_s
    return R_, t_

def apply_align(pts, R_, t_):
    return (R_ @ pts.T).T + t_

print("E. UMEYAMA ALIGNMENT vs GT (secondary diagnostic — do not treat as sole metric)")
print("-" * 78)

for label, pts in [("ARCore", ar_xyz), ("ARKit", ak_xyz)]:
    R_, t_ = umeyama(pts, gt_xyz)
    aligned = apply_align(pts, R_, t_)
    err = np.linalg.norm(aligned - gt_xyz, axis=1)

    print(f"\n{label} -> GT")
    print(f"  det(R) = {np.linalg.det(R_):+.6f}")
    print(f"  R (rows):")
    for row in R_:
        print(f"    [{row[0]:+.4f} {row[1]:+.4f} {row[2]:+.4f}]")
    print(f"  t = [{t_[0]:+.3f}, {t_[1]:+.3f}, {t_[2]:+.3f}]")
    print(f"  pos error after alignment:")
    print(f"    mean   = {err.mean():.4f} m")
    print(f"    median = {np.median(err):.4f} m")
    print(f"    max    = {err.max():.4f} m")
    print(f"    final  = {err[-1]:.4f} m")

# ---------------------------------------------------------------------------
# Save combined series for downstream use
# ---------------------------------------------------------------------------
pd.DataFrame({
    "t": t,
    "arcore_x": ar_xyz[:,0], "arcore_y": ar_xyz[:,1], "arcore_z": ar_xyz[:,2],
    "arkit_x":  ak_xyz[:,0], "arkit_y":  ak_xyz[:,1], "arkit_z":  ak_xyz[:,2],
    "gt_x":     gt_xyz[:,0], "gt_y":     gt_xyz[:,1], "gt_z":     gt_xyz[:,2],
    "N_arcore": Nar, "N_arkit": Nak, "N_gt": Ngt,
}).to_csv("advio_3d_consistency.csv", index=False)

print("\nSaved: advio_3d_consistency.csv")
