# A3 — Simulation Engine Requirements

**Status:** Structurally Accepted (Revision 2) — Review E
**Scope:** Functional Requirements Only (No Engine Selection, No Implementation)

## 1. Core Question
What capabilities must a simulation engine provide to represent the lunar environment (A1) and rover state (A2), and to support the experimental scenarios (S0–S5)?

## 2. Functional Requirements

### 2.1 Environment Representation (A1 Alignment)
The engine must support:
*   **Terrain:** Representation of unstructured lunar terrain (slope, rocks, craters, regolith).
*   **Illumination:** Dynamic or static lighting models, including harsh shadows and low-angle sun.
*   **Landmarks:** Placement, density, and visual characteristics of features (or featureless regions).
*   **Scenario Control:** The ability to configure and transition between S0–S5 conditions (e.g., gradual drift, step spikes, aliasing patterns).

### 2.2 Rover State Evolution (A2 Alignment)
The engine must support:
*   **Physical State:** Update of position, orientation, and velocity (kinematics/dynamics) based on control inputs.
*   **Resource State:** Support the representation and updating of battery level based on the declared energy-consumption model. Other resource-consumption measurements shall remain subject to the resource-accounting specification in Review D.
*   **Interaction State:** Representation of wheel-terrain interaction (e.g., slip) if required by the kinematic model.

### 2.3 Sensor Simulation
The engine must provide:
*   **Visual Sensors:** Camera output (stereo or monocular) with configurable noise and distortion models.
*   **Inertial Sensors:** IMU output (accelerometer, gyroscope) with configurable bias and noise.
*   **Proprioceptive Sensors:** Wheel encoders with configurable resolution and noise.

### 2.4 Ground-Truth Isolation (Figure 2 Alignment)
The engine must ensure:
*   **Evaluator Access:** Ground-truth state (s_GT) and terrain data are accessible to the evaluator for logging and analysis.
*   **Operational Isolation:** The operational system receives simulated sensor observations and authorized estimation/perception outputs (e.g., s_hat, Sigma_hat_loc, Sigma_trv), but never direct access to s_GT or evaluator-only ground-truth data.

### 2.5 Scenario Control and Reproducibility
The engine must support:
*   **Deterministic Seeds:** The ability to set random seeds for reproducible experiments (Figure 10 alignment).
*   **Parameter Configuration:** External configuration of scenario parameters (terrain, lighting, noise) without code modification.
*   **Logging:** Recording of actual energy consumption, computational work, execution-resource measurements, and experimental outcomes, according to the accounting definitions established in Review D.

## 3. Explicit Non-Requirements (Out of Scope for A3)
The following are **not** specified in A3:
*   Specific engine name (e.g., Gazebo, Unity, PyBullet).
*   Programming language or computational architecture.
*   Specific kinematic or dynamic equations.
*   Specific perception or planning algorithms.
*   Numerical parameters (e.g., exact noise values, terrain resolution).

## 4. Open Questions
*   What level of physics fidelity is required for wheel-terrain interaction? [TBD]
*   What is the required resolution for terrain and illumination maps? [TBD]
*   How will the engine interface with the operational software (L2-L4)? [TBD]

---
**Note:** This document defines *what* the engine must do, not *which* engine to use. Engine selection will follow once these requirements are validated.
