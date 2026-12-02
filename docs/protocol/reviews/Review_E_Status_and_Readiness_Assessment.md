# Review E — Status and Readiness Assessment

**Date:** 2026-12-01
**Status:** Interim Closure (Documentary Phase Complete)
**Scope:** Assessment of readiness for Controlled Pilot. No execution authorized.

## 1. Component Status

| Component | Status | Notes |
| :--- | :--- | :--- |
| A3.1 Requirements Baseline | CLOSED | ENV-01 to ENV-08 defined. |
| A3.1 Documentary Assessment | COMPLETED | Initial evidence reviewed for Isaac Sim and Gazebo. |
| A3.1-E Reference Protocol | DEFINED | Three tests: Solar Shadow, PSR & Vacuum, Repeatability. |
| Documentary Hypothesis Register | REGISTERED | 10 hypotheses (H-01 to H-10). |
| Evidence Gap Resolution | **IN PROGRESS** | Some gaps may be resolved by documentation or configuration checks; others require execution. |
| Controlled Pilot | NOT AUTHORIZED | Awaiting Readiness Determination. |
| A3.3 Sensor Modeling | DEFERRED | Deferred independently; not automatically tied to A3.1-E results. |
| Engine Selection | NOT AUTHORIZED | Depends on Readiness Determination and pilot results. |

## 2. Pre-Execution Review (Four Axes)

### 2.1 Resource Architecture
*   **Question:** Can Model B (Isolated Resources) be practically implemented?
*   **Requirement:** Define the difference between Resource Allocation, Resource Isolation, and Measurement Isolation.
*   **Status:** Needs specification.

### 2.2 Test Infrastructure
*   **Question:** What is the minimum infrastructure needed to run the three tests on both engines?
*   **Requirement:** Avoid building a full simulation environment. Use minimal scenes.
*   **Status:** Needs specification.

### 2.3 Measurement Validity
*   **Question:** Are the tools for measuring shadow length, direction, illumination, and geometric/pixel matching established?
*   **Requirement:** Define measurement tools and thresholds.
*   **Status:** Needs specification.

### 2.4 Pilot Scope
*   **Question:** Is the pilot for technical feasibility, hypothesis testing, or both?
*   **Requirement:** Separate feasibility checks from hypothesis testing in the results.
*   **Status:** Needs specification.

## 3. Decision

**Review E — Documentary Phase:** COMPLETE.
**Next Step:** Readiness Determination (using the four axes).
**No Authorization:** Controlled Pilot, Engine Selection.

## 4. Readiness Question
Is the project ready to transition from documentary assessment to experimental setup, or are there architectural/measurement gaps that prevent it?

## 5. Work Order
Document Validation → Resource Architecture → Test Infrastructure → Measurement Validity → Pilot Scope → Readiness Determination.

**Note:** Passing these steps does not automatically authorize the Controlled Pilot; it results in an independent Readiness Determination.

---

## 6. Axis 2.1 — Resource Architecture Specification

**Status:** Specified (Readiness Assessment)

### 6.1 Adopted Principle: Measurement Isolation
> Measurements used to evaluate lunar environment fidelity and simulation repeatability must remain valid and distinguishable from artifacts introduced by simulator workload, resource contention, OS scheduling, or measurement-pipeline delays.

### 6.2 Differentiation of Test Sensitivities
| Test | What to Protect | Potential Source of Contamination |
| :--- | :--- | :--- |
| Solar Shadow | Geometric measurements (length, direction) | Output resolution, image resolution, frame capture delay. |
| PSR & Vacuum | Illumination values and source contributions | Rendering settings, exposure, post-processing. |
| Repeatability | Run-to-run comparison | Parallelism, resource scheduling, environment instability. |

### 6.3 Measurement Sensitivity Test (Two Levels)
*   **Level A — Baseline Measurement:** Run under stable, documented resource conditions. Record results, timing, engine version, settings, and hardware. Create a reference.
*   **Level B — Controlled Resource Contention:** Re-run under documented, reproducible CPU/GPU contention (separately where possible). Record memory, frame delay, data loss, and logging delay. Compare to Level A.
*   **Constraint:** No arbitrary stress (e.g., 10 background instances). Contention must be controlled, reproducible, and documented.

