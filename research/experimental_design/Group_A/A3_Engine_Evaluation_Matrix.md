# A3 — Engine Evaluation Matrix (Preliminary)

**Status:** Documentary Screening (Review E)
**Scope:** Initial comparison of candidate engines against A3 functional requirements. Not a final selection. No implementation authorized.

## 1. Candidate Engines
1.  Gazebo Sim
2.  NVIDIA Isaac Sim
3.  Unity Simulation Pro
4.  Webots
5.  PyBullet
6.  MuJoCo

## 2. Evaluation Criteria (from A3)
*   2.1 Environment Representation
*   2.2 Rover State Evolution
*   2.3 Sensor Simulation
*   2.4 Ground-Truth Isolation
*   2.5 Scenario Control & Reproducibility

## 3. Preliminary Matrix

| Engine | 2.1 Env | 2.2 State | 2.3 Sensors | 2.4 Isolation | 2.5 Repro |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Gazebo** | Strong | Strong | Strong | Architectural Dev | Needs Verification |
| **Isaac Sim** | Strong | Strong | Strong | Architectural Dev | Strong (Preliminary) |
| **Unity** | Strong | Strong | Strong | Architectural Dev | Strong (Preliminary) |
| **Webots** | Strong (Prelim) | Strong | Strong | Architectural Dev | Needs Verification |
| **PyBullet** | Partial | Strong | Partial | Architectural Dev | Needs Custom Dev |
| **MuJoCo** | Partial | Strong | Partial | Architectural Dev | Needs Custom Dev |

**Key Definitions:**
*   *Strong:* Documented capabilities directly relevant.
*   *Partial:* Basic capabilities exist, but full requirement needs customization.
*   *Architectural Dev:* Not an engine feature; must be designed on top of any engine.
*   *Needs Verification:* Requires technical inspection.

## 4. Critical Notes for DeepSpace
1.  **Ground-Truth Isolation is not an engine feature.** It is a system architecture requirement (Figure 2). No engine is favored for simply exposing ground truth.
2.  **Visual Environment is as critical as Physics.** The engine must support variable illumination, shadows, and repetitive textures (Perceptual Aliasing) to test localization degradation.
3.  **Logging does not equal Resource Accounting.** The engine's logging must be mapped to the specific definitions of `work_consumed` and `execution_resource_consumed` established in Review D. No engine is assumed to provide this mapping by default.

## 5. Next Step
Compare **Gazebo Sim** and **Isaac Sim** specifically on:
*   A3.1 (Environment: Lunar terrain, illumination).
*   A3.3 (Sensors: Visual camera output, noise models).

---

## 6. Interim Judgment (Post-Verification)

**Correction:** The previous comparison lacked comparative evidence to claim Gazebo's illumination is inferior to Isaac Sim. Both have documented capabilities for environment representation and sensor simulation. 

*   **Isaac Sim:** Leading Visual Candidate. (Documented RTX pipeline, advanced noise models, USD environment).
*   **Gazebo Sim:** Viable Comparative Candidate. (Documented OGRE2, sensor noise models, strong physics/ROS integration).
*   **Engine Selection:** **Not Decided.**

## 7. Critical Next Steps (Before Selection)

The following three checks are mandatory before any engine selection:

### A. ROS 2 Integration
*   **Isaac Sim:** Documents ROS 2 Humble/Jazzy support (recommended Jazzy on Ubuntu 24.04).
*   **Gazebo Sim:** Needs corresponding ROS 2 pathway verification.
*   *Requirement:* Both must be compared against the interface needs of L2/L3/L4.

### B. Computational Performance and Hardware Feasibility
*   **Isaac Sim:** Requires high-end GPU (RTX 4080 recommended), 16GB VRAM, 32GB RAM. Multi-sensor simulation may be VRAM-constrained.
*   **Gazebo Sim:** Generally lower hardware requirements, but must be verified for the specific lunar visual fidelity needed.
*   *Requirement:* The simulation engine's computational cost must not confound the measurement of `B_cmp_rem` (planning/replanning cost). The simulation cost must be separable from the rover's computational cost.

