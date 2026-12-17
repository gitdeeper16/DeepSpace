# A3.1-E — Documentary Hypothesis Register

**Status:** Registered (Review E)
**Date:** 2026-12-01
**Scope:** Documentary hypotheses for the three reference tests. No experimental results claimed. "Confidence" refers to the strength of documentary support, not the probability of engine success.

## 1. Hypothesis Register

| ID | Test | Hypothesis | Documentary Evidence | Expected Behavior | Confidence (Documentary) | Evidence Gap | Falsification Condition |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **H-01** | Solar Shadow | Isaac Sim will produce accurate shadow lengths at low solar angles. | RTX Path Tracing, direct lighting, shadow rendering. | Shadows match \(L = h/\tan(\theta)\) within a small margin. | Moderate | No documented test at 1.5°. | Shadow length error > threshold at 1.5°. |
| **H-02** | Solar Shadow | Gazebo will produce accurate shadow lengths at low solar angles. | OGRE2, directional lights, shadow casting. | Shadows match \(L = h/\tan(\theta)\) within a small margin. | Moderate | No documented test at 1.5°. | Shadow length error > threshold at 1.5°. |
| **H-03** | PSR & Vacuum | Isaac Sim will correctly represent complete direct-sun occlusion without artificial ambient light. | Advanced lighting controls (direct/indirect/ambient). | Zero direct sunlight; no artificial ambient if disabled. | Moderate | No documented PSR test. | Presence of unallowed ambient light when disabled. |
| **H-04** | PSR & Vacuum | Gazebo will correctly represent complete direct-sun occlusion without atmospheric scattering. | Rendering system control, PBR, plugins. | Zero direct sunlight; no fog if disabled. | Moderate | No documented PSR test. | Presence of fog or ambient light when disabled. |
| **H-05** | Repeatability (Geometric) | Isaac Sim will produce deterministic scene geometry across runs. | Isaac Lab documentation on determinism (same hardware/version). | Identical object positions across 5 runs. | **Strong** | Documentation is for Isaac Lab, not all Isaac Sim. | Geometric mismatch across runs. |
| **H-06** | Repeatability (Geometric) | Gazebo will produce deterministic scene geometry across runs. | Physics engine selection (DART), documented settings. | Identical object positions across 5 runs. | Weak | No comprehensive determinism proof for Gazebo Sim. | Geometric mismatch across runs. |
| **H-07** | Repeatability (Lighting) | Isaac Sim will produce deterministic lighting (shadows/illumination) across runs. | RTX determinism settings documented. | Identical shadow positions/directions. | Moderate | Limited documentation on lighting determinism. | Lighting mismatch across runs. |
| **H-08** | Repeatability (Lighting) | Gazebo will produce deterministic lighting across runs. | Rendering system control. | Identical shadow positions/directions. | Weak | No specific lighting determinism proof. | Lighting mismatch across runs. |
| **H-09** | Repeatability (Rendering) | Isaac Sim will produce pixel-identical images across runs. | RTX determinism settings documented. | Pixel-by-pixel match. | Moderate | Rendering determinism may be affected by parallelism. | Pixel mismatch across runs. |
| **H-10** | Repeatability (Rendering) | Gazebo will produce pixel-identical images across runs. | Rendering system control. | Pixel-by-pixel match. | Weak | No specific rendering determinism proof. | Pixel mismatch across runs. |

## 2. Overall Documentary Preference
*   **Geometric Repeatability:** Isaac documentation stronger.
*   **Lighting Repeatability:** Undetermined.
*   **Rendering Repeatability:** Isaac documentation stronger.
*   **Solar Shadow:** No preference.
*   **PSR & Vacuum:** No preference.
*   **Overall Engine Preference:** **NOT ESTABLISHED.**

## 3. Prohibited Inferences
The following inferences are **not allowed** at this stage:
1.  Isaac Sim is better for PSR because it uses RTX.
2.  Gazebo is more deterministic because it uses OGRE2 or multiple physics engines.
3.  The visually superior engine is the more valid engine for the rover experiment.

## 4. Status
*   **Documentary Hypotheses:** Registered.
*   **Controlled Pilot:** NOT STARTED.
*   **Engine Selection:** NOT AUTHORIZED.
