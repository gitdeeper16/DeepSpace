# NASA MER Visual Odometry: Experimental Protocol and Operational Rule Extraction

**Title:** NASA MER Visual Odometry — Experimental Protocol and Operational Rule Extraction
**Project:** DeepSpace — DS-EXP-01
**Source Mission:** Mars Exploration Rover (MER) — Spirit and Opportunity
**Primary Source:** Maimone, Cheng, and Matthies (2007)
**Institution:** NASA Jet Propulsion Laboratory (JPL)
**Extraction Date:** 2026-12-02
**Status:** SOURCE EXTRACTION — CLOSED

---

## 1. Scope and Evidence Classification

This document extracts experimentally and operationally reported information from the original NASA/JPL publication:

Maimone, M., Cheng, Y., and Matthies, L. (2007). *Two Years of Visual Odometry on the Mars Exploration Rovers*. Journal of Field Robotics, 24(3), 169–186.

**DOI:** https://doi.org/10.1002/rob.20184

**Primary JPL technical manuscript:** https://www-robotics.jpl.nasa.gov/media/documents/rob-06-0081.R4.pdf

All extracted findings are classified using four categories:

- **NASA-reported value:** A numerical value explicitly reported in the source.
- **NASA-reported operational rule:** A documented operational procedure or decision rule.
- **Not specified in source:** Information not numerically or procedurally established by the examined source.
- **Potential DS-EXP-01 adaptation:** A possible experimental translation, not an established NASA parameter.

The extraction distinguishes flight operations from ground-based validation and does not treat the two as equivalent evidence.

---

## 2. Slip Detection Thresholds

### 2.1 Detection principle

MER did not rely exclusively on wheel encoder measurements to determine actual rover displacement.

Wheel odometry provided an initial motion estimate. Visual Odometry subsequently measured actual rover motion by tracking terrain features between consecutive stereo image pairs.

The discrepancy between expected wheel-derived displacement and visually estimated displacement exposed unexpected wheel slip.

The algorithm estimated the six-degree-of-freedom rover pose:

- X, Y, Z translation
- Roll
- Pitch
- Yaw

The system used stereo terrain features and maximum likelihood estimation to calculate the motion update.

### 2.2 Documented slip-related values

| Parameter | NASA-reported value | Interpretation |
|---|---|---|
| Maximum demonstrated slip ratio | 125% | Observed during Spirit Sol 206 |
| Maximum slope associated with that event | Greater than 25° | Operational demonstration |
| Maximum terrain slope reported across MER operations | 31° | Mission operational experience |
| Minimum reported measurable change | 2 mm | Demonstrated measurement capability |
| Wheel slip during Purgatory extraction | 98.9–99.5% | Observed during specific Opportunity operations |

These are demonstrated measurements and operating conditions, not universal detection thresholds.

### 2.3 Opportunity Slip Check

The Slip Check safety procedure emerged following Opportunity's experience at Purgatory ripple.

On Sol 446, the rover executed approximately 50 meters of blind driving while making almost no effective progress through the sand.

The visual evidence showed tracks extending only approximately 2 meters.

The subsequent operational strategy was:

1. Limit blind driving across sandy terrain to a maximum segment.
2. Initially use a 5-meter maximum blind-drive segment.
3. Perform Visual Odometry after each segment.
4. Execute a short 20-centimeter verification movement.
5. Compare visually estimated forward progress with the expected progress.
6. Stop further driving if forward progress falls below a specified minimum fraction.

The publication does not disclose the numerical value of that minimum fraction.

**Classification:**

- 5 m initial blind-drive limit: NASA-reported value.
- 20 cm verification movement: NASA-reported value.
- Minimum acceptable forward-progress fraction: Not specified in source.
- Automatic continuation or termination according to the check: NASA-reported operational rule.

**Important operational detail:** after the Purgatory extraction, three consecutive VO convergence failures on Sol 484 resulted in termination of the driving commands. This was a documented operational response, not evidence of a universal three-failure threshold for all MER operations.

---

## 3. Error Accumulation and Wheel Odometry Correction

### 3.1 Wheel Odometry limitations

MER estimated position using wheel encoder readings combined with attitude measurements from the onboard Litton LN-200 IMU.

Wheel rotation does not necessarily represent actual rover displacement.

On slippery surfaces, steep slopes, rocks, and heterogeneous terrain, the wheels may rotate without producing the expected translation.

