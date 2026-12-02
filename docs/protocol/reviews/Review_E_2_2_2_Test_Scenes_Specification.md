# 2.2.2 — Minimal Test Scenes Specification (Revised)

**Status:** Review Required Before Acceptance
**Scope:** Independent scene specifications for the three reference tests. No engine selection, no execution.

## 1. Scene A — Solar Shadow

**Purpose:** Test shadow accuracy at low solar angles (ENV-01).

**Geometry:**
*   Flat horizontal surface.
*   Single opaque object of known height (h = 1m).
*   **Required:** Fixed direction of the object relative to the sun's rays.
*   **Required:** Reference point for measuring shadow start and end.

**Lighting:**
*   Directional light source.
*   Solar elevation angles: 1.5°, 5°, 15°.
*   Solar azimuth: fixed or controlled.

**Controlled Variables:**
*   Solar elevation angle.
*   Solar azimuth.

**Fixed Variables:**
*   Surface flatness.
*   Object height and orientation.
*   Material.
*   Camera position.

**Measurement Outputs:**
*   Shadow length (with \(L_{theory} = h / \tan(\theta)\)).
*   Shadow direction (horizontal projection).
*   Shadow boundary sharpness (method for non-sharp edges).
*   Prevention of shadow clipping at scene boundaries.

**Key Note:** The object's orientation relative to the sun's rays must be specified to ensure the shadow falls within the measurement area.

---

## 2. Scene B — PSR & Vacuum

**Purpose:** Test direct-sun occlusion, secondary illumination control, and vacuum optical conditions (ENV-02, ENV-04).

**Geometry:**
*   Single crater.

**Lighting:**
*   Solar source (blocked/unblocked).
*   Secondary illumination (ON/OFF).
*   Fog (ON/OFF).
*   Ambient illumination (ON/OFF).

**Controlled Variables:**
*   Secondary illumination state.
*   Fog state.
*   Ambient state.
*   Exposure settings.

**Fixed Variables:**
*   Crater geometry.
*   Camera position.
*   Material.

**Measurement Outputs (Separated):**
*   **Direct illumination:** Is direct sunlight blocked?
*   **Secondary illumination:** Is the activated source measurable?
*   **Ambient contribution:** Is there artificial ambient light?
*   **Scattering contribution:** Is there fog or atmospheric scattering?

**Key Note:** Pixel blackness is not sufficient evidence of PSR. The three optical conditions (Direct, Scattering, Ambient) must be measured separately.

---

## 3. Scene C — Repeatability

**Purpose:** Test reproducibility across five runs, separating geometric, lighting, and rendering determinism (ENV-07).

**Geometry:**
*   Static scene.
*   Fixed camera.
*   Known geometry.

**Lighting:**
*   Fixed lighting.
*   Fixed materials.

**Controlled Variables:**
*   Run number (5 runs).
*   Seed (if randomness exists).

**Fixed Variables:**
*   Geometry.
*   Lighting.
*   Materials.
*   Camera.
*   Engine version.
*   Hardware.
*   **Exposure and post-processing settings.**
*   **Image resolution.**

**Determinism Levels:**
| Level | Measurement |
| :--- | :--- |
| Geometric Determinism | Object positions and geometry. |
| Lighting Determinism | Shadow positions, directions, illumination values. |
| Rendering Determinism | Pixel-by-pixel comparison. |

**Key Note:** Visual matching is not a substitute for geometric matching. Exposure and post-processing must be fixed to avoid false differences.

---

## 4. Cross-Scene Consistency

**Adopted Rule:** Shared configuration does not imply shared geometry.

**Shared Across Scenes:**
*   Engine version.
*   Environment settings.
*   Resource logging methodology.
*   Run definition rules.

**Independent Across Scenes:**
*   Geometry.
*   Materials.
*   Cameras.
*   Lighting specifics (except as required by the test).

**Rationale:** Each scene has an independent measurement purpose. Forcing shared geometry would compromise the test validity.

---

## 5. Decision
**Status:** Review Required Before Acceptance.
*   Scene A: Needs geometric measurement refinement.
*   Scene B: Needs optical contribution separation.
*   Scene C: Needs determinism level fixation.
*   Cross-Scene: Needs shared configuration vs. independent geometry rule.

**Next Step:** After these corrections are accepted, proceed to 2.2.3 (Measurement & Logging) with a clear understanding of what data must be recorded.