### 6.4 Judgment Criteria
*   **Measurement Degradation:** Loss of measurement accuracy, completeness, or timing.
*   **Physical/Rendering Output Variation:** Actual change in geometric or visual output.
*   **Rule:** Not every difference is an isolation failure; not every match proves isolation.
*   **Thresholds:** To be set after measurement tool calibration (Pending).

### 6.5 Component Status
| Component | Status |
| :--- | :--- |
| Resource Allocation | NEEDS SPECIFICATION |
| Resource Isolation | NEEDS SPECIFICATION |
| Measurement Isolation | **REQUIRED** |
| Measurement Sensitivity Test | **REQUIRED — DESIGN PENDING** |
| Model B (Isolated Resources) | PROVISIONAL DESIGN REQUIREMENT |

### 6.6 Boundary Condition
This test is intended to protect the validity of Review E measurements. It does **not** convert the project into a simulation performance study or a benchmark of Isaac Sim vs. Gazebo.

---

## 7. Axis 2.1-A — Resource Allocation Specification

**Goal:** Define the minimum rules for allocating resources to prevent uncontrolled contention, without specifying exact hardware counts.

### 7.1 Allocation Rules
*   **CPU:** The simulation engine and the operational system (L2/L3/L4) must be assigned to distinct CPU cores (or core sets) where possible. If not possible, the allocation must be documented and the contention measured.
*   **GPU:** GPU workload must be partitioned (e.g., separate GPU, MIG instance, or time-sliced with documentation). The allocation method must be logged.
*   **Memory:** The simulation engine and the operational system must have separate memory spaces (e.g., separate processes, containers, or VMs) to prevent memory contention.
*   **Storage/Logging:** Logging must be written to a dedicated storage path or device to prevent I/O contention from affecting the operational system.

### 7.2 Shared Resources (Allowed with Documentation)
*   **Network:** If the simulator and operational system communicate over a network, the bandwidth and latency must be measured and documented.
*   **Power/Thermal:** If the hardware shares a power/thermal envelope, the impact must be monitored but may not be controllable.

### 7.3 Required Documentation
*   Resource allocation method (cores, GPU partition, memory space).
*   Shared resources and their measured impact.
*   Verification that the allocation was actually implemented (e.g., OS-level checks).

---

## 8. Axis 2.1-B — Resource Isolation Specification

**Goal:** Define the guarantees required to prevent simulator activity from affecting the rover's operational system or measurement pipeline.

### 8.1 Isolation Dimensions
| Dimension | Required Isolation Level | Documentation Required |
| :--- | :--- | :--- |
| **CPU Scheduling** | High (separate cores or priority isolation). | Core assignment, scheduler settings. |
| **GPU Workload** | Medium to High (separate GPU/MIG or time-sliced). | GPU partition method, contention measurement. |
| **Memory** | High (separate memory spaces). | Process/container/VM boundaries. |
| **I/O and Logging** | Medium (dedicated storage path). | I/O throughput measurement, logging delay. |
| **Thermal/Power** | Low (monitor only). | Thermal/power logs if available. |

### 8.2 Decision Point
*   **Full isolation is NOT a prerequisite for all tests.**
*   The required isolation level is defined per resource, based on the test's sensitivity.
*   Any shared resource must be documented, and its potential impact on measurement must be assessed.

### 8.3 Model B Status
*   **Model B (Isolated Resources)** remains a **provisional design requirement**.
*   It does **not** mandate separate physical machines; it mandates documented allocation and measurable isolation.
*   The feasibility of Model B will be verified during the Controlled Pilot.

---

## 9. Updated Work Order
1.  **Resource Allocation** (Specified in Section 7).
2.  **Resource Isolation** (Specified in Section 8).
3.  **Measurement Isolation Integration** (Next: Integrate Section 6 with Sections 7-8).
4.  **Test Infrastructure** (Axis 2.2).
5.  **Measurement Validity** (Axis 2.3).
6.  **Pilot Scope** (Axis 2.4).
7.  **Readiness Determination** (Final).

---

## 10. Corrections to Resource Allocation and Isolation

The following corrections are adopted:

