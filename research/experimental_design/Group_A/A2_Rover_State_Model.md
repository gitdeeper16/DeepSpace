# A2 — Rover State Model

**Status:** Structurally Accepted (Revision 2) — Review E

## 1. State Representation
The rover state is defined by two distinct vectors:
*   **Ground-Truth State (s_GT):** The actual physical state of the rover in the simulation. Accessible only to the evaluator.
*   **Estimated State (s_hat):** The state as estimated by the rover's localization system (L2). Used by the operational system (L3/L4).

## 2. State Variables
The true state vector (s_GT) is categorized into:

*   **Physical State:**
    *   Position: (x, y, z) in the lunar reference frame.
    *   Orientation: (roll, pitch, yaw) or quaternion.
    *   Velocity: Linear and angular velocities.
*   **Resource State:**
    *   Battery Level: Represents available energy for mission planning (mandatory for resource-aware replanning).
    *   *Note:* CPU Load is explicitly excluded from A2 at this stage, as its relationship to execution resource accounting remains under Review D.
*   **Interaction State (Conditional):**
    *   Wheel Slip: May be represented if required by the kinematic/dynamic model, but the specific evolution model (e.g., terramechanics) is not assumed here.

## 3. Motion Model (Kinematics/Dynamics)
The rover's motion is governed by:
*   **Kinematic Model:** Differential drive or skid-steer (to be specified based on A3 requirements).
*   **Constraints:** Maximum slope, maximum velocity, turning radius.
*   **Environmental Interaction:** Wheel-terrain interaction (slip, sinkage) — *to be specified in simulation (A3)*.

## 4. Sensing Model
The rover is equipped with:
*   **Visual Sensors:** Stereo or monocular camera (choice left open).
*   **Inertial Sensors:** IMU (accelerometer, gyroscope).
*   **Other Sensors:** Wheel encoders.
*   *Note:* Star Tracker is not included at this stage without independent justification within the navigation architecture.

## 5. Uncertainty Representation (Operational Interface)
The rover's operational interface receives:
*   **Localization Covariance (Sigma_hat_loc):** A companion output to the estimated state (s_hat), representing position/orientation uncertainty. It is not a physical state variable.
*   **Traversability Uncertainty (Sigma_trv):** A perceptual output (from L2), representing uncertainty in terrain traversability. It is not a rover physical state.

## 6. Separation of Concerns
*   **A2 defines the rover's internal state and sensors.**
*   **A1 defines the environment.**
*   **L2 defines the estimation algorithms (how s_hat and Sigma_hat_loc are computed).**
*   **A3 defines the simulation engine that implements these models.**

**Open Questions:**
*   Specific kinematic model (differential vs. skid-steer)? [TBD]
*   Sensor noise models? [TBD]
*   Battery consumption model? [TBD]
