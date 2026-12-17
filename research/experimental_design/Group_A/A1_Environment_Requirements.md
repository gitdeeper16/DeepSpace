# A1 — Environment Requirements

**Status:** Structurally Accepted (Revision 2) — Review E

## 1. Operational Context (Environment Scope)
*   **Domain:** Lunar surface.
*   **GPS:** Denied (no absolute positioning available).
*   **Terrain:** Unstructured, variable slope, rocks, craters, and regolith.
*   **Illumination:** Variable (harsh shadows, low-angle sun), affecting visual sensing.

## 2. Ground-Truth Reference (Simulation-Level)
The simulation environment must provide a ground-truth reference for the rover's true state, which is strictly isolated from the operational system (as per Figure 2).
*   **Ground-Truth State (s_GT):** Position, orientation, velocity (accessible only to the evaluator).

## 3. Environmental Variables Provided (What the Environment Offers)
The environment model must provide the following inputs (which the rover's perception and planning systems may consume):
*   **Terrain Map:** Elevation, slope, and traversability data.
*   **Illumination Map:** Light intensity and shadow boundaries.
*   **Visual Features / Landmarks:** Availability, density, and visual characteristics (or lack thereof).

## 4. Scenario Alignment (Environmental Conditions Only)
The environment must be capable of representing the following conditions, without pre-assuming their computational impact:
*   **S0 (Nominal):** Flat, well-lit terrain, adequate features.
*   **S1 (Gradual Drift):** Gradual change in terrain texture or lighting over time.
*   **S2 (Step Spike):** Sudden obstacle or abrupt lighting change.
*   **S3 (Miscalibrated):** Terrain that induces visual aliasing (e.g., repetitive patterns).
*   **S4 (Tight Budget):** Environmental conditions that *may* increase perception or planning load (e.g., dense features, high-resolution terrain), but the computational load is determined by the algorithms, not the environment alone.
*   **S5 (Severe Stress):** Compound environmental conditions (e.g., low light + rough terrain + feature scarcity).

## 5. Constraints
*   Must be compatible with GPS-denied visual navigation.
*   Must provide the necessary inputs for the perception and localization modules without dictating their internal algorithms.
*   Must allow for controlled scenario generation (the *mechanism* for generating uncertainty is defined in the perception/localization model, not here).

**Open Questions:**
*   Specific lunar dataset (e.g., LRO/LOLA)? [TBD]
*   Spatial resolution? [TBD]