### 10.1 Memory
*   **Corrected:** Separate processes/containers/VMs provide **address-space isolation**, but do **not** prevent contention on RAM capacity or memory bandwidth.
*   **Required Distinction:** Address-space isolation vs. memory capacity reservation/limits vs. memory bandwidth contention.

### 10.2 GPU
*   **Corrected:** GPU partitioning (e.g., MIG) may provide actual isolation. Time-slicing is a sharing method requiring contention measurement, not a guarantee of isolation.

### 10.3 CPU
*   **Corrected:** Dedicated cores reduce contention; scheduler priorities organize access but do not prevent contention. The two are different mechanisms and must not be treated as equivalent.

### 10.4 Storage
*   **Corrected:** A dedicated logical path does not prevent contention on the storage device or I/O bandwidth. Distinguish between: logical path separation, I/O scheduling/throttling, and physical device separation.

### 10.5 Model B Clarification
*   **Corrected:** "Model B feasibility will be assessed during experimental setup and verified under controlled conditions before its use is accepted for the Controlled Pilot." (Initial feasibility assessment precedes pilot authorization; experimental verification of isolation efficiency occurs during authorized execution.)

---

## 11. Section 9.1 — Measurement Isolation Integration Specification

**Goal:** Integrate Resource Allocation, Resource Isolation, and Measurement Isolation into a unified framework.

### 11.1 Central Question
Can we trace the path of influence from a shared resource to the measurement, and then demonstrate that this influence is either:
1.  Non-existent.
2.  Limited and measured.
3.  Invalidating the measurement.

This is more important than merely proving that CPU and GPU are assigned to different processes.

### 11.2 Integration Framework

| Layer | Question | Output |
| :--- | :--- | :--- |
| **Resource Allocation** | Where and how are resources assigned? | Allocation map (cores, GPU, memory, storage). |
| **Resource Isolation** | What interference is prevented, limited, or monitored? | Isolation level per resource (High, Medium, Low). |
| **Measurement Isolation** | Do measurements remain valid under controlled contention? | Measurement Sensitivity Test results (Level A vs. Level B). |
| **Measurement Sensitivity Test** | Level A (Baseline) vs. Level B (Controlled Contention). | Comparison: Measurement Degradation vs. Physical/Rendering Output Variation. |

### 11.3 Required Traceability
For each measurement (Shadow, PSR, Repeatability), the following must be documented:
*   **Shared Resource:** Which resource is shared (if any)?
*   **Path of Influence:** How could the shared resource affect the measurement?
*   **Isolation Mechanism:** What prevents, limits, or monitors this influence?
*   **Validation:** What evidence proves the measurement is valid under contention?

### 11.4 Decision Point
*   If the path of influence cannot be traced, the measurement is **unvalidated**.
*   If the influence is measured and limited, the measurement is **conditionally valid**.
*   If the influence invalidates the measurement, the test setup must be revised.

### 11.5 Constraint
This specification does **not** mandate full isolation. It mandates **traceability and validation** of the measurement under the actual allocation and isolation conditions used.

---

## 12. Updated Work Order
1.  **Resource Allocation** (Section 7, corrected in Section 10).
2.  **Resource Isolation** (Section 8, corrected in Section 10).
3.  **Measurement Isolation Integration** (Section 11 — Specified).
4.  **Test Infrastructure** (Axis 2.2 — Next).
5.  **Measurement Validity** (Axis 2.3).
6.  **Pilot Scope** (Axis 2.4).
7.  **Readiness Determination** (Final).

---

## 13. Axis 2.2 — Test Infrastructure Specification

**Goal:** Define the minimum infrastructure required to conduct the three reference tests (Solar Shadow, PSR & Vacuum, Repeatability). This is **not** a full rover simulation environment.

### 13.1 Component Status
| Component | Status |
| :--- | :--- |
| Execution Environment | NEEDS SPECIFICATION |
| Minimal Test Scenes | CONCEPTUALLY DEFINED |
| Measurement & Logging | NEEDS SPECIFICATION |
| Reproducibility Infrastructure | NEEDS SPECIFICATION |
| Hardware Selection | NOT STARTED |
| Engine Selection | NOT AUTHORIZED |

