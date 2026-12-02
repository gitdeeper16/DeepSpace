"""
exp_029 — K-3.3 edge-switching structure and stability
Reads exp_028 edge_switching_map.csv (1,224 events).
Analyzes: distribution over delta_r, phi, patterns, persistence,
and distinguishes true switches from near-ties (|margin gap| < threshold).
Outputs:
  results/switching_events.csv
  results/transition_patterns.csv
  results/switching_by_delta_r.csv
  results/switching_map.csv
  results/summary.json
  results/switch_histogram_phi.png
  results/switch_map_delta_phi.png
  results/true_vs_tie.png
"""
import csv
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

EXP28_SWITCH_CSV = Path("../exp_028_k33_pointwise_contribution/results/edge_switching_map.csv")
PATH_STEPS = 200
# Threshold to distinguish a "true switch" from a numerical tie.
# If |min_at_delta - margin_of_previous_limiting_edge_at_delta| < TIE_TOL,
# the switch is considered a near-tie (numerical, not structural).
TIE_TOL = 1e-6   # 1 micron
# Alternative: if the gap between min and second-min at the switching point is < TIE_TOL.


def load_switch_events():
    rows = []
    with open(EXP28_SWITCH_CSV) as f:
        r = csv.DictReader(f)
        for row in r:
            rows.append({
                "delta_r": float(row["delta_r_m"]),
                "step": int(row["step"]),
                "phi_deg": int(row["step"]) * 360.0 / PATH_STEPS,
                "from": row["edge_at_0"],
                "to": row["edge_at_delta"],
                "min_0": float(row["min_at_0"]),
                "min_d": float(row["min_at_delta"]),
            })
    return rows


