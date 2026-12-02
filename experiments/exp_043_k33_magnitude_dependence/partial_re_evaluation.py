"""
exp_043 — Partial Re-Evaluation of Local Minima
================================================

IMPORTANT — this is NOT pure post-processing.

The original Exp_043 CSV (results/magnitude_dependence.csv) stores only
the minima that were successfully tracked (branches_json). It does not
preserve the raw output of find_local_minima. Therefore the distinction
between "geometric disappearance" and "tracking failure" cannot be made
from the CSV alone.

This script RE-EVALUATES the geometry for the specific (alpha, theta)
pairs where tracking_audit.csv reported mismatch == yes. It calls:
  - sim.build_rover          (deterministic, verified)
  - apply_k33_direction      (imported from exp_043, unchanged)
  - find_local_minima        (imported from exp_043, unchanged)

It does NOT re-run the full Exp_043 loop (180 angles x 5 alphas).
It does NOT write to results/magnitude_dependence.csv.
It ONLY recomputes what was not saved.

For each mismatch row, the raw minima count is compared to:
  - the recorded n_minima           (from the original CSV)
  - the recorded branches_tracked   (from the original CSV)

Verdicts:
  TRACKING_FAILURE : raw == recorded n_minima  -> tracking dropped a real minimum
  RAW_GREATER      : raw >  recorded n_minima  -> find_local_minima found more than CSV shows
  CONTRADICTION    : raw <  recorded n_minima  -> logically impossible, stop

Outputs (under audit/results/):
  partial_re_eval.csv
  partial_re_eval_summary.json
  partial_re_eval_report.txt
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

# Make exp_043 importable from the parent directory
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import exp_043


AUDIT_CSV     = Path("audit/results/tracking_audit.csv")
OUT_DIR       = Path("audit/results")
TARGET_ALPHAS = [0.15, 0.20]
BUILD_ROVER_KW = dict(com_height=0.30, base_radius=0.25)

# Reference values verified in the determinism test
EXPECTED_COM_XY = np.array([-9.25185854e-18, -4.62592927e-17])


def load_mismatch_rows():
    """Only rows flagged mismatch == yes, at target alphas."""
    rows = []
    with open(AUDIT_CSV) as f:
        for row in csv.DictReader(f):
            alpha = float(row["delta_alpha"])
            if row["mismatch"] == "yes" and round(alpha, 2) in TARGET_ALPHAS:
                rows.append({
                    "delta_alpha": alpha,
                    "theta": float(row["theta"]),
                    "n_minima_recorded": int(row["n_minima"]),
                    "n_tracked_recorded": int(row["branches_tracked"]),
                    "n_untracked_recorded": int(row["n_untracked"]),
                    "max_shift_recorded": (
                        float(row["max_shift_from_prev_deg"])
                        if row["max_shift_from_prev_deg"] else None
                    ),
                })
    return rows


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    rows = load_mismatch_rows()
    print(f"Loaded {len(rows)} mismatch rows from {AUDIT_CSV}", flush=True)

    if not rows:
        print("No mismatch rows to re-evaluate. Nothing to do.", flush=True)
        return

    # ---- Rebuild base geometry EXACTLY as exp_043.main() lines 230-231 ----
    base_rover = exp_043.sim.build_rover(**BUILD_ROVER_KW)
    com_xy = base_rover["com_xy"].copy()

    # ---- Determinism sanity check against reference values ----
    if not np.allclose(com_xy, EXPECTED_COM_XY, atol=1e-15):
        raise RuntimeError(
            f"Determinism check failed: com_xy={com_xy} != expected "
            f"{EXPECTED_COM_XY}. Aborting before any comparison.")

    print(f"  base_rover rebuilt; com_xy = {com_xy}", flush=True)
    print(f"  contact_points[0] = {base_rover['contact_points'][0]}", flush=True)
    print(f"  contact_points[1] = {base_rover['contact_points'][1]}", flush=True)
    print(f"  contact_points[2] = {base_rover['contact_points'][2]}", flush=True)
    print(f"  DELTA_R = {exp_043.DELTA_R}, "
          f"PATH_STEPS = {exp_043.PATH_STEPS}, "
          f"PATH_AMPLITUDE = {exp_043.PATH_AMPLITUDE}", flush=True)

    # ---- Re-evaluate each mismatch row ----
    out_rows = []
    verdict_counts = {"TRACKING_FAILURE": 0, "RAW_GREATER": 0, "CONTRADICTION": 0}

    for r in rows:
        rover = exp_043.apply_k33_direction(
            base_rover,
            exp_043.DELTA_R,
            r["delta_alpha"],
            r["theta"],
        )
        contacts = rover["contact_points"].copy()
        minima_raw = exp_043.find_local_minima(contacts, com_xy)
        n_raw = len(minima_raw) if minima_raw is not None else 0

        n_rec = r["n_minima_recorded"]
        if n_raw == n_rec:
            verdict = "TRACKING_FAILURE"
        elif n_raw > n_rec:
            verdict = "RAW_GREATER"
        else:
            verdict = "CONTRADICTION"
        verdict_counts[verdict] += 1

        # Record raw minima phis for auditability
        raw_phis = sorted(
            [round(float(m["phi_deg"]), 3) for m in minima_raw]
        ) if minima_raw else []

        out_rows.append({
            "delta_alpha": r["delta_alpha"],
            "theta": r["theta"],
            "n_minima_recorded": n_rec,
            "n_tracked_recorded": r["n_tracked_recorded"],
            "n_untracked_recorded": r["n_untracked_recorded"],
            "n_minima_raw": n_raw,
            "verdict": verdict,
            "raw_phis_deg": raw_phis,
        })

        if (len(out_rows) % 25 == 0) or (len(out_rows) == len(rows)):
            print(f"  [{len(out_rows)}/{len(rows)}] done", flush=True)

    # ---- Write CSV ----
    csv_out = OUT_DIR / "partial_re_eval.csv"
    with open(csv_out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "delta_alpha", "theta",
            "n_minima_recorded", "n_tracked_recorded", "n_untracked_recorded",
            "n_minima_raw", "verdict", "raw_phis_deg",
        ])
        for r in out_rows:
            w.writerow([
                f"{r['delta_alpha']:.2f}",
                f"{r['theta']:.2f}",
                r["n_minima_recorded"],
                r["n_tracked_recorded"],
                r["n_untracked_recorded"],
                r["n_minima_raw"],
                r["verdict"],
                json.dumps(r["raw_phis_deg"]),
            ])

    # ---- Per-alpha verdict breakdown ----
    per_alpha = {}
    for alpha in TARGET_ALPHAS:
        a_rows = [r for r in out_rows if round(r["delta_alpha"], 2) == alpha]
        per_alpha[f"{alpha:.2f}"] = {
            "n_rows": len(a_rows),
            "verdict_counts": {
                v: sum(1 for r in a_rows if r["verdict"] == v)
                for v in verdict_counts
            },
            "raw_greater_examples": [
                {"theta": r["theta"],
                 "n_rec": r["n_minima_recorded"],
                 "n_raw": r["n_minima_raw"]}
                for r in a_rows if r["verdict"] == "RAW_GREATER"
            ][:10],
            "contradiction_examples": [
                {"theta": r["theta"],
                 "n_rec": r["n_minima_recorded"],
                 "n_raw": r["n_minima_raw"]}
                for r in a_rows if r["verdict"] == "CONTRADICTION"
            ][:10],
        }

    # ---- Summary JSON ----
    summary = {
        "audit_csv": str(AUDIT_CSV),
        "n_mismatch_rows": len(rows),
        "target_alphas": TARGET_ALPHAS,
        "build_rover_kw": BUILD_ROVER_KW,
        "com_xy": com_xy.tolist(),
        "delta_r": exp_043.DELTA_R,
        "path_steps": exp_043.PATH_STEPS,
        "path_amplitude": exp_043.PATH_AMPLITUDE,
        "verdict_counts_total": verdict_counts,
        "per_alpha": per_alpha,
        "interpretation": {
            "TRACKING_FAILURE": (
                "raw minima count == recorded n_minima. The geometry produces "
                "exactly what the original run found. The loss is in the "
                "tracking step (branches_json), not in the geometry."
            ),
            "RAW_GREATER": (
                "raw minima count > recorded n_minima. find_local_minima now "
                "finds MORE minima than the original run recorded. This may "
                "indicate the original run's find_local_minima output was "
                "post-filtered before being counted as n_minima, OR that "
                "the geometry differs. Needs scrutiny."
            ),
            "CONTRADICTION": (
                "raw minima count < recorded n_minima. With identical code "
                "and identical inputs this should be impossible. Indicates "
                "either non-determinism in a dependency, or a difference in "
                "how n_minima was recorded. STOP and investigate."
            ),
        },
        "limitation": (
            "This re-evaluation uses the SAME code (exp_043.apply_k33_direction, "
            "exp_043.find_local_minima) and the SAME deterministic base_rover. "
            "It does not modify any original file. It does not write to "
            "magnitude_dependence.csv. If verdict is TRACKING_FAILURE for "
            "most rows, then the geometry is intact and the original Exp_043 "
            "narrative holds; if verdict is RAW_GREATER for many rows, the "
            "original n_minima column may need re-examination."
        ),
    }
    (OUT_DIR / "partial_re_eval_summary.json").write_text(
        json.dumps(summary, indent=2))

    # ---- Report ----
    lines = []
    lines.append("exp_043 — Partial Re-Evaluation Report")
    lines.append("=" * 60)
    lines.append("")
    lines.append("This is a partial re-evaluation, not pure post-processing.")
    lines.append("See module docstring for scope and limitations.")
    lines.append("")
    lines.append(f"Input: {AUDIT_CSV}")
    lines.append(f"Mismatch rows loaded: {len(rows)}")
    lines.append(f"Target alphas: {TARGET_ALPHAS}")
    lines.append("")
    lines.append("Reference geometry (verified deterministic):")
    lines.append(f"  com_xy            = {com_xy}")
    lines.append(f"  contact_points[0] = {base_rover['contact_points'][0]}")
    lines.append(f"  contact_points[1] = {base_rover['contact_points'][1]}")
    lines.append(f"  contact_points[2] = {base_rover['contact_points'][2]}")
    lines.append(f"  DELTA_R           = {exp_043.DELTA_R}")
    lines.append(f"  PATH_STEPS        = {exp_043.PATH_STEPS}")
    lines.append(f"  PATH_AMPLITUDE    = {exp_043.PATH_AMPLITUDE}")
    lines.append("")
    lines.append("Verdict counts (total):")
    for v, c in verdict_counts.items():
        lines.append(f"  {v:18s} : {c}")
    lines.append("")
    lines.append("Per-alpha breakdown:")
    for alpha_str, pa in per_alpha.items():
        lines.append(f"  alpha = {alpha_str}")
        lines.append(f"    n_rows            = {pa['n_rows']}")
        for v, c in pa["verdict_counts"].items():
            lines.append(f"    {v:18s}  = {c}")
        if pa["contradiction_examples"]:
            lines.append("    contradiction examples (theta, n_rec, n_raw):")
            for ex in pa["contradiction_examples"]:
                lines.append(
                    f"      theta={ex['theta']:.2f}  "
                    f"n_rec={ex['n_rec']}  n_raw={ex['n_raw']}")
    lines.append("")
    lines.append("Interpretation summary:")
    for v, txt in summary["interpretation"].items():
        lines.append(f"  {v}:")
        lines.append(f"    {txt}")
    lines.append("")
    lines.append("LIMITATION:")
    lines.append(f"  {summary['limitation']}")
    (OUT_DIR / "partial_re_eval_report.txt").write_text("\n".join(lines))

    # ---- Console ----
    print("", flush=True)
    print("Partial re-evaluation completed.", flush=True)
    print(f"  mismatch rows processed : {len(rows)}", flush=True)
    for v, c in verdict_counts.items():
        print(f"  {v:18s} : {c}", flush=True)
    print(f"  outputs in              : {OUT_DIR.resolve()}", flush=True)
    if verdict_counts["CONTRADICTION"] > 0:
        print("", flush=True)
        print("WARNING: CONTRADICTION rows present. "
              "Inspect partial_re_eval.csv before drawing conclusions.",
              flush=True)


if __name__ == "__main__":
    main()