### 13.2 Execution Environment (2.2.1)
**Minimum Requirements (to be recorded, not necessarily procured):**
*   OS and version.
*   Engine version (Isaac Sim / Gazebo).
*   CPU, GPU, RAM specifications.
*   Rendering and physics settings.
*   Environment definition and rebuildability (e.g., Docker image, VM snapshot).

### 13.3 Minimal Test Scenes (2.2.2)
**Scene A — Solar Shadow (ENV-01):**
*   Flat surface, single opaque object (known height), controllable directional light.
**Scene B — PSR & Vacuum (ENV-02, ENV-04):**
*   Single crater, solar source, controls for secondary illumination, fog, and post-processing.
**Scene C — Repeatability (ENV-07):**
*   Static scene, fixed camera, known geometry, fixed lighting/materials, documented seeds.

*Note:* These are independent test scenes, not a unified environment that must simulate all lunar properties.

### 13.4 Measurement & Logging Infrastructure (2.2.3)
**Minimum Requirements:**
*   Capture images/frames.
*   Record scene geometry and object positions.
*   Record illumination values at reference points.
*   Record capture/logging timing.
*   Record engine settings and resource allocation.
*   Record data loss or logging delays.
*   Separate measurement data from simulator performance logs (but retain timing for correlation).

### 13.5 Reproducibility Infrastructure (2.2.4)
**Each run must have:**
*   Unique Run ID.
*   Engine/version/configuration.
*   Scene configuration.
*   Hardware and resource allocation record.
*   Seed (if randomness exists).
*   Measurement outputs.
*   Execution logs.
*   **Goal:** Ability to reconstruct run conditions, not just retain final images.

### 13.6 Out of Scope (Minimum Infrastructure)
The following are **not** required for the three reference tests:
*   Rover dynamics.
*   Wheel-terrain interaction.
*   Sensor noise modeling.
*   Autonomous navigation.
*   Multi-agent coordination.
*   Full lunar terrain generation.
*   Thermal simulation.

### 13.7 Work Order
1.  Execution Environment (2.2.1).
2.  Minimal Test Scenes (2.2.2).
3.  Measurement & Logging (2.2.3).
4.  Reproducibility Infrastructure (2.2.4).

---

## 14. Axis 2.2.1 — Execution Environment Specification

**Status:** Specified (Inventory and Verification Framework)
**Scope:** Document what is available, configurable, and verified. Do NOT procure hardware or select an engine.

### 14.1 Required Information (Five Axes)

#### 14.1.1 Operating System
*   OS distribution and version.
*   Kernel version.
*   Graphics driver version.
*   Runtime dependencies (e.g., CUDA, Python, ROS 2).

#### 14.1.2 Hardware Inventory
*   CPU model, architecture, core count.
*   GPU model, VRAM, rendering capabilities.
*   Total RAM.
*   Storage type and available capacity.

#### 14.1.3 Engine Runtime
*   Isaac Sim version and dependencies.
*   Gazebo Sim version and rendering backend.
*   Physics engine and configuration.
*   Rendering engine and configuration.
*   Required extensions and plugins.

#### 14.1.4 Resource Configuration (Links to Axis 2.1)
*   CPU allocation method.
*   GPU allocation or sharing method.
*   Memory limits or reservations.
*   Storage and logging configuration.
*   Shared resources and known contention points.

#### 14.1.5 Environment Reproducibility
*   Installation and configuration records.
*   Dependency versions.
*   Environment variables.
*   Startup parameters.
*   Rebuild procedure.
*   Known configuration limitations.

### 14.2 Three-State Verification Model
For each element, the following states must be distinguished:
*   **Available:** The resource or requirement exists.
*   **Configurable:** It can be set to meet test requirements.
*   **Verified:** It has been practically confirmed to work as specified.

*Note:* A GPU's existence does not prove its drivers are suitable for the engine. An isolation setting does not prove isolation was achieved.

### 14.3 Out of Scope (Not Decided Here)
*   Final minimum GPU specifications.
*   Required CPU core count.
*   Specific OS selection.
*   Isaac Sim or Gazebo adoption.
*   Single machine vs. separate machines.