Consequently, wheel odometry can accumulate substantial position error.

### 3.2 Documented error accumulation example

Opportunity's Sol 188–191 traverse provides a direct example.

| Measurement | Reported value |
|---|---|
| Actual traveled distance | 19 m |
| Wheel odometry distance underestimation | 1.6 m |
| Difference between final estimated positions | Nearly 5 m |

The error was associated with uphill and cross-slope driving.

The corrected trajectory incorporated Visual Odometry measurements and better represented the rover's actual displacement.

### 3.3 Ground-based validation

The publication also reports a controlled MER engineering-model experiment.

**Experimental conditions:**

- Total course length: 2.45 m.
- Driving increments: 35 cm.
- Six rocks, each less than 20 cm high.
- Maximum reported slip: 85%.

After 1.4 meters of driving, wheel odometry error had exceeded the 10% design-error objective.

After Visual Odometry processing, the remaining position error was less than 1% of total traverse distance.

**Evidence classification:** This is ground-based engineering-model validation, not an in-flight Mars measurement.

### 3.4 Error correction mechanism

The documented processing sequence was:

1. Acquire an initial stereo image pair.
2. Detect and select terrain features.
3. Estimate their 3D positions using stereo matching.
4. Execute a short rover movement.
5. Acquire a second stereo image pair.
6. Project the previous features using the approximate wheel-odometry motion.
7. Track the features in the new images.
8. Reject inconsistent matches using geometric checks and RANSAC.
9. Estimate the rover's actual motion using maximum likelihood estimation.
10. Produce the updated pose estimate.

The initial wheel-odometry estimate therefore served as a tracking and initialization reference. It was not treated as unquestionable ground truth.

### 3.5 Error accumulation rule

**NASA-reported operational rule:** Visual Odometry corrected the initial wheel-odometry-based estimate after selected movements, particularly where wheel traction was uncertain.

**Not specified in source:**

- A universal maximum permitted wheel-odometry drift before VO activation.
- A fixed cumulative-error threshold for invoking VO.
- A universal distance-dependent error-growth model.
- A universal covariance calibration rule.

---

## 4. Visual Odometry Activation Logic

### 4.1 Operational activation conditions

MER did not execute Visual Odometry continuously.

The operational team selected VO for situations in which improved position estimation justified its computational cost.

The principal documented conditions were:

| Condition | NASA-reported operational value |
|---|---|
| Steep terrain | Typically greater than 10° |
| Short drive length | Typically less than 15 m |
| Wheel dragging | Used during trench digging and wheel-dragging operations |
| Sandy terrain | Used during driving through piles of sand |
| High positional uncertainty | Used when wheel odometry alone was insufficient |

These conditions describe operational selection criteria, not a single autonomous activation threshold.

### 4.2 Image overlap and movement limits

To maintain sufficient feature correspondence, MER used the following operational constraints:

| Parameter | NASA-reported value |
|---|---|
| Minimum recommended image overlap | 60% |
| Typical maximum straight/curved movement per step | 75 cm |
| Typical maximum in-place rotation per step | 18° |
| Navigation camera field of view | 45° |
| Navigation image dimensions | 256 × 256 pixels |

Movements outside the specified 75-centimeter or 18-degree bounds forced the process to forego an update for that step.

### 4.3 Activation frequency

Two distinct operational patterns are documented.

**General terrain operation:**

VO was selectively commanded for short movements in difficult terrain.

**Opportunity Slip Check operation:**

- Blind driving was initially limited to 5-meter segments.
- A VO verification was performed after each segment.
- A short 20-centimeter movement was used for the verification procedure.

The source also documents the earlier Purgatory extraction procedure, where VO was used after each commanded 2 meters of driving.

These are different operational phases and should not be merged into one universal frequency rule.

**Not specified in source:**

- A universal VO execution interval in seconds.
- A fixed number of wheel encoder updates between VO executions.
- A universal distance-trigger threshold for all MER terrain types.

---

## 5. Failure Handling

### 5.1 Non-convergence

The source identifies several reasons for failure:

- Insufficient trackable terrain features.
- Excessive movement between image pairs.
- Insufficient image overlap.
- Failure of internal geometric consistency checks.
- Failure of the estimation procedure to converge.

A 40-degree in-place turn is cited as an example of movement that could result in insufficient image overlap.

### 5.2 Insufficient visual features

The feature detector was optimized for natural terrain containing distinctive features.

