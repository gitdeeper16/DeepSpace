# A3.1 — Comparative Capability Assessment (Documentary)

**Status:** Requirements CLOSED, Comparative Validation IN PROGRESS
**Scope:** Documentary assessment of Isaac Sim and Gazebo against A3.1 requirements. No engine selection authorized.

## 1. Evaluation Criteria
*   **Documented:** Officially documented capability.
*   **Partially Documented:** Basic capability exists, but full requirement needs configuration or add-ons.
*   **Custom Implementation Required:** Native support insufficient; requires custom development.
*   **Not Established:** Available evidence insufficient.

**Rule:** A feature's existence does not prove its suitability for the lunar environment. (e.g., shadow support ≠ accurate shadows at 1.5° solar elevation).

## 2. Documentary Assessment Matrix

| Requirement | Isaac Sim | Gazebo | Notes |
| :--- | :--- | :--- | :--- |
| **ENV-01** (Illumination) | Partial | Partial | Both support directional light/shadows, but accuracy at low angles unproven. |
| **ENV-02** (PSR) | Partial | Partial | Both allow scene geometry/light control, but no documented PSR test. |
| **ENV-03** (Regolith) | Documented* | Documented* | Basic PBR support. Lunar regolith accuracy requires reference data. |
| **ENV-04** (Vacuum) | Partial | Partial | Both allow lighting control. Gazebo documents Fog (must be disabled). No optical vacuum test yet. |
| **ENV-05** (Dust) | Custom | Custom | No native lunar dust simulation. Both require add-ons. |
| **ENV-06** (Aliasing) | Not Established | Not Established | Repetitive textures possible, but experimental validity unproven. |
| **ENV-07** (Repeatability) | Partial | Not Established | Isaac Lab documents device/version constraints. Gazebo lacks comprehensive determinism proof. |
| **ENV-08** (Thermal) | Deferred | Deferred | Not required at this stage. |

*\*Documented basic capability, not proven lunar accuracy.*

## 3. Interim Conclusion
1.  No evidence to favor Isaac Sim across all environmental requirements.
2.  Gazebo has documented capabilities in lighting, materials, and shadows; it is not merely a "low-cost alternative."
3.  Requirements ENV-02, ENV-04, ENV-06, ENV-07 cannot be resolved by documentation alone.

## 4. Adopted Status
*   **A3.1 Requirements Baseline:** CLOSED
*   **Comparative Validation:** IN PROGRESS
*   **Evidence Gaps:** IDENTIFIED
*   **Controlled Pilot:** NOT STARTED
*   **Engine Selection:** NOT AUTHORIZED
*   **A3.3 (Sensor Modeling):** DEFERRED

## 5. Next Step: A3.1-E (Evidence Gap Resolution)
Three reference tests to be conducted:
1.  **Solar Shadow Test:** Single terrain, solar angles 1.5°, 5°, 15°; measure shadow length/direction.
2.  **PSR & Vacuum Test:** One crater, direct sun occlusion; compare images with secondary illumination ON/OFF.
3.  **Repeatability Test:** Re-run identical scenes; compare images/shadows/geometry numerically.

**Constraint:** Use identical geometry, materials, and parameters where possible. Record differences that cannot be unified.
