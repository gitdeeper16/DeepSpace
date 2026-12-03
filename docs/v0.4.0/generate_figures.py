"""
Generate all figures for DS-EXP-07 and DS-EXP-08 from original CSVs.

Reads : advio_3d_consistency.csv, advio_3d_divergence.csv
Writes: docs/v0.4.0/figures/*.png
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

FIG = Path("docs/v0.4.0/figures")
FIG.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Load data
# ---------------------------------------------------------------------------
cons = pd.read_csv("advio_3d_consistency.csv")
div  = pd.read_csv("advio_3d_divergence.csv")

t = cons.t.to_numpy()

# ---------------------------------------------------------------------------
# Recompute per-axis increment correlations from raw positions
# (these are already logged, but we recompute to guarantee figure-data match)
# ---------------------------------------------------------------------------
COLS = ["t", "x", "y", "z", "qw", "qx", "qy", "qz"]
BASE = "data/advio/advio-15"

ar_raw = pd.read_csv(f"{BASE}/pixel/arcore.csv",       header=None, names=COLS)
ak_raw = pd.read_csv(f"{BASE}/iphone/arkit.csv",        header=None, names=COLS)
gt_raw = pd.read_csv(f"{BASE}/ground-truth/pose.csv",   header=None, names=COLS)

start = max(ar_raw.t.min(), ak_raw.t.min(), gt_raw.t.min())
end   = min(ar_raw.t.max(), ak_raw.t.max(), gt_raw.t.max())

ak_in = ak_raw[(ak_raw.t >= start) & (ak_raw.t <= end)].reset_index(drop=True)
t_ref = ak_in.t.to_numpy()

def interp3(df):
    return np.column_stack([
        np.interp(t_ref, df.t, df.x),
        np.interp(t_ref, df.t, df.y),
        np.interp(t_ref, df.t, df.z),
    ])

ar_xyz = interp3(ar_raw)
ak_xyz = ak_in[["x","y","z"]].to_numpy()
gt_xyz = interp3(gt_raw)

dar = np.diff(ar_xyz, axis=0)
dak = np.diff(ak_xyz, axis=0)
dgt = np.diff(gt_xyz, axis=0)
nar = np.linalg.norm(dar, axis=1)
nak = np.linalg.norm(dak, axis=1)
ngt = np.linalg.norm(dgt, axis=1)

def corr(a, b):
    if np.std(a) < 1e-12 or np.std(b) < 1e-12:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])

# ---------------------------------------------------------------------------
# Fig 01 — Per-axis increment correlation matrix
# ---------------------------------------------------------------------------
pairs = [
    ("ARCore<->ARKit", dar, dak),
    ("ARCore<->GT",    dar, dgt),
    ("ARKit<->GT",     dak, dgt),
]
axes = ["x", "y", "z"]
mat = np.zeros((len(pairs), 3))
for i, (_, a, b) in enumerate(pairs):
    for j in range(3):
        mat[i, j] = corr(a[:, j], b[:, j])

fig, ax = plt.subplots(figsize=(6, 3.5))
im = ax.imshow(mat, vmin=-1, vmax=1, cmap="RdBu_r", aspect="auto")
ax.set_xticks(range(3)); ax.set_xticklabels(axes)
ax.set_yticks(range(len(pairs)))
ax.set_yticklabels([p[0] for p in pairs])
for i in range(len(pairs)):
    for j in range(3):
        ax.text(j, i, f"{mat[i,j]:+.4f}",
                ha="center", va="center",
                color="black", fontsize=10)
ax.set_title("DS-EXP-07 Fig 01 — Per-axis increment correlation\n(frame-dependent, diagnostic only)")
cbar = fig.colorbar(im, ax=ax)
cbar.set_label("Pearson r")
fig.tight_layout()
fig.savefig(FIG / "DS07_fig01_per_axis_increment_corr.png", dpi=150)
plt.close(fig)

# ---------------------------------------------------------------------------
# Fig 02 — 3D increment magnitude correlation (bar chart)
# ---------------------------------------------------------------------------
labels = ["ARCore<->ARKit", "ARCore<->GT", "ARKit<->GT"]
vals = [corr(nar, nak), corr(nar, ngt), corr(nak, ngt)]

fig, ax = plt.subplots(figsize=(6, 3.5))
bars = ax.bar(labels, vals, color=["#4C72B0", "#DD8452", "#55A868"])
ax.set_ylim(0, 1)
ax.set_ylabel("Pearson r  (rotation-invariant)")
ax.set_title("DS-EXP-07 Fig 02 — 3D increment magnitude correlation")
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width()/2, v + 0.02, f"{v:.4f}",
            ha="center", va="bottom", fontsize=10)
ax.axhline(0, color="black", linewidth=0.5)
fig.tight_layout()
fig.savefig(FIG / "DS07_fig02_3d_increment_magnitude_corr.png", dpi=150)
plt.close(fig)

# ---------------------------------------------------------------------------
# Fig 03 — Cumulative displacement norm over time
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(t, cons.N_arcore.to_numpy(), label="ARCore", linewidth=1.5)
ax.plot(t, cons.N_arkit.to_numpy(),  label="ARKit",  linewidth=1.5)
ax.plot(t, cons.N_gt.to_numpy(),     label="GT",     linewidth=1.5)
ax.set_xlabel("time [s]")
ax.set_ylabel("||displacement|| [m]")
ax.set_title("DS-EXP-07 Fig 03 — Cumulative displacement norm (start-anchored)")
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(FIG / "DS07_fig03_cumulative_displacement_norm.png", dpi=150)
plt.close(fig)

# ---------------------------------------------------------------------------
# Fig 04 — Windowed increment correlations (per axis + |d|)
# ---------------------------------------------------------------------------
windows = [(start + 10*w, min(start + 10*w + 10, end)) for w in range(6)]

def window_corrs():
    rows = []
    for a, b in windows:
        mask = (t_ref[:-1] >= a) & (t_ref[:-1] < b)
        if mask.sum() < 3:
            continue
        rows.append({
            "window": f"{a:.0f}-{b:.0f}",
            "ar_ak_x": corr(dar[mask,0], dak[mask,0]),
            "ar_ak_y": corr(dar[mask,1], dak[mask,1]),
            "ar_ak_z": corr(dar[mask,2], dak[mask,2]),
            "ar_ak_n": corr(nar[mask], nak[mask]),
            "ar_gt_x": corr(dar[mask,0], dgt[mask,0]),
            "ar_gt_y": corr(dar[mask,1], dgt[mask,1]),
            "ar_gt_z": corr(dar[mask,2], dgt[mask,2]),
            "ar_gt_n": corr(nar[mask], ngt[mask]),
            "ak_gt_x": corr(dak[mask,0], dgt[mask,0]),
            "ak_gt_y": corr(dak[mask,1], dgt[mask,1]),
            "ak_gt_z": corr(dak[mask,2], dgt[mask,2]),
            "ak_gt_n": corr(nak[mask], ngt[mask]),
        })
    return pd.DataFrame(rows)

wc = window_corrs()

fig, axes = plt.subplots(1, 3, figsize=(15, 4), sharey=True)
for ax, (prefix, title) in zip(
    axes,
    [("ar_ak", "ARCore<->ARKit"), ("ar_gt", "ARCore<->GT"), ("ak_gt", "ARKit<->GT")]
):
    x = np.arange(len(wc))
    for key, lab, col in [("x","x","#4C72B0"), ("y","y","#DD8452"),
                          ("z","z","#55A868"), ("n","|d|","#C44E52")]:
        ax.plot(x, wc[f"{prefix}_{key}"], marker="o", label=lab, color=col)
    ax.set_xticks(x); ax.set_xticklabels(wc.window, rotation=30)
    ax.set_title(title)
    ax.axhline(0, color="black", linewidth=0.5)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8)
axes[0].set_ylabel("Pearson r")
fig.suptitle("DS-EXP-07 Fig 04 — Windowed increment correlations (10 s)")
fig.tight_layout()
fig.savefig(FIG / "DS07_fig04_windowed_increment_corr.png", dpi=150)
plt.close(fig)

# ---------------------------------------------------------------------------
# Fig 05 — Rigid alignment residuals against GT
# ---------------------------------------------------------------------------
def umeyama(src, dst):
    mu_s = src.mean(axis=0); mu_d = dst.mean(axis=0)
    sc = src - mu_s; dc = dst - mu_d
    Sigma = (dc.T @ sc) / len(src)
    U, _, Vt = np.linalg.svd(Sigma)
    S = np.eye(3)
    if np.linalg.det(U) * np.linalg.det(Vt) < 0:
        S[2, 2] = -1
    R_ = U @ S @ Vt
    t_ = mu_d - R_ @ mu_s
    return R_, t_

def residual(src):
    R_, t_ = umeyama(src, gt_xyz)
    aligned = (R_ @ src.T).T + t_
    return np.linalg.norm(aligned - gt_xyz, axis=1)

r_ar = residual(ar_xyz)
r_ak = residual(ak_xyz)

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(t_ref, r_ar, label="ARCore (Umeyama to GT)", linewidth=1.5)
ax.plot(t_ref, r_ak, label="ARKit  (Umeyama to GT)", linewidth=1.5)
ax.set_xlabel("time [s]")
ax.set_ylabel("position error after alignment [m]")
ax.set_title("DS-EXP-07 Fig 05 — Rigid alignment residuals (Umeyama, secondary)")
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(FIG / "DS07_fig05_umeyama_residuals.png", dpi=150)
plt.close(fig)

# ---------------------------------------------------------------------------
# Fig 06 — Global pairwise 3D gaps over time
# ---------------------------------------------------------------------------
td = div.t.to_numpy()
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(td, div.gap_ar_ak.to_numpy(), label="ARCore <-> ARKit", linewidth=1.5)
ax.plot(td, div.gap_ar_gt.to_numpy(), label="ARCore <-> GT",    linewidth=1.5)
ax.plot(td, div.gap_ak_gt.to_numpy(), label="ARKit  <-> GT",    linewidth=1.5)
ax.set_xlabel("time [s]")
ax.set_ylabel("3D gap [m]")
ax.set_title("DS-EXP-08 Fig 06 — Pairwise 3D gaps (start-anchored, translation-only)")
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(FIG / "DS08_fig06_pairwise_gaps_over_time.png", dpi=150)
plt.close(fig)

# ---------------------------------------------------------------------------
# Fig 07 — Mean pairwise gaps by 10-second window
# ---------------------------------------------------------------------------
win_labels, means_aa, means_ag, means_kg = [], [], [], []
for a in np.arange(start, end, 10):
    b = min(a + 10, end)
    mask = (td >= a) & (td < b)
    if mask.sum() < 2:
        continue
    win_labels.append(f"{a:.0f}-{b:.0f}")
    means_aa.append(div.gap_ar_ak[mask].mean())
    means_ag.append(div.gap_ar_gt[mask].mean())
    means_kg.append(div.gap_ak_gt[mask].mean())

x = np.arange(len(win_labels)); w = 0.27
fig, ax = plt.subplots(figsize=(9, 4))
ax.bar(x - w, means_aa, w, label="ARCore<->ARKit")
ax.bar(x,     means_ag, w, label="ARCore<->GT")
ax.bar(x + w, means_kg, w, label="ARKit<->GT")
ax.set_xticks(x); ax.set_xticklabels(win_labels)
ax.set_xlabel("10-second window [s]")
ax.set_ylabel("mean 3D gap [m]")
ax.set_title("DS-EXP-08 Fig 07 — Mean pairwise gaps by 10-second window")
ax.legend()
ax.grid(alpha=0.3, axis="y")
fig.tight_layout()
fig.savefig(FIG / "DS08_fig07_mean_gaps_by_window.png", dpi=150)
plt.close(fig)

# ---------------------------------------------------------------------------
# Fig 08 — Final-period one-second divergence
# ---------------------------------------------------------------------------
secs = list(range(40, 52))
g_aa, g_ag, g_kg = [], [], []
for s in secs:
    m = (td >= s) & (td < s + 1)
    if m.sum() < 2:
        g_aa.append(np.nan); g_ag.append(np.nan); g_kg.append(np.nan)
        continue
    g_aa.append(div.gap_ar_ak[m].mean())
    g_ag.append(div.gap_ar_gt[m].mean())
    g_kg.append(div.gap_ak_gt[m].mean())

x = np.arange(len(secs)); w = 0.27
fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(x - w, g_aa, w, label="ARCore<->ARKit")
ax.bar(x,     g_ag, w, label="ARCore<->GT")
ax.bar(x + w, g_kg, w, label="ARKit<->GT")
ax.set_xticks(x); ax.set_xticklabels([str(s) for s in secs], rotation=0)
ax.set_xlabel("second")
ax.set_ylabel("mean 3D gap within second [m]")
ax.set_title("DS-EXP-08 Fig 08 — Final-period one-second divergence (40–52 s)")
ax.legend(); ax.grid(alpha=0.3, axis="y")
fig.tight_layout()
fig.savefig(FIG / "DS08_fig08_final_period_1s_divergence.png", dpi=150)
plt.close(fig)

# ---------------------------------------------------------------------------
# Fig 09 — Gap-rate time series
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(td, div.rate_ar_ak.to_numpy(), label="ARCore<->ARKit", linewidth=1.0, alpha=0.85)
ax.plot(td, div.rate_ar_gt.to_numpy(), label="ARCore<->GT",    linewidth=1.0, alpha=0.85)
ax.plot(td, div.rate_ak_gt.to_numpy(), label="ARKit<->GT",     linewidth=1.0, alpha=0.85)
ax.axhline(0, color="black", linewidth=0.5)
ax.set_xlabel("time [s]")
ax.set_ylabel("d(gap)/dt [m/s]")
ax.set_title("DS-EXP-08 Fig 09 — Gap rate (positive = diverging, negative = converging)")
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(FIG / "DS08_fig09_gap_rate_time_series.png", dpi=150)
plt.close(fig)

print("All figures generated:")
for f in sorted(FIG.glob("*.png")):
    print(f"  {f.name}")