Smooth sandy terrain often provided insufficient unique features.

Opportunity addressed this problem by using the rover's own tracks as visual features.

The rover sometimes had to be driven backward to provide the Navigation cameras with an unobstructed view of those tracks.

This is an important documented adaptation of the operational imaging strategy.

### 5.3 Failed update behavior

The source explicitly documents the following behavior:

If an internal consistency check fails, too few features are tracked, or the estimation fails to converge:

- No new motion estimate is produced.
- The initial estimate is maintained.
- That estimate is nominally based on wheel odometry and the IMU.

Therefore, failure of VO does not automatically invalidate the initial motion estimate or replace it with an arbitrary estimate.

### 5.4 False-positive protection

MER also experienced incorrect VO updates.

Beginning with the February 2005 flight-software version, optional constraints could be applied to the final 3D motion update.

The documented constraints included:

- Allowed number of non-convergences.
- World-coordinate X displacement.
- World-coordinate Y displacement.
- 3D update-vector magnitude.
- Maximum roll change.
- Maximum pitch change.
- Maximum yaw change.
- Maximum angular deviation from the downslope direction.
- Minimum tilt angle for downslope checking.

Updates violating active constraints were classified as update failures.

The publication lists these constraint categories but does not provide universal numerical settings for them.

### 5.5 Failure handling summary

| Failure condition | Documented response |
|---|---|
| Too few visual features | No motion update |
| Failed convergence | No motion update |
| Failed consistency check | No motion update |
| Update violates active constraints | Update failure |
| VO update unavailable | Maintain initial wheel/IMU estimate |
| Repeated failures during Purgatory extraction | Stop driving commands after three failures |

---

## 6. Computational Cost and Image Constraints

### 6.1 Processing hardware

MER Visual Odometry operated on the rover's 20 MHz RAD6000 CPU.

This processor shared onboard resources with other real-time tasks.

### 6.2 Processing time

| Parameter | NASA-reported value |
|---|---|
| Average processing time per step | Nearly 3 minutes |
| Maximum reported processing time | Up to 3 minutes |
| CPU | 20 MHz RAD6000 |
| Typical effective driving-speed impact | Approximately one order of magnitude reduction |

The computational cost was sufficiently high that the mission team had to balance improved localization against the desire to cover greater distances.

### 6.3 Image resolution

The flight VO implementation used 256 × 256 NAVCAM stereo imagery.

The paper distinguishes this from 1024 × 1024 PANCAM imagery used for higher-resolution observations and independent ground-based assessment during the Purgatory extraction.

The source also reports that early implementations were tested using 128 × 128 HAZCAM images, but the 256 × 256 NAVCAM configuration worked better for MER operations.

### 6.4 Feature processing constraints

The system selected a fixed number of high-interest image features distributed across the image.

Feature processing involved:

- Corner-interest detection.
- Stereo correspondence.
- Subpixel correlation.
- 3D feature reconstruction.
- Feature tracking.
- Geometric consistency testing.
- RANSAC outlier rejection.
- Maximum likelihood motion estimation.

The RANSAC procedure gives an example of selecting six features and accepting reprojection matches within 0.5 pixels.

The 0.5-pixel value is an algorithmic example in the paper, not a slip-detection threshold.

### 6.5 Computational trade-off

NASA deliberately adopted an approach that acquired images less frequently rather than attempting frequent VO updates.

The rationale was the high computational cost of each update.

This is a documented architectural trade-off between:

- Image acquisition frequency.
- Feature displacement between observations.
- Feature tracking robustness.
- Computational processing time.
- Overall driving efficiency.

---

## 7. Critical Separation: Localization Error vs. Covariance Calibration

The MER paper describes uncertainty propagation and covariance-weighted maximum likelihood estimation.

These elements must not be conflated with empirical localization-error evaluation.

Three separate quantities must remain distinguishable:

**A. Position estimation error**

The difference between estimated rover displacement and independently measured actual displacement.

**B. Feature measurement covariance**

The uncertainty associated with reconstructed 3D feature positions, derived from stereo matching and image measurement characteristics.

**C. Pose-estimation uncertainty**

The uncertainty incorporated into the motion estimation process through the relevant feature error models.

The source explicitly uses covariance matrices in the maximum likelihood estimator.

However, the reported position-error measurements do not, by themselves, demonstrate calibration of the resulting pose covariance.

In particular:

