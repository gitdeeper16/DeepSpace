# 2.2.3 — Measurement & Logging Specification

**Status:** Specification Defined (Execution NOT STARTED)
**Scope:** Define the data schemas for measurements and logs. Do NOT select tools, databases, or file formats.

## 1. Separation Principle

> Measurement records and simulator performance records must remain logically separate, while retaining sufficient identifiers and timestamps to support correlation, auditing, and contamination analysis.

**Separation Table:**
| Measurement Data | Simulator Performance Data |
| :--- | :--- |
| Shadow length | Frame rate |
| Illumination values | GPU utilization |
| Object positions | CPU utilization |
| Pixel differences | Rendering duration |
| Geometric deviation | Memory consumption |

## 2. Four Independent Records

### 2.1 Measurement Record (Scientific Data)
*   Scene ID, Run ID.
*   Shadow length and direction.
*   Illumination values at reference points.
*   Geometric positions.
*   Rendering outputs.
*   Measurement uncertainty (where identifiable).

### 2.2 Execution Record (Run Conditions)
*   Engine name and version.
*   Scene configuration.
*   OS and driver versions.
*   Camera and rendering settings.
*   Simulation timestamps.
*   Run start and completion status.

### 2.3 Resource Record (Linked to Axis 2.1)
*   CPU allocation and utilization.
*   GPU allocation and utilization.
*   Memory usage.
*   Storage I/O.
*   Thermal/power observations (where available).
*   Contention conditions (for Level B tests).

### 2.4 Integrity Record (Data Health)
*   Missing measurements.
*   Dropped frames.
*   Logging delays.
*   Incomplete runs.
*   Timestamp inconsistencies.
*   Data corruption or missing output files.

## 3. Run ID Convention (Correlation)
*   Every run must have a unique Run ID.
*   The Run ID links the four records without merging them.
*   Timestamps must be recorded in a common format (e.g., UTC) to allow cross-record correlation.

## 4. Required Outputs (Schemas Only)
| Output | Purpose |
| :--- | :--- |
| Measurement Schema | Define fields for scientific measurements. |
| Execution Log Schema | Document run conditions. |
| Resource Log Schema | Track resource contention. |
| Integrity Log Schema | Detect data loss and logging delays. |
| Run ID Convention | Link records without merging. |

## 5. Out of Scope
*   Selection of logging tools (e.g., CSV, JSON, database).
*   Selection of storage formats.
*   Implementation of logging pipeline.
*   Real-time monitoring dashboards.

## 6. Next Step
After 2.2.3 is adopted, proceed to 2.2.4 (Reproducibility Infrastructure).

---

## 7. Correction to Section 3 (Timing)

**Correction:** UTC alone is insufficient for ordering events and measuring delays under contention.

**Required Timing Types:**
1.  **UTC Wall-Clock Timestamp:** Links events to real time.
2.  **Monotonic Timestamp:** Measures durations and orders events without being affected by system clock adjustments.
3.  **Simulation Timestamp:** Internal simulation time.

**Documentation Required:** Clock source and any known discrepancies between system clocks.

**Rationale:** Essential for analyzing Logging Delays in the Measurement Sensitivity Test.