### 14.4 Required Output Format (Inventory Table)
| Required Information | Availability | Configurability | Verification Evidence | Status |
| :--- | :--- | :--- | :--- | :--- |
| OS version | [e.g., Ubuntu 22.04] | [e.g., Fixed] | [e.g., `uname -a` output] | Available |
| GPU model | [e.g., RTX 4080] | [e.g., Fixed] | [e.g., `nvidia-smi`] | Available |
| GPU driver | [e.g., 535.xx] | [e.g., Configurable] | [e.g., Driver test] | Configurable |
| Engine version | [e.g., Isaac Sim 2023.1.1] | [e.g., Fixed] | [e.g., Version log] | Verified |
| CPU allocation | [e.g., `taskset` cores 0-3] | [e.g., Configurable] | [e.g., `htop` output] | Verified |
| ... | ... | ... | ... | ... |

### 14.5 Next Step
After this specification is adopted, proceed to 2.2.2 (Minimal Test Scenes), defining the three scenes based on a documented execution environment, not assumptions.

---

## 15. Correction to Section 14.4 (Inventory Table)

**Correction:** Available, Configurable, and Verified are **independent dimensions**, not mutually exclusive states.

**Revised Format:**
| Required Information | Available? (Y/N) | Configurable? (Y/N) | Verified? (Y/N) | Verification Evidence |
| :--- | :--- | :--- | :--- | :--- |
| OS version | Y | N | Y | `uname -a` |
| GPU model | Y | N | Y | `nvidia-smi` |
| GPU driver | Y | Y | N | [Pending] |
| Engine version | Y | N | Y | Version log |
| CPU allocation | Y | Y | N | [Pending] |

*Note:* Example values in previous section were illustrative, not actual project data.

---

## 16. Axis 2.2.2 — Minimal Test Scenes Specification

**Goal:** Define the three reference scenes as independent test specifications, not a unified lunar environment.

### 16.1 Scene Specification Template
| Element | Question |
| :--- | :--- |
| Purpose | What requirement does this scene test? |
| Geometry | What is the minimal necessary geometry? |
| Lighting | What are the light sources and settings? |
| Controlled Variables | What variables are allowed to change? |
| Fixed Variables | What must remain constant? |
| Measurement Outputs | What data must the scene produce? |

### 16.2 Scene A — Solar Shadow
*   **Purpose:** Test shadow accuracy at low solar angles (ENV-01).
*   **Geometry:** Flat horizontal surface, single opaque object of known height (h = 1m).
*   **Lighting:** Directional light source, perpendicular to one dimension of the object.
*   **Controlled Variables:** Solar elevation angle (1.5°, 5°, 15°), solar azimuth.
*   **Fixed Variables:** Surface flatness, object height, material, camera position.
*   **Measurement Outputs:** Shadow length, shadow direction, shadow boundary sharpness, geometric consistency.

### 16.3 Scene B — PSR & Vacuum
*   **Purpose:** Test direct-sun occlusion, secondary illumination control, and vacuum optical conditions (ENV-02, ENV-04).
*   **Geometry:** Single crater.
*   **Lighting:** Solar source (blocked/unblocked), secondary illumination (ON/OFF), fog (ON/OFF).
*   **Controlled Variables:** Secondary illumination state, fog state, exposure settings.
*   **Fixed Variables:** Crater geometry, camera position, material.
*   **Measurement Outputs:** Illumination values at reference points, scattering presence, ambient presence.

### 16.4 Scene C — Repeatability
*   **Purpose:** Test reproducibility across five runs, separating geometric, lighting, and rendering determinism (ENV-07).
*   **Geometry:** Static scene, fixed camera, known geometry.
*   **Lighting:** Fixed lighting, fixed materials.
*   **Controlled Variables:** Run number (5 runs), seed (if randomness exists).
*   **Fixed Variables:** Geometry, lighting, materials, camera, engine version, hardware.
*   **Measurement Outputs:** Geometric positions, shadow positions/directions, pixel-by-pixel images.

### 16.5 Cross-Scene Consistency Review
After individual scene specifications, review consistency:
*   Do the scenes share any assumptions that need documentation?
*   Are the measurement outputs comparable where necessary?
*   Are the fixed variables actually fixed across scenes?

### 16.6 Next Step
After 2.2.2 is adopted, proceed to 2.2.3 (Measurement & Logging) and 2.2.4 (Reproducibility).