def main():
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    if not EXP28_SWITCH_CSV.exists():
        print(f"ERROR: {EXP28_SWITCH_CSV} not found.", flush=True); return
    events = load_switch_events()
    n_events = len(events)
    print(f"Loaded {n_events} switching events from exp_028.", flush=True)

    # --- Annotate with true/tie ---
    # A switch is a "true switch" if the new limiting margin differs from the old one
    # by more than TIE_TOL. If they are essentially equal at the switching point,
    # the switch is a numerical tie (the two edges cross, and the argmin flips
    # between adjacent sampled points).
    for e in events:
        e["gap"] = abs(e["min_d"] - e["min_0"])
        e["is_true"] = e["gap"] > TIE_TOL

    # --- CSV 1: switching_events ---
    with open(results_dir / "switching_events.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "step", "phi_deg", "from_edge", "to_edge",
                    "min_at_0", "min_at_delta", "gap", "is_true_switch"])
        for e in events:
            w.writerow([f"{e['delta_r']:.4f}", e["step"], f"{e['phi_deg']:.2f}",
                        e["from"], e["to"],
                        f"{e['min_0']:+.6e}", f"{e['min_d']:+.6e}",
                        f"{e['gap']:.3e}", "yes" if e["is_true"] else "no"])

    # --- CSV 2: transition_patterns ---
    pattern_counts = {}
    pattern_true = {}
    pattern_tie = {}
    for e in events:
        key = (e["from"], e["to"])
        pattern_counts[key] = pattern_counts.get(key, 0) + 1
        if e["is_true"]:
            pattern_true[key] = pattern_true.get(key, 0) + 1
        else:
            pattern_tie[key] = pattern_tie.get(key, 0) + 1
    with open(results_dir / "transition_patterns.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["from_edge", "to_edge", "total", "true_switch", "near_tie"])
        for (fr, to), cnt in sorted(pattern_counts.items(),
                                     key=lambda kv: -kv[1]):
            w.writerow([fr, to, cnt,
                        pattern_true.get((fr, to), 0),
                        pattern_tie.get((fr, to), 0)])

    # --- CSV 3: switching_by_delta_r ---
    by_dr = {}
    for e in events:
        d = round(e["delta_r"], 4)
        if d not in by_dr:
            by_dr[d] = {"total": 0, "true": 0, "tie": 0,
                        "unique_steps": set()}
        by_dr[d]["total"] += 1
        by_dr[d]["unique_steps"].add(e["step"])
        if e["is_true"]:
            by_dr[d]["true"] += 1
        else:
            by_dr[d]["tie"] += 1
    with open(results_dir / "switching_by_delta_r.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "total_switches", "true_switches",
                    "near_ties", "unique_path_points"])
        for d in sorted(by_dr):
            v = by_dr[d]
            w.writerow([f"{d:.4f}", v["total"], v["true"], v["tie"],
                        len(v["unique_steps"])])

    # --- CSV 4: switching_map (delta_r, phi, from, to) ---
    with open(results_dir / "switching_map.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["delta_r_m", "phi_deg", "from_edge", "to_edge", "is_true_switch"])
        for e in events:
            w.writerow([f"{e['delta_r']:.4f}", f"{e['phi_deg']:.2f}",
                        e["from"], e["to"],
                        "yes" if e["is_true"] else "no"])

    # --- Persistence: a switch at (delta_r, step) is "persistent" if it appears
    # at consecutive delta_r values.
    # We sort by (step, delta_r) and check if the same (step, from, to) appears
    # at the next delta_r in the sequence.
    events_by_step = {}
    for e in events:
        key = (e["step"], e["from"], e["to"])
        events_by_step.setdefault(key, []).append(e["delta_r"])
    persistence = []
    for key, dr_list in events_by_step.items():
        dr_sorted = sorted(dr_list)
        runs = []
        if dr_sorted:
            run_start = dr_sorted[0]
            prev = dr_sorted[0]
            for d in dr_sorted[1:]:
                if abs(d - prev - 0.005) < 1e-6:
                    prev = d
                else:
                    runs.append((run_start, prev, len([x for x in dr_sorted
                                                       if run_start <= x <= prev])))
                    run_start = d
                    prev = d
            runs.append((run_start, prev, len([x for x in dr_sorted
                                               if run_start <= x <= prev])))
        persistence.append((key, runs))

    # --- summary.json ---
    n_true = sum(1 for e in events if e["is_true"])
    n_tie = n_events - n_true
    gaps = np.array([e["gap"] for e in events])
    phi_vals = np.array([e["phi_deg"] for e in events])
    dr_vals = np.array([e["delta_r"] for e in events])

    summary = {
        "total_switch_events": n_events,
        "true_switches": n_true,
        "near_ties": n_tie,
        "tie_fraction": float(n_tie) / n_events if n_events else 0.0,
        "gap_stats": {
            "min": float(np.min(gaps)) if len(gaps) else None,
            "max": float(np.max(gaps)) if len(gaps) else None,
            "mean": float(np.mean(gaps)) if len(gaps) else None,
        },
        "delta_r_range": [float(np.min(dr_vals)), float(np.max(dr_vals))] if len(dr_vals) else None,
        "phi_range": [float(np.min(phi_vals)), float(np.max(phi_vals))] if len(phi_vals) else None,
        "pattern_counts": {f"{fr}->{to}": cnt for (fr, to), cnt in sorted(
            pattern_counts.items(), key=lambda kv: -kv[1])},
        "persistent_switches": sum(1 for key, runs in persistence
                                    if any(r[2] > 1 for r in runs)),
        "n_persistent_keys": len([1 for key, runs in persistence
                                    if any(r[2] > 1 for r in runs)]),
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    # --- Plot 1: phi histogram of switch events ---
    if n_events > 0:
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.hist(phi_vals, bins=72, color="purple", alpha=0.7, edgecolor="black")
        ax.set_xlabel("phi on path (deg)")
        ax.set_ylabel("switch event count")
        ax.set_title("exp_029 — distribution of switch events along the path (phi)")
        ax.set_xlim(0, 360)
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(results_dir / "switch_histogram_phi.png", dpi=120)
        plt.close(fig)

    # --- Plot 2: switching map in (delta_r, phi) ---
    if n_events > 0:
        fig, ax = plt.subplots(figsize=(10, 5))
        true_mask = np.array([e["is_true"] for e in events])
        # plot ties first (grey), then true switches
        if np.any(~true_mask):
            ax.scatter(dr_vals[~true_mask], phi_vals[~true_mask],
                       s=8, color="grey", alpha=0.4, label="near-tie")
        if np.any(true_mask):
            ax.scatter(dr_vals[true_mask], phi_vals[true_mask],
                       s=8, color="crimson", alpha=0.6, label="true switch")
        ax.set_xlabel("delta_r (m)")
        ax.set_ylabel("phi on path (deg)")
        ax.set_title("exp_029 — switch map in (delta_r, phi) space")
        ax.set_yticks(np.arange(0, 361, 45))
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "switch_map_delta_phi.png", dpi=120)
        plt.close(fig)

    # --- Plot 3: true vs tie fraction ---
    if by_dr:
        ds = np.array(sorted(by_dr))
        true_counts = np.array([by_dr[d]["true"] for d in ds])
        tie_counts = np.array([by_dr[d]["tie"] for d in ds])
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.bar(ds, true_counts, width=0.004, label="true switch", color="crimson")
        ax.bar(ds, tie_counts, width=0.004, bottom=true_counts,
               label="near-tie", color="grey")
        ax.set_xlabel("delta_r (m)")
        ax.set_ylabel("switch count")
        ax.set_title("exp_029 — true vs near-tie switches per delta_r")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(results_dir / "true_vs_tie.png", dpi=120)
        plt.close(fig)

    # --- Console ---
    print("exp_029 completed.", flush=True)
    print(f"  total events: {n_events}", flush=True)
    print(f"  true switches: {n_true}  near-ties: {n_tie}", flush=True)
    print(f"  gap (min/mean/max): "
          f"{np.min(gaps):.3e} / {np.mean(gaps):.3e} / {np.max(gaps):.3e} m",
          flush=True)
    print(f"  phi range: {np.min(phi_vals):.1f} .. {np.max(phi_vals):.1f} deg",
          flush=True)
    print("  pattern counts (total / true / tie):", flush=True)
    for (fr, to), cnt in sorted(pattern_counts.items(), key=lambda kv: -kv[1]):
        print(f"    {fr} -> {to}: {cnt} / "
              f"{pattern_true.get((fr, to), 0)} / "
              f"{pattern_tie.get((fr, to), 0)}", flush=True)
    print(f"  persistent keys: {summary['n_persistent_keys']}", flush=True)
    print(f"  outputs in: {results_dir.resolve()}", flush=True)


if __name__ == "__main__":
    main()