### C. Reproducibility
*   **Requirement:** Verify image reproducibility across runs, lighting/shadow stability, noise consistency with fixed seeds, and the ability to isolate engine variance from scenario variance.

## 8. DeepSpace-Specific Constraint
The simulation engine's resource consumption (GPU, VRAM, CPU) must be **strictly separated** from the rover's resource accounting (`work_consumed`, `execution_resource_consumed`). If the engine's overhead is high, it may mask or distort the measurement of the rover's actual planning efficiency (H2). Therefore, **hardware feasibility is not just an operational detail; it is a validity threat to the experiment.**

---

## 9. Architectural Decision: Resource Isolation (Preliminary)

**Status:** Adopted (Preliminary) — Review E
**Context:** The validity of H2 (computational efficiency) depends on measuring `B_cmp_rem` without contamination from the simulation engine's resource consumption.

**Decision:** We adopt the **Isolated Resources (Model B)** as a preliminary design requirement.
*   The simulation engine (rendering, physics, sensor generation) and the operational system (L2/L3/L4) must be allocated separate computational resources (e.g., separate CPU cores, separate GPU memory partitions, or separate machines).
*   **Rationale:** Resource contention (shared CPU/GPU) would introduce uncontrolled variance, confounding the measurement of the rover's actual computational cost. The experiment must isolate the rover's algorithmic efficiency from the simulator's overhead.
*   **Impact on Engine Selection:** This requirement does not favor Gazebo or Isaac Sim. Both can be architecturally isolated. However, it confirms that "simulation cost" (hardware requirements) is a separate budget from "rover computational cost" (`B_cmp_rem`).

**Note:** This is a preliminary decision. The exact implementation of isolation (e.g., Docker containers, separate VMs, or separate machines) will be specified later.

---

## 10. Precision on Resource Isolation (Correction)

**Correction:** "Resource Isolation" is not a binary state. It must be decomposed into:
1.  **Resource Allocation:** Assigning separate CPU cores, GPU partitions, etc.
2.  **Resource Isolation:** Preventing the simulator's memory, bandwidth, and thermal loads from affecting the operational system.
3.  **Measurement Isolation:** Ensuring that the measurement of `B_cmp_rem` (rover computation) excludes the simulator's overhead.

**Status:** Model B (Isolated Resources) is adopted as a *design requirement*, but the implementation of Allocation, Isolation, and Measurement Isolation remains a technical specification to be resolved in Review E.

## 11. Adopted Evaluation Protocol (A3.1 and A3.3)

**Order of Execution:**
1.  **A3.1 — Lunar Environment Fidelity:** Requirements definition and comparative protocol.
2.  **A3.3 — Sensor Modeling Fidelity:** Requirements definition and comparative protocol. (Deferred until A3.1 is fixed).
3.  **Comparative Capability Assessment:** Documentary evidence and reference tests for Isaac Sim and Gazebo.
4.  **Controlled Pilot:** Identical test scenes in both engines (fixed geometry, lighting, sensors).
5.  **Engine Selection:** Based on functional suitability, repeatability, and total cost.

**Constraint:** No engine is favored a priori. The goal is to select the engine that produces a **valid experimental environment**, not the "best" engine in general.

## 12. Revised Evaluation Matrix (To Evaluate)

| Criterion | Isaac Sim | Gazebo |
| :--- | :--- | :--- |
| Lunar Lighting | To Evaluate | To Evaluate |
| Extreme Shadows | To Evaluate | To Evaluate |
| Terrain Fidelity | To Evaluate | To Evaluate |
| Camera Modeling | To Evaluate | To Evaluate |
| Depth Sensing | To Evaluate | To Evaluate |
| Sensor Noise | To Evaluate | To Evaluate |
| Perceptual Aliasing Scenarios | To Evaluate | To Evaluate |
| Repeatability | To Evaluate | To Evaluate |
