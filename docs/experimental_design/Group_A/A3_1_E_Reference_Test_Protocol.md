# A3.1-E — Reference Test Protocol for Engine Comparison

**Status:** Protocol Defined (Execution NOT STARTED)
**Scope:** Comparative tests for Isaac Sim and Gazebo against A3.1 environmental requirements. No experimental results claimed.

## 1. General Constraints
*   **Variables:** Engine version, OS, GPU driver, rendering settings, physics settings, scene geometry, materials, and lighting must be fixed and logged for each run.
*   **Expected vs. Actual:** Any discussion of expected outcomes based on documentation must be labeled "Documentary Hypothesis". Only actual runs produce "Experimental Evidence".

## 2. Test 1: Solar Shadow Test (ENV-01)

**Setup:**
*   Flat horizontal terrain.
*   A single opaque object of known height (h = 1m).
*   No other occluders.
*   Solar angles: 1.5°, 5°, 15°.
*   The light beam must be perpendicular to one dimension of the object.

**Measurements:**
*   **Shadow Length Error (E_L):** \(E_L = \frac{|L_{sim} - L_{theory}|}{L_{theory}} \times 100\) where \(L_{theory} = h / \tan(\theta)\).
    *   *Theoretical:* 1.5° -> 38.19m, 5° -> 11.43m, 15° -> 3.73m.
*   **Shadow Direction Error:** Angular deviation from the expected direction.
*   **Shadow Boundary Sharpness:** Qualitative or gradient-based measurement.
*   **Geometric Consistency:** Consistency across the three angles.

**Acceptance Criteria:**
*   Shadow must not be clipped at scene boundaries (requires sufficient scene size).
*   Thresholds for E_L and direction error are **Pending** until geometric grid resolution and image resolution are fixed.

## 3. Test 2: PSR & Vacuum Test (ENV-02, ENV-04)

**Setup:**
*   A single crater.
*   Direct sunlight blocked.
*   Camera settings and post-processing (Tone Mapping) fixed and logged.

**Measurements:**
*   **Illumination:** Measured at specific points inside the crater (not just pixel blackness).
*   **Scattering:** Check for atmospheric scattering (fog/haze).
*   **Ambient:** Check for artificial ambient illumination.
*   **Direct:** Confirm direct solar is blocked.

**Acceptance Criteria:**
*   **Condition OFF:** Absence of unallowed secondary illumination contributions, measured via radiometric values (not just pixel blackness).
*   **Condition ON:** Measurable presence of the activated secondary sources.
*   Must explicitly distinguish between absent scattering, absent ambient, and absent direct sunlight.

## 4. Test 3: Repeatability Test (ENV-07)

**Setup:**
*   Identical scene, fixed seeds, fixed engine/driver/settings.
*   Run 5 times.

**Determinism Levels:**
1.  **Geometric Determinism:** Scene geometry and object positions match.
2.  **Lighting Determinism:** Shadow positions, directions, and lighting properties match.
3.  **Rendering Determinism:** Pixel-by-pixel image match.

**Acceptance Criteria:**
*   Pixel-by-pixel is a metric, but not the sole criterion.
*   5 runs are a preliminary check, not a proof of general engine determinism.
*   Differences must be classified by level (Geometric, Lighting, Rendering).

## 5. Execution Status
*   **Test Protocols:** Defined.
*   **Thresholds:** Pending.
*   **Measurement Calibration:** Pending.
*   **Execution:** NOT STARTED.
*   **Simulated Results:** NOT ACCEPTED AS EXPERIMENTAL EVIDENCE.
