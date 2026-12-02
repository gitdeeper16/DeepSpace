"""
exp_014 — K-3.2 limiting edge analysis
Same geometry as exp_013 (V0 rotated 0..40 deg, step 0.5).
Per angle: signed distance to each of the 3 edges, limiting edge, minimum.
Outputs:
  results/edge_margin_analysis.csv
  results/limiting_edge_summary.csv
  results/edge_margin_vs_angle.png
  results/limiting_edge_transitions.png
  results/analysis_summary.txt
"""
import csv
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import sim


def rotate_contact_around_centroid(contacts, contact_index=0, delta_theta_deg=0.0):
    contacts = contacts.copy()
    centroid = contacts.mean(axis=0)
    p = contacts[contact_index]
    r = np.linalg.norm(p - centroid)
    theta0 = np.arctan2(p[1] - centroid[1], p[0] - centroid[0])
    theta_new = theta0 + np.deg2rad(delta_theta_deg)
    contacts[contact_index] = centroid + r * np.array(
        [np.cos(theta_new), np.sin(theta_new)])
    return contacts


def signed_distance_to_edge(point, a, b):
    """Signed distance from point to directed edge a->b. Positive = left side."""
    ab = b - a
    ap = point - a
    cross = ab[0] * ap[1] - ab[1] * ap[0]
    norm = np.linalg.norm(ab)
    if norm == 0.0:
        return 0.0
    return float(cross / norm)


def edge_orientation(a, b):
    """Angle of the edge direction in the world frame, folded to [0,180)."""
    ang = np.rad2deg(np.arctan2(b[1] - a[1], b[0] - a[0]))
    return float(ang % 180.0)