- A small position error does not establish calibrated covariance.
- A low covariance does not independently establish accurate localization.
- Successful convergence does not establish statistical calibration.
- Slip detection performance does not establish uncertainty calibration.

**DS-EXP-01 methodological restriction:** Localization error evaluation and covariance calibration must remain separate experimental evaluation tasks.

No covariance-calibration threshold should be inferred from the MER position-error results.

---

## 8. Consolidated Evidence Register

| Item | Extracted finding | Classification |
|---|---|---|
| Maximum demonstrated slip | 125% | NASA-reported value |
| Purgatory slip range | 98.9–99.5% | NASA-reported value |
| Slip Check initial segment | 5 m | NASA-reported value |
| Slip Check verification step | 20 cm | NASA-reported value |
| Minimum forward-progress fraction | No numerical value disclosed | Not specified in source |
| Image overlap | At least 60% | NASA-reported operational rule |
| Typical movement step | Up to 75 cm | NASA-reported operational rule |
| Typical turn step | Up to 18° | NASA-reported operational rule |
| Typical slope selection | Greater than 10° | NASA-reported operational rule |
| Typical selected drive length | Less than 15 m | NASA-reported operational rule |
| VO processing time | Nearly 3 minutes per step | NASA-reported value |
| CPU | 20 MHz RAD6000 | NASA-reported value |
| Flight VO image size | 256 × 256 | NASA-reported value |
| RANSAC reprojection example | 0.5 pixels | NASA-reported algorithmic value |
| Failure fallback | Retain initial wheel/IMU estimate | NASA-reported operational rule |
| Repeated Purgatory failures | Stop after three failures | NASA-reported operational rule |
| Universal VO activation threshold | Not disclosed | Not specified in source |
| Universal wheel-error threshold | Not disclosed | Not specified in source |
| Covariance calibration threshold | Not disclosed | Not specified in source |

---

## 9. Potential DS-EXP-01 Adaptation — Not Yet Authorized

The following items are candidates for later experimental consideration. None is an adopted DS-EXP-01 parameter.

1. Compare wheel-odometry displacement with independently estimated visual displacement.
2. Measure accumulated localization error over successive movement segments.
3. Separate continuous wheel-state updates from discrete VO correction events.
4. Record VO convergence and non-convergence independently of slip magnitude.
5. Record feature scarcity as a distinct failure category.
6. Evaluate short verification movements as a possible slip-check mechanism.
7. Measure processing time against movement distance and image resolution.
8. Evaluate fallback behavior when VO cannot provide a valid update.
9. Evaluate localization accuracy separately from covariance calibration.

No NASA numerical value should be transferred directly into DS-EXP-01 without a separate experimental justification.

---

## 10. Source Limitations

The primary publication does not establish:

- A universal numerical slip activation threshold.
- A universal minimum acceptable forward-progress ratio.
- A complete numerical set of optional update constraints.
- A universal VO activation frequency.
- A calibrated covariance acceptance threshold.
- A universal relationship between wheel-odometry error accumulation and VO activation.

The publication also explicitly acknowledges limitations in obtaining ground truth for long-duration Mars operations.

Its Purgatory performance assessment is therefore a limited operational evaluation, not a complete characterization of VO accuracy across all mission terrain.

---

## 11. Primary References

**[1] Main operational and algorithmic reference**

Maimone, M., Cheng, Y., and Matthies, L. (2007). *Two Years of Visual Odometry on the Mars Exploration Rovers*. Journal of Field Robotics, 24(3), 169–186.

DOI: https://doi.org/10.1002/rob.20184

JPL manuscript: https://www-robotics.jpl.nasa.gov/media/documents/rob-06-0081.R4.pdf

**[2] Early operational report**

Maimone, M. W. (2005). *Visual Odometry on the Mars Exploration Rovers*. NASA Technical Reports Server, Document ID 20060042635.

https://ntrs.nasa.gov/citations/20060042635

---

## 12. Extraction Closure Statement

This document records the published MER operational experience and the technical procedures described by NASA/JPL.

It does not constitute a DS-EXP-01 experimental protocol.

The extracted numerical values retain their original context: flight operations, algorithmic parameters, or ground-based validation.

No undocumented NASA threshold has been introduced.

No position-error measurement has been treated as covariance calibration.

**Current status:** SOURCE EXTRACTION — CLOSED. DS-EXP-01 PROTOCOL NOT YET FORMULATED.