def edge_margins_at(contacts, com_xy, ensure_ccw=True):
    """
    Return dict: for each edge (V0-V1, V1-V2, V2-V0), the signed distance
    from COM projection to that edge, plus limiting edge and min margin.
    Edges are labeled by the two vertices, using the polygon order.
    """
    poly = np.asarray(contacts, dtype=float)[:, :2]
    if ensure_ccw:
        x, y = poly[:, 0], poly[:, 1]
        signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
        if signed_area < 0:
            poly = poly[::-1]
            # Re-map: after reversing, vertex indices change. We track edges
            # by the ORIGINAL vertex labels via vertex positions.
    n = poly.shape[0]
    edge_labels = [("V0", "V1"), ("V1", "V2"), ("V2", "V0")]
    # To keep original vertex labels correct even after CCW reversal,
    # we recompute edges from the ORIGINAL contacts in original order:
    orig = np.asarray(contacts, dtype=float)[:, :2]
    margins = {}
    for i in range(3):
        a = orig[i]
        b = orig[(i + 1) % 3]
        # Ensure correct sign: use the polygon's orientation (CCW of `poly`).
        # Signed distance with directed edge a->b:
        d = signed_distance_to_edge(com_xy, a, b)
        # If polygon orientation was reversed, flip sign to keep "inside positive".
        if ensure_ccw and not np.array_equal(poly, orig):
            d = -d
        label = edge_labels[i]
        margins[label] = d

    # Minimum margin (as computed by sim.stability_margin for consistency)
    min_margin = sim.stability_margin(com_xy, orig, ensure_ccw=ensure_ccw)
    # Limiting edge = the one whose signed distance is the minimum
    limiting = min(margins, key=margins.get)
    return {
        "margins": margins,
        "min_margin": min_margin,
        "limiting_edge": limiting,
        "edge_orientations": {
            "V0-V1": edge_orientation(orig[0], orig[1]),
            "V1-V2": edge_orientation(orig[1], orig[2]),
            "V2-V0": edge_orientation(orig[2], orig[0]),
        },
    }


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    base_rover = sim.build_rover(com_height=0.30, base_radius=0.25)
    contacts_nom = base_rover["contact_points"].copy()
    com_xy = base_rover["com_xy"].copy()

    delta_thetas = np.arange(0.0, 40.0 + 1e-9, 0.5)
    n = len(delta_thetas)
    print(f"exp_014: analyzing {n} angles...", flush=True)

    rows = []
    for k, dt in enumerate(delta_thetas):
        contacts = rotate_contact_around_centroid(contacts_nom, 0, float(dt))
        r = edge_margins_at(contacts, com_xy)
        rows.append({
            "delta_theta_deg": float(dt),
            "margin_V0_V1": r["margins"][("V0", "V1")],
            "margin_V1_V2": r["margins"][("V1", "V2")],
            "margin_V2_V0": r["margins"][("V2", "V0")],
            "limiting_edge": r["limiting_edge"],
            "minimum_margin": r["min_margin"],
            "edge_orientation_deg": r["edge_orientations"]["V0-V1"]
                                    if r["limiting_edge"] == ("V0", "V1")
                                    else r["edge_orientations"]["V1-V2"]
                                    if r["limiting_edge"] == ("V1", "V2")
                                    else r["edge_orientations"]["V2-V0"],
        })
        if (k + 1) % 20 == 0 or (k + 1) == n:
            print(f"  progress: {k+1}/{n}", flush=True)

    # --- CSV 1: per-angle detail ---
    with open(results_dir / "edge_margin_analysis.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_theta_deg", "margin_V0_V1", "margin_V1_V2",
                    "margin_V2_V0", "limiting_edge", "minimum_margin",
                    "edge_orientation_deg"])
        for r in rows:
            w.writerow([f"{r['delta_theta_deg']:.1f}",
                        f"{r['margin_V0_V1']:+.6f}",
                        f"{r['margin_V1_V2']:+.6f}",
                        f"{r['margin_V2_V0']:+.6f}",
                        f"{r['limiting_edge'][0]}-{r['limiting_edge'][1]}",
                        f"{r['minimum_margin']:+.6f}",
                        f"{r['edge_orientation_deg']:.4f}"])

    # --- CSV 2: transitions summary ---
    # Detect transitions in limiting_edge along the sweep
    transitions = []
    prev = rows[0]["limiting_edge"]
    for k in range(1, n):
        cur = rows[k]["limiting_edge"]
        if cur != prev:
            transitions.append({
                "from": f"{prev[0]}-{prev[1]}",
                "to": f"{cur[0]}-{cur[1]}",
                "at_delta_theta_deg": float(delta_thetas[k]),
                "prev_theta_deg": float(delta_thetas[k-1]),
            })
            prev = cur

    with open(results_dir / "limiting_edge_summary.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["event_index", "event_type", "detail",
                    "from_angle_deg", "to_angle_deg"])
        for i, t in enumerate(transitions):
            w.writerow([i, "limiting_edge_transition",
                        f"{t['from']} -> {t['to']}",
                        f"{t['prev_theta_deg']:.1f}",
                        f"{t['at_delta_theta_deg']:.1f}"])

    # --- Summary ---
    lines = []
    lines.append("exp_014 — K-3.2 limiting edge analysis")
    lines.append(f"Angles: 0..40 deg, step 0.5 ({n} values)")
    lines.append("Geometry identical to exp_013.")
    lines.append("")
    lines.append("Unique limiting edges observed:")
    uniq = sorted(set(r["limiting_edge"] for r in rows))
    for e in uniq:
        lines.append(f"  {e[0]}-{e[1]}")
    lines.append("")
    lines.append(f"Limiting-edge transitions: {len(transitions)}")
    for t in transitions:
        lines.append(f"  {t['prev_theta_deg']:.1f} -> {t['at_delta_theta_deg']:.1f} deg: "
                     f"{t['from']} -> {t['to']}")
    lines.append("")
    # Per-edge margin trend: at 0, at 20, at 36, at 40 deg
    checkpoints = [0.0, 20.0, 36.0, 40.0]
    lines.append("Edge margin at selected angles (mm):")
    lines.append("  theta   V0-V1     V1-V2     V2-V0    limiting  min")
    for cp in checkpoints:
        idx = int(np.argmin(np.abs(delta_thetas - cp)))
        r = rows[idx]
        lim = f"{r['limiting_edge'][0]}-{r['limiting_edge'][1]}"
        lines.append(f"  {cp:5.1f}  {1000*r['margin_V0_V1']:+8.3f}  "
                     f"{1000*r['margin_V1_V2']:+8.3f}  "
                     f"{1000*r['margin_V2_V0']:+8.3f}  "
                     f"{lim:>8s}  {1000*r['minimum_margin']:+8.3f}")
    lines.append("")
    lines.append("Interpretation guidance (no over-claiming):")
    lines.append("  - If the limiting edge is CONSTANT across 0..40 deg, the response")
    lines.append("    is governed by a single edge, and the minimum is a smooth")
    lines.append("    function of that edge's distance to the COM projection.")
    lines.append("  - If the limiting edge CHANGES, the minimum is a lower envelope")
    lines.append("    of multiple edge-distance curves, and its shape is determined by")
    lines.append("    the switch points.")
    lines.append("  - The edge_orientation_deg column records the world-frame direction")
    lines.append("    of the limiting edge, for tracing any rotation of the controlling edge.")
    lines.append("")
    (results_dir / "analysis_summary.txt").write_text("\n".join(lines))

    # --- Plot 1: three edge margins + minimum vs angle ---
    dts = np.array([r["delta_theta_deg"] for r in rows])
    m01 = np.array([r["margin_V0_V1"] for r in rows])
    m12 = np.array([r["margin_V1_V2"] for r in rows])
    m20 = np.array([r["margin_V2_V0"] for r in rows])
    mm = np.array([r["minimum_margin"] for r in rows])

    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(dts, m01, label="margin V0-V1", color="navy", linewidth=1.0)
    ax.plot(dts, m12, label="margin V1-V2", color="darkgreen", linewidth=1.0)
    ax.plot(dts, m20, label="margin V2-V0", color="darkorange", linewidth=1.0)
    ax.plot(dts, mm, label="minimum margin", color="crimson",
            linewidth=2.0, linestyle="--")
    ax.axhline(0.0, color="black", linewidth=0.8, linestyle=":")
    ax.set_xlabel("delta_theta (deg)")
    ax.set_ylabel("signed distance to edge (m)")
    ax.set_title("exp_014 — K-3.2 edge margins vs angle")
    ax.set_xticks(np.arange(0, 41, 5))
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(results_dir / "edge_margin_vs_angle.png", dpi=120)
    plt.close(fig)

    # --- Plot 2: limiting-edge transitions ---
    fig, ax = plt.subplots(figsize=(11, 4))
    edge_code = {("V0", "V1"): 0, ("V1", "V2"): 1, ("V2", "V0"): 2}
    codes = [edge_code[r["limiting_edge"]] for r in rows]
    ax.plot(dts, codes, marker=".", color="navy", linewidth=1.0)
    ax.set_yticks([0, 1, 2])
    ax.set_yticklabels(["V0-V1", "V1-V2", "V2-V0"])
    ax.set_xlabel("delta_theta (deg)")
    ax.set_ylabel("limiting edge")
    ax.set_title("exp_014 — limiting-edge transitions")
    ax.set_xticks(np.arange(0, 41, 5))
    ax.grid(True, alpha=0.3)
    for t in transitions:
        ax.axvline(t["at_delta_theta_deg"], color="red", linestyle="--",
                   linewidth=0.8, alpha=0.6)
    fig.tight_layout()
    fig.savefig(results_dir / "limiting_edge_transitions.png", dpi=120)
    plt.close(fig)

    # --- Console ---
    print("exp_014 completed.", flush=True)
    print(f"  unique limiting edges: {[f'{e[0]}-{e[1]}' for e in uniq]}", flush=True)
    print(f"  transitions: {len(transitions)}", flush=True)
    for t in transitions:
        print(f"    {t['prev_theta_deg']:.1f} -> {t['at_delta_theta_deg']:.1f} deg: "
              f"{t['from']} -> {t['to']}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
